#!/usr/bin/env python3
"""Build, test, and send the email newsletter through the Mailjet API.

Reads the rendered template from the local Jekyll site (start it with ./test.sh),
removes the posts that already went out in earlier newsletters, and loads the result
into a Mailjet campaign draft.

Commands:
  setup    List the contact lists, senders, and recent campaigns in Mailjet
  posts    Show the posts in the template and which ones are new
  stats    Show how the last newsletter did, without the security scanners
  build    Build the newsletter locally (doesn't touch Mailjet drafts)
  draft    Build, create or update a Mailjet draft, and email a test copy
  send     Check a draft, and schedule it for the whole list (dry run unless confirmed)
  cancel   Cancel a scheduled send
  status   Show recent campaigns, or one draft

Typical run:
  python3 newsletter.py stats
  python3 newsletter.py posts
  python3 newsletter.py draft --lead SLUG --subject "..." --preview "..."
  python3 newsletter.py send --id DRAFT_ID
  python3 newsletter.py send --id DRAFT_ID --at TIME --confirm-recipients COUNT

The API keys (MJ_APIKEY_PUBLIC and MJ_APIKEY_PRIVATE) come from the environment or
from ~/.zshrc. The other settings come from mailjet.local.env, which is gitignored.
See mailjet.local.env.example. Uses only the Python standard library.
"""
import argparse
import base64
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parent
SETTINGS_FILE = REPO / "mailjet.local.env"
# Outside the repo, because Jekyll rebuilds the local site when a file in the repo changes.
OUTPUT_DIR = Path.home() / "Library" / "Caches" / "idratherbewriting-newsletter"
LOCAL_URL = "http://127.0.0.1:4000/newslettertemplate/"
LIVE_URL = "https://idratherbewriting.com/newslettertemplate/"
API = "https://api.mailjet.com/v3/REST"
USER_AGENT = "newsletter-script/1.0"
REBUILD_WAIT = 90  # seconds
SEND_HOUR = 9  # newsletters go out at 9 a.m. local time on weekdays unless --at says otherwise
SHORT_LINK = "https://idbwrtng.com/"
BROKEN_SHORT_LINK = "Rebrandly has no link with that address"

# Sponsors whose ad runs in at most one newsletter per calendar month. The pattern is
# matched only inside ad slots, so a post that mentions the company doesn't count.
MONTHLY_SPONSORS = {"Mintlify": r"mintlify"}
AD_RE = re.compile(r'<div class="ad_slot">(.*?)</div>\s*', re.S)

STATUSES = {-3: "a/x canceled", -2: "deleted", -1: "archived", 0: "draft",
            1: "scheduled", 2: "sent", 3: "a/x tested", 4: "a/x selected"}

# Tags that let Google Analytics identify visits from the newsletter. Rebrandly passes them
# on to the post. Sponsor links aren't tagged, because sponsors use their own tags.
UTM = "utm_source=newsletter&utm_medium=email&utm_campaign=newsletter-{lead}"
SITE = "https://idratherbewriting.com"
SITE_LINK_RE = re.compile(r'(<a href=")(https?://(?:idbwrtng\.com|idratherbewriting\.com)[^"]*)(")')

# One post as rendered by _layouts/newsletter.html. Sponsor blocks can also have an
# <h2>, but they don't have the "Read more" link, so they don't match.
POST_RE = re.compile(
    r'<h2>(?P<title>(?:(?!</?h2>).)*)</h2>\s*'
    r'<p>(?P<summary>(?:(?!<h2>|</p>).)*)<a href="(?P<url>[^"]*)">Read more &raquo;</a></p>',
    re.S)


def fail(message):
    sys.exit(f"ERROR: {message}")


# ---------- Settings ----------

def load_settings():
    settings = {}
    if SETTINGS_FILE.exists():
        for line in SETTINGS_FILE.read_text().splitlines():
            match = re.match(r"\s*([A-Z_]+)\s*=\s*(.*?)\s*$", line)
            if match:
                settings[match.group(1)] = match.group(2).strip("\"'")
    return settings


def require(settings, name):
    if not settings.get(name):
        fail(f"{name} isn't set in {SETTINGS_FILE.name}. Copy {SETTINGS_FILE.name}.example, "
             "then run 'python3 newsletter.py setup' to look up the values.")
    return settings[name]


def find_key(name):
    """Read a key from the environment, or from the zsh config files (as post.sh does)."""
    if os.environ.get(name):
        return os.environ[name]
    for rc_file in (".zshenv", ".zshrc", ".zprofile"):
        path = Path.home() / rc_file
        if path.exists():
            match = re.search(rf"^\s*(?:export\s+)?{name}=[\"']?([^\"'\s#]+)",
                              path.read_text(errors="ignore"), re.M)
            if match:
                return match.group(1)
    return None


def have_keys():
    return bool(find_key("MJ_APIKEY_PUBLIC") and find_key("MJ_APIKEY_PRIVATE"))


# ---------- HTTP ----------

def api(method, path, body=None, **params):
    public, private = find_key("MJ_APIKEY_PUBLIC"), find_key("MJ_APIKEY_PRIVATE")
    if not (public and private):
        fail("MJ_APIKEY_PUBLIC and MJ_APIKEY_PRIVATE aren't set. Add them to ~/.zshrc. "
             "The keys are in Mailjet under Account Settings > API Keys.")
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    request = urllib.request.Request(
        url, method=method, data=json.dumps(body).encode() if body is not None else None)
    request.add_header("Authorization",
                       "Basic " + base64.b64encode(f"{public}:{private}".encode()).decode())
    request.add_header("Content-Type", "application/json")
    request.add_header("User-Agent", USER_AGENT)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            text = response.read().decode()
    except urllib.error.HTTPError as error:
        if error.code == 304:  # an update that matches what Mailjet already has
            return []
        fail(f"Mailjet returned {error.code} for {method} {path}: "
             f"{error.read().decode(errors='replace')}")
    except OSError as error:  # includes URLError and timeouts
        note = ("" if method == "GET" else " The request may still have gone through, so run "
                "'python3 newsletter.py status' before you try again.")
        fail(f"No response from Mailjet for {method} {path}: {error}.{note}")
    return json.loads(text).get("Data", []) if text.strip() else []


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    return urllib.request.urlopen(request, timeout=30)


# ---------- Template ----------

def fetch_template(live=False):
    # The query string gets past the cached copy of the live page.
    url = f"{LIVE_URL}?nocache={int(time.time())}" if live else LOCAL_URL
    deadline = time.time() + REBUILD_WAIT
    while True:
        try:
            with fetch(url) as response:
                return response.read().decode("utf-8")
        except OSError as error:
            # The local page is missing for a moment while Jekyll rebuilds the site.
            if not live and getattr(error, "code", None) == 404 and time.time() < deadline:
                print("Waiting for Jekyll to finish rebuilding the site...", file=sys.stderr)
                time.sleep(3)
                continue
            hint = "" if live else (" Start the local site with ./test.sh and wait for it to finish "
                                    "building, or add --live to use the published template.")
            fail(f"Couldn't load {url} ({error}).{hint}")


def parse_posts(template):
    posts = []
    for match in POST_RE.finditer(template):
        url = untag(html.unescape(match["url"]).strip())
        posts.append({
            "title": to_text(match["title"]),
            "summary": to_text(match["summary"]),
            "url": url,
            "slug": url.rstrip("/").rsplit("/", 1)[-1],
            "block": match.group(0),
            "start": match.start(),
            "end": match.end(),
        })
    if not posts:
        fail("Couldn't find any posts in the template. If _layouts/newsletter.html changed, "
             "update POST_RE in newsletter.py to match.")
    return posts


def untag(url):
    """Remove the query string, where the tracking tags are."""
    return url.split("?", 1)[0]


def to_text(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


@lru_cache(maxsize=None)
def newsletter_history(list_id):
    """The last several newsletters sent to the list, plus any that are scheduled."""
    campaigns = (api("GET", "/campaigndraft", ContactsList=list_id, Status=2, Sort="ID DESC", Limit=8)
                 + api("GET", "/campaigndraft", ContactsList=list_id, Status=1, Limit=8))

    def details(campaign):
        when = campaign.get("DeliveredAt")
        if campaign.get("Status") == 1:
            when = (api("GET", f"/campaigndraft/{campaign['ID']}/schedule") or [{}])[0].get("Date")
        content = api("GET", f"/campaigndraft/{campaign['ID']}/detailcontent") or [{}]
        return {"id": campaign["ID"], "date": local_date(when),
                "html": content[0].get("Html-part") or ""}

    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(details, campaigns))


def history(settings):
    list_id = settings.get("MAILJET_LIST_ID")
    return newsletter_history(list_id) if list_id and have_keys() else []


def previously_sent_html(settings, skip=None):
    return "\n".join(newsletter["html"] for newsletter in history(settings) if newsletter["id"] != skip)


def local_date(timestamp):
    """Convert a Mailjet UTC timestamp to a local date."""
    if not timestamp:
        return None
    when = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    return (when if when.tzinfo else when.replace(tzinfo=timezone.utc)).astimezone().date()


# ---------- Sponsors ----------

def sponsors_in(page):
    ads = "\n".join(AD_RE.findall(page))
    return {name for name, pattern in MONTHLY_SPONSORS.items() if re.search(pattern, ads, re.I)}


def sponsor_runs(settings, name, month):
    """Dates in the given month when the sponsor's ad was in a sent or scheduled newsletter."""
    return sorted(item["date"] for item in history(settings)
                  if item["date"] and (item["date"].year, item["date"].month) == (month.year, month.month)
                  and name in sponsors_in(item["html"]))


def list_dates(days):
    return ", ".join(f"{day:%B} {day.day}" for day in days)


def apply_monthly_sponsors(page, settings, send_date):
    """Remove the ads that already ran in the month of the send date."""
    print("Ads:")
    if not (settings.get("MAILJET_LIST_ID") and have_keys()):
        print("  Note: Mailjet isn't set up, so the once-a-month ad rule wasn't checked.")
        return page
    for name in sorted(sponsors_in(page)):
        runs = sponsor_runs(settings, name, send_date)
        if runs:
            page = AD_RE.sub(lambda ad: "" if re.search(MONTHLY_SPONSORS[name], ad.group(1), re.I)
                             else ad.group(0), page)
            print(f"  - {name}: left out, because it's already in the newsletter for "
                  f"{list_dates(runs)}")
        else:
            print(f"  - {name}: included, because it hasn't run in {send_date:%B %Y}")
    print(f"  Ad slots in this newsletter: {len(AD_RE.findall(page))}")
    return page


def mark_new(posts, sent_html):
    """Set post["new"] to True or False, or to None if there's nothing to compare with."""
    known = any(was_sent(post["url"], sent_html) for post in posts)
    for post in posts:
        post["new"] = (not was_sent(post["url"], sent_html)) if known else None
    return known


def was_sent(url, sent_html):
    # The lookahead keeps a slug from matching a longer one that starts the same way.
    return bool(url and re.search(re.escape(url) + r'(?=["?])', sent_html))


def choose_posts(posts, args, settings):
    chosen = select_posts(posts, args, settings)
    if args.lead:
        lead = [post for post in chosen if post["slug"] == args.lead]
        if not lead:
            fail(f"--lead {args.lead} isn't one of the posts in this newsletter: "
                 f"{', '.join(post['slug'] for post in chosen)}")
        chosen = lead + [post for post in chosen if post["slug"] != args.lead]
    return chosen


def select_posts(posts, args, settings):
    if args.slugs:
        by_slug = {post["slug"]: post for post in posts}
        wanted = [slug.strip() for slug in args.slugs.split(",") if slug.strip()]
        missing = [slug for slug in wanted if slug not in by_slug]
        if missing:
            fail(f"Not in the template: {', '.join(missing)}. Available: {', '.join(by_slug)}. "
                 "For older posts, raise number_of_posts in newslettertemplate.html.")
        return [by_slug[slug] for slug in wanted]
    if args.posts:
        if not 1 <= args.posts <= len(posts):
            fail(f"--posts must be between 1 and {len(posts)}, the number in the template.")
        return posts[:args.posts]
    if not mark_new(posts, previously_sent_html(settings)):
        fail("Couldn't tell which posts are new, because Mailjet isn't set up yet or none of the "
             "template's posts are in the recent newsletters. Pass --posts N or --slugs a,b,c.")
    new = [post for post in posts if post["new"]]
    if not new:
        fail("Every post in the template has already gone out in a newsletter.")
    return new


# ---------- Building the email ----------

def build_html(template, posts, chosen, subject, preview):
    # Fill the first len(chosen) post positions, and keep whatever sits between them.
    parts = [template[:posts[0]["start"]]]
    for i, post in enumerate(chosen):
        parts.append(post["block"])
        if i < len(chosen) - 1:
            parts.append(template[posts[i]["end"]:posts[i + 1]["start"]])
    # Keep an ad that sits after a post position that this newsletter doesn't use.
    for i in range(len(chosen) - 1, len(posts) - 1):
        parts += [ad.group(0) for ad in AD_RE.finditer(template, posts[i]["end"], posts[i + 1]["start"])]
    parts.append(template[posts[-1]["end"]:])
    page = "".join(parts)

    # Cloudflare adds its analytics script to the page, and it doesn't belong in an email.
    page = re.sub(r"<script\b.*?</script>\s*", "", page, flags=re.S | re.I)
    page = re.sub(r"<title>.*?</title>", lambda _: f"<title>{html.escape(subject)}</title>",
                  page, count=1, flags=re.S)

    # The padding keeps email apps from adding body text after the preview text.
    preheader = ('<span class="preheader" style="display:none;font-size:1px;color:#ffffff;'
                 'line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;">'
                 f'{html.escape(preview)}{"&#847;&zwnj;&nbsp;" * 80}</span>')
    page, count = re.subn(r'<span class="preheader">.*?</span>', lambda _: preheader,
                          page, count=1, flags=re.S)
    if not count:
        fail('The template has no <span class="preheader">, so there is no place for the '
             "preview text. Check _layouts/newsletter.html.")
    if "[[UNSUB_LINK" not in page:
        fail("The template has no [[UNSUB_LINK_EN]] placeholder, so the newsletter would go "
             "out without an unsubscribe link. Check _layouts/newsletter.html.")
    if re.search(r"127\.0\.0\.1|localhost", page):
        fail("The newsletter contains a link to the local site, which subscribers can't open.")
    if re.search(r"\{\{|\{%", page):
        fail("The HTML contains {{ or {%, which Mailjet could treat as template code. "
             "Check the post titles and descriptions.")
    return page


def tag_links(page, lead):
    """Add the tracking tags to the links that go to the site, but not to sponsor links."""
    tags = UTM.format(lead=lead)
    ads = [ad.group(0) for ad in AD_RE.finditer(page)]

    def add(match):
        if any(match.group(0) in ad for ad in ads):
            return match.group(0)
        return match.group(1) + html.escape(tag(html.unescape(match.group(2)), tags)) + match.group(3)

    return SITE_LINK_RE.sub(add, page)


def tag(url, tags):
    return f"{url}{'&' if '?' in url else '?'}{tags}"


def build_text(page, chosen):
    # Ads go after the same post as in the HTML version.
    ads = defaultdict(list)
    for slot in AD_RE.finditer(page):
        after = max(1, page.count("Read more &raquo;", 0, slot.start()))
        link = re.search(r'<a href="([^"]+)"', slot.group(1))
        parts = [to_text(part) for part in re.split(r"</h2>|</p>", slot.group(1))]
        ads[after] += [line for part in parts if part for line in (part, "")]
        ads[after] += ([html.unescape(link.group(1))] if link else []) + ["", ""]

    lines = ["I'd Rather Be Writing", "https://idratherbewriting.com", ""]
    for number, post in enumerate(chosen, 1):
        link = tag(post["url"], UTM.format(lead=chosen[0]["slug"]))
        lines += [post["title"], "", post["summary"], f"Read more: {link}", "", ""]
        lines += ads[number]
    unsubscribe = re.search(r"\[\[UNSUB_LINK\w*\]\]", page).group(0)
    lines += ["Seattle, Washington, USA", f"Unsubscribe: {unsubscribe}", ""]
    return "\n".join(lines)


def load_page(url):
    """Return the final URL and the page's title, or an error."""
    try:
        with fetch(url) as response:
            body = response.read(200_000).decode("utf-8", errors="ignore")
            if "rebrandly.com/broken" in response.geturl():
                # Rebrandly sends a short link that doesn't exist to a page that loads normally.
                return None, "", BROKEN_SHORT_LINK
            title = re.search(r"<title[^>]*>(.*?)</title>", body, re.S)
            return response.geturl(), to_text(title.group(1)) if title else "", None
    except (OSError, ValueError) as error:
        return None, "", error


def simplify(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def check_draft(draft, page, text, settings):
    """Check the draft as it's stored in Mailjet. Return the problems and the warnings."""
    problems, warnings = [], []
    posts = parse_posts(page)
    raw_links = [html.unescape(url) for url in re.findall(r'<a href="([^"]*)"', page)]
    post_links = [next((url for url in raw_links if untag(url) == post["url"]), post["url"])
                  for post in posts]
    sponsor_links = list(dict.fromkeys(html.unescape(url) for ad in AD_RE.findall(page)
                                       for url in re.findall(r'<a href="([^"]*)"', ad)))
    images = list(dict.fromkeys(re.findall(r'<img[^>]*\ssrc="([^"]+)"', page)))
    others = [url for url in dict.fromkeys(raw_links)
              if url.startswith("http") and url not in post_links + sponsor_links]
    urls = list(dict.fromkeys(url for url in post_links + sponsor_links + images + others if url))
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = dict(zip(urls, pool.map(load_page, urls)))

    print("\nPost links:")
    for post, url in zip(posts, post_links):
        name = f"'{post['title']}'"
        target, title, error = results.get(url, (None, "", "there's no link"))
        if error:
            problems.append(f"The link for {name} doesn't work: {url or '(empty)'} ({error})")
            continue
        print(f"  {untag(url)}\n    -> {untag(target)}")
        if not url.startswith(SHORT_LINK):
            problems.append(f"The link for {name} isn't a Rebrandly link: {url}")
        if not target.startswith(SITE):
            problems.append(f"The link for {name} goes to another site: {target}")
        elif simplify(post["title"]) not in simplify(title):
            warnings.append(f"The page for {name} has a different title on the live site: '{title}'. "
                            "Either the link goes to the wrong post, or the post has changes that "
                            "aren't pushed yet.")
        if "utm_source=newsletter" not in target:
            warnings.append(f"The link for {name} doesn't have the Google Analytics tags.")
    for heading, group in (("Sponsor links", sponsor_links), ("Images", images), ("Other links", others)):
        if group:
            print(f"{heading}:")
        for url in group:
            target, _, error = results[url]
            print(f"  {untag(url)}" + (f"\n    -> {untag(target)}" if target and target != url else ""))
            if error and heading == "Images":
                problems.append(f"An image doesn't load: {url} ({error})")
            elif error == BROKEN_SHORT_LINK:
                problems.append(f"This link doesn't work: {url} ({error})")
            elif error:
                # Some sites refuse automated requests, so this might be fine in a browser.
                warnings.append(f"Couldn't load {url} ({error}). Check it in a browser.")
            if heading == "Sponsor links" and not url.startswith(SHORT_LINK):
                warnings.append(f"The sponsor link isn't a Rebrandly link: {url}")

    preview = re.search(r'<span class="preheader"[^>]*>(.*?)</span>', page, re.S)
    sent = previously_sent_html(settings, skip=draft["ID"])
    repeats = [post["title"] for post in posts if was_sent(post["url"], sent)]
    checks = [
        ("The subject is filled in", bool((draft.get("Subject") or "").strip())),
        ("The preview text is filled in",
         bool(preview and re.sub(r"[\s\u034f\u200c]+", "", html.unescape(preview.group(1))))),
        ("The HTML and plain text have an unsubscribe link",
         "[[UNSUB_LINK" in page and "[[UNSUB_LINK" in text),
        ("The plain text has every post", all(post["url"] in text for post in posts)),
        ("Every post has a title and a description",
         all(post["title"] and post["summary"] for post in posts)),
        ("Every image has alt text",
         all(re.search(r'\salt="[^"]+"', image) for image in re.findall(r"<img[^>]*>", page))),
        ("There are no links to the local site", not re.search(r"127\.0\.0\.1|localhost", page + text)),
        ("There are no scripts or template code", not re.search(r"<script|\{\{|\{%", page)),
        ("None of the posts went out before", not repeats),
    ]
    print("Other checks:")
    for label, passed in checks:
        print(f"  {'ok  ' if passed else 'FAIL'}  {label}")
        if not passed:
            problems.append(f"Failed: {label}." + (f" ({', '.join(repeats)})" if "before" in label else ""))
    return problems, warnings


def build(args, settings):
    template = fetch_template(args.live)
    posts = parse_posts(template)
    chosen = choose_posts(posts, args, settings)
    missing = [post["title"] for post in chosen if not post["url"].startswith(SHORT_LINK)]
    if missing:
        fail("These posts need a Rebrandly link (rebrandly in the frontmatter): " + ", ".join(missing))
    page = build_html(template, posts, chosen, args.subject, args.preview)

    print(f"Subject:       {args.subject}")
    print(f"Preview text:  {args.preview}")
    print(f"Posts ({len(chosen)}):")
    for post in chosen:
        print(f"  - {post['title']}")
    if not args.slugs and len(chosen) == len(posts):
        print(f"  Note: This is every post in the template. If more than {len(posts)} posts are "
              "new, raise number_of_posts in newslettertemplate.html.")
    page = apply_monthly_sponsors(page, settings, args.send_on)
    page = tag_links(page, chosen[0]["slug"])
    text = build_text(page, chosen)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "newsletter.html").write_text(page)
    (OUTPUT_DIR / "newsletter.txt").write_text(text)
    print(f"\nWrote {OUTPUT_DIR / 'newsletter.html'}")
    return page, text


# ---------- Setup and drafts ----------

def cmd_setup(args, settings):
    print("Contact lists (MAILJET_LIST_ID). Counts include unsubscribed contacts:")
    for item in api("GET", "/contactslist", Limit=100, IsDeleted="false"):
        print(f"  {item['ID']:>12}  {item.get('SubscriberCount', '?'):>7} contacts  {item.get('Name')}")
    print("\nSenders (MAILJET_SENDER_EMAIL):")
    for item in api("GET", "/sender", Limit=100):
        print(f"  {item['ID']:>12}  {item.get('Status', '?'):<9} {item.get('Email')}")
    print("\nRecent campaigns, to see which list and segment past newsletters used:")
    print_campaigns(api("GET", "/campaigndraft", Sort="ID DESC", Limit=15))


def print_campaigns(campaigns):
    for item in sorted(campaigns, key=lambda c: c["ID"], reverse=True):
        when = item.get("DeliveredAt") or item.get("CreatedAt") or ""
        segment = f" segment={item['SegmentationID']}" if item.get("SegmentationID") else ""
        print(f"  {item['ID']:>12}  {STATUSES.get(item.get('Status'), item.get('Status')):<10}"
              f" {when[:16]:<16}  list={item.get('ContactsListID')}{segment}"
              f"  from={item.get('SenderName')}  {item.get('Subject')}")


def cmd_posts(args, settings):
    posts = parse_posts(fetch_template(args.live))
    if not mark_new(posts, previously_sent_html(settings)):
        print("Can't tell which posts are new, because Mailjet isn't set up yet or none of "
              "these posts are in the recent newsletters.\n")
    labels = {True: "NEW ", False: "sent", None: "?   "}
    for number, post in enumerate(posts, 1):
        print(f"{number}. [{labels[post['new']]}] {post['title']}\n"
              f"     slug: {post['slug']}\n     {post['summary']}\n")


# ---------- Statistics ----------
#
# Mailjet counts every click, but companies run scanners that open each link in an email to
# check it. A scanner clicks several links within seconds, usually right after the email
# arrives and usually including the logo. People click one or two links, often hours later.

def is_bot(agent):
    return bool(agent.get("IsBot")) or agent.get("Browser") in ("Bot", "Headless Chrome")


def user_agents():
    """Mailjet's list of browsers and email apps, saved locally because it rarely changes."""
    saved = OUTPUT_DIR / "useragents.json"
    if saved.exists() and time.time() - saved.stat().st_mtime < 30 * 86400:
        return {item["ID"]: item for item in json.loads(saved.read_text())}
    agents = all_rows("/useragent")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    saved.write_text(json.dumps(agents))
    return {item["ID"]: item for item in agents}


def all_rows(path, **params):
    rows = []
    while True:
        page = api("GET", path, Limit=1000, Offset=len(rows), **params)
        rows += page
        if len(page) < 1000:
            return rows


def seconds(timestamp):
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).timestamp()


def separate_scanners(clicks, sent_at, agents):
    """Return {contact: links clicked by a person} and the set of contacts behind a scanner."""
    by_contact = defaultdict(list)
    for click in clicks:
        by_contact[click["ContactID"]].append(
            (seconds(click["ClickedAt"]), untag(click["Url"]).rstrip("/"), click.get("UserAgentID")))
    people, scanners = {}, set()
    for contact, events in by_contact.items():
        events.sort()
        bursts = [[events[0]]]
        for event in events[1:]:
            if event[0] - bursts[-1][-1][0] > 60:
                bursts.append([event])
            else:
                bursts[-1].append(event)
        links = set()
        for burst in bursts:
            urls = {event[1] for event in burst}
            minutes = (burst[0][0] - sent_at) / 60
            if (minutes < 1 or any(is_bot(agents.get(event[2], {})) for event in burst)
                    or (len(urls) >= 3 and (minutes < 60 or SITE in urls))
                    or (SITE in urls and minutes < 10)):
                scanners.add(contact)
            else:
                links |= urls
        if len(links) >= 4 and SITE in links:  # one link at a time, but still every link
            scanners.add(contact)
        elif links:
            people[contact] = links
    return people, scanners


def newsletter_stats(newsletter_id):
    campaign = (api("GET", "/campaignstatistics", NewsLetter=newsletter_id) or [None])[0]
    if not campaign or not campaign.get("DeliveredCount"):
        return None
    campaign_id, sent = campaign["CampaignID"], campaign["CampaignSendStartAt"]
    with ThreadPoolExecutor(max_workers=3) as pool:
        clicks = pool.submit(all_rows, "/clickstatistics", CampaignID=campaign_id)
        opens = pool.submit(all_rows, "/openinformation", CampaignID=campaign_id)
        content = pool.submit(api, "GET", f"/campaigndraft/{newsletter_id}/detailcontent")
        clicks, opens, content = clicks.result(), opens.result(), content.result()
    agents = user_agents()
    people, scanners = separate_scanners(clicks, seconds(sent), agents)

    # Gmail and most other apps load images when someone opens the email. Apple Mail can load
    # them automatically and doesn't say what it is, so those opens can't be confirmed.
    confirmed, unclear = set(people), set()
    for item in opens:
        agent, contact = agents.get(item.get("UserAgentID"), {}), item["ContactID"]
        if agent.get("Browser") == "Google Mail":
            confirmed.add(contact)
        elif is_bot(agent) or contact in scanners:
            continue
        elif agent.get("Browser") in (None, "Default Browser"):
            unclear.add(contact)
        else:
            confirmed.add(contact)

    page = (content or [{}])[0].get("Html-part") or ""
    count = lambda url: sum(url.rstrip("/") in links for links in people.values())
    ads = {untag(html.unescape(url)) for ad in AD_RE.findall(page)
           for url in re.findall(r'<a href="(https?://[^"]+)"', ad)}
    return {
        "sent": sent, "subject": campaign.get("CampaignSubject"),
        "delivered": campaign["DeliveredCount"],
        "bounced": campaign["BouncedCount"] + campaign["BlockedCount"],
        "unsubscribed": campaign["UnsubscribedCount"], "spam": campaign["SpamComplaintCount"],
        "reported_opens": campaign["OpenedCount"], "confirmed_opens": len(confirmed),
        "unclear_opens": len(unclear - confirmed),
        "reported_clicks": campaign["ClickedCount"], "people": len(people),
        "posts": [(post["title"], count(post["url"])) for post in
                  (parse_posts(page) if POST_RE.search(page) else [])],
        "sponsors": [(url, count(url)) for url in sorted(ads)],
    }


def cmd_stats(args, settings):
    list_id = require(settings, "MAILJET_LIST_ID")
    sent = api("GET", "/campaigndraft", ContactsList=list_id, Status=2, Sort="ID DESC",
               Limit=args.compare + 1)
    if args.id:
        sent = [get_draft(args.id)] + [item for item in sent if item["ID"] < args.id][:args.compare]
    if not sent:
        fail("No newsletters have been sent to this list yet.")
    user_agents()  # load the list once, before the parallel requests need it
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = [item for item in pool.map(newsletter_stats, [item["ID"] for item in sent]) if item]
    if not results:
        fail("Mailjet has no statistics for these newsletters. It keeps them for about a year.")
    latest, earlier = results[0], results[1:]
    percent = lambda item, key: 100 * item[key] / item["delivered"]
    average = lambda value: sum(value(item) for item in earlier) / len(earlier)

    when = datetime.fromisoformat(latest["sent"].replace("Z", "+00:00")).astimezone()
    print(f"{latest['subject']}\nSent {when:%a %b %d, %Y at %I:%M %p} to {latest['delivered']:,} people\n")
    print(f"{'':<34}{'This one':>12}" + (f"{f'Avg of {len(earlier)} before':>18}" if earlier else ""))
    rows = [("People who clicked", lambda i: i["people"], "{:,.0f}"),
            ("  as a share of delivered", lambda i: percent(i, "people"), "{:.1f}%"),
            ("  (clickers Mailjet reports)", lambda i: i["reported_clicks"], "{:,.0f}"),
            ("Confirmed opens", lambda i: percent(i, "confirmed_opens"), "{:.1f}%"),
            ("  (opens Mailjet reports)", lambda i: percent(i, "reported_opens"), "{:.1f}%"),
            ("Unsubscribed", lambda i: i["unsubscribed"], "{:,.0f}"),
            ("Spam complaints", lambda i: i["spam"], "{:,.0f}"),
            ("Bounced or blocked", lambda i: i["bounced"], "{:,.0f}")]
    for label, value, style in rows:
        print(f"{label:<34}{style.format(value(latest)):>12}"
              + (f"{style.format(average(value)):>18}" if earlier else ""))
    print("\nPeople who clicked each post, in the order they appeared:")
    for title, count in latest["posts"]:
        print(f"  {count:>5}  {title}")
    for url, count in latest["sponsors"]:
        print(f"  {count:>5}  Sponsor: {url}")
    age = (time.time() - seconds(latest["sent"])) / 86400
    if age < 3:
        print(f"\nNOTE: This went out {age:.1f} days ago, so the numbers will still go up. About three "
              "quarters of the clicks from people come in the first day.")


# ---------- Commands ----------

def cmd_build(args, settings):
    build(args, settings)


def cmd_draft(args, settings):
    list_id = int(require(settings, "MAILJET_LIST_ID"))
    sender_email = require(settings, "MAILJET_SENDER_EMAIL")
    test_email = require(settings, "MAILJET_TEST_EMAIL")
    if args.id:
        status = get_draft(args.id).get("Status")
        if status != 0:
            fail(f"Campaign {args.id} is {STATUSES.get(status, status)}, so it can't be edited.")

    page, text = build(args, settings)
    fields = {
        "Locale": "en_US",
        "Title": f"Newsletter {date.today().isoformat()}",
        "Subject": args.subject,
        "SenderEmail": sender_email,
        "SenderName": settings.get("MAILJET_SENDER_NAME") or "Tom Johnson",
        "ContactsListID": list_id,
        "EditMode": "html2",
    }
    if settings.get("MAILJET_SEGMENT_ID"):
        fields["SegmentationID"] = int(settings["MAILJET_SEGMENT_ID"])
    for sender in api("GET", "/sender", Limit=100):
        if sender.get("Email", "").lower() == sender_email.lower() and sender.get("Status") == "Active":
            fields["Sender"] = str(sender["ID"])

    if args.id:
        api("PUT", f"/campaigndraft/{args.id}", fields)
        draft_id = args.id
        print(f"\nUpdated draft {draft_id}.")
    else:
        draft_id = api("POST", "/campaigndraft", fields)[0]["ID"]
        print(f"\nCreated draft {draft_id}.")
    api("POST", f"/campaigndraft/{draft_id}/detailcontent", {"Html-part": page, "Text-part": text})

    if args.no_test:
        print("Skipped the test email.")
    else:
        api("POST", f"/campaigndraft/{draft_id}/test", {"Recipients": [{"Email": test_email}]})
        print(f"Sent a test to {test_email}.")
    print(f"\nTo revise it:  run draft again with --id {draft_id}"
          f"\nTo check it:   python3 newsletter.py send --id {draft_id}   (a dry run)")


def get_draft(draft_id):
    found = api("GET", f"/campaigndraft/{draft_id}")
    if not found:
        fail(f"No campaign found with ID {draft_id}.")
    return found[0]


def parse_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' isn't a date like 2027-01-05")


def parse_send_time(value):
    try:
        when = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        fail(f"Couldn't read the time '{value}'. Use a format like 2027-01-05T07:30 (local time).")
    when = when.astimezone(timezone.utc)  # a time without a zone is treated as local
    if when < datetime.now(timezone.utc) + timedelta(minutes=5):
        fail(f"{value} isn't at least five minutes from now.")
    if when.astimezone().weekday() >= 5:
        fail(f"{when.astimezone():%B %d} is a {when.astimezone():%A}. Newsletters go out on weekdays only.")
    return when


def next_send_time():
    """The next weekday at 9 a.m., leaving at least 15 minutes to review the draft."""
    when = datetime.now().replace(hour=SEND_HOUR, minute=0, second=0, microsecond=0)
    while when.weekday() >= 5 or when < datetime.now() + timedelta(minutes=15):
        when += timedelta(days=1)
    return when


def cmd_send(args, settings):
    if args.confirm_recipients is not None and not (args.at or args.now):
        fail("Add --at TIME with the time that Tom approved. The dry run prints the full command.")
    if args.now and datetime.now().weekday() >= 5:
        fail("Newsletters go out on weekdays only. Nothing was sent.")
    at = args.at or f"{next_send_time():%Y-%m-%dT%H:%M}"
    when = None if args.now else parse_send_time(at)
    draft = get_draft(args.id)
    if draft.get("Status") != 0:
        fail(f"Campaign {args.id} is {STATUSES.get(draft.get('Status'), draft.get('Status'))}, "
             "not a draft. Nothing was sent.")
    list_id = draft.get("ContactsListID")
    if str(list_id) != require(settings, "MAILJET_LIST_ID"):
        fail(f"The draft uses list {list_id}, which isn't the MAILJET_LIST_ID in "
             f"{SETTINGS_FILE.name}. Nothing was sent.")
    stored = (api("GET", f"/campaigndraft/{args.id}/detailcontent") or [{}])[0]
    content, text = stored.get("Html-part") or "", stored.get("Text-part") or ""
    if "[[UNSUB_LINK" not in content:
        fail("The draft has no unsubscribe link. Nothing was sent.")
    send_date = (when.astimezone() if when else datetime.now()).date()
    notes = []
    for name in MONTHLY_SPONSORS:
        runs = sponsor_runs(settings, name, send_date)
        rebuild = (f"Run draft again with --id {args.id} --send-on {send_date} to rebuild it for "
                   "that date.")
        if name in sponsors_in(content) and runs:
            fail(f"The draft has the {name} ad, which is already in the newsletter for "
                 f"{list_dates(runs)}. {rebuild} Nothing was sent.")
        if name not in sponsors_in(content) and not runs:
            notes.append(f"The {name} ad hasn't run in {send_date:%B %Y}, and this draft doesn't "
                         f"have it. {rebuild}")
    contact_list = api("GET", f"/contactslist/{list_id}")[0]
    count = contact_list["SubscriberCount"]

    print(f"Draft:      {args.id}")
    print(f"Subject:    {draft.get('Subject')}")
    print(f"From:       {draft.get('SenderName')} <{draft.get('SenderEmail')}>")
    print(f"List:       {contact_list.get('Name')} ({count} contacts, including unsubscribed and "
          "excluded ones, who won't get it)")
    print(f"Ads:        {', '.join(sorted(sponsors_in(content))) or 'no monthly sponsor'}")
    if draft.get("SegmentationID"):
        print(f"Segment:    {draft['SegmentationID']}")
    print("Posts:      " + "\n            ".join(p["title"] for p in parse_posts(content)))
    print("When:       " + (f"{when.astimezone():%a %b %d, %Y at %I:%M %p %Z} ({when:%H:%M} UTC)"
                            if when else "immediately"))

    problems, warnings = check_draft(draft, content, text, settings)
    for note in notes + warnings:
        print(f"\nNOTE: {note}")
    if problems:
        fail("Fix these before sending. Nothing was sent.\n  - " + "\n  - ".join(problems))

    if args.confirm_recipients is None:
        print("\nThe draft passed the checks. This was a dry run, and nothing was sent or scheduled. "
              "After Tom approves it, run:\n"
              f"  python3 newsletter.py send --id {args.id} {'--now' if args.now else '--at ' + at} "
              f"--confirm-recipients {count}")
        return
    if args.confirm_recipients != count:
        fail(f"--confirm-recipients is {args.confirm_recipients}, but the list has {count} "
             "contacts. Nothing was sent.")
    if when:
        api("POST", f"/campaigndraft/{args.id}/schedule", {"Date": f"{when:%Y-%m-%dT%H:%M:%SZ}"})
        print(f"\nScheduled. To cancel: python3 newsletter.py cancel --id {args.id}")
    else:
        api("POST", f"/campaigndraft/{args.id}/send")
        print(f"\nSending. To check on it: python3 newsletter.py status --id {args.id}")


def cmd_cancel(args, settings):
    draft = get_draft(args.id)
    if draft.get("Status") != 1:
        fail(f"Campaign {args.id} is {STATUSES.get(draft.get('Status'), draft.get('Status'))}, "
             "not scheduled.")
    api("DELETE", f"/campaigndraft/{args.id}/schedule")
    print(f"Canceled the scheduled send of '{draft.get('Subject')}'. It's a draft again.")


def cmd_status(args, settings):
    if args.id:
        print_campaigns([get_draft(args.id)])
    else:
        print_campaigns(api("GET", "/campaigndraft", Sort="ID DESC", Limit=10))


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    source = argparse.ArgumentParser(add_help=False)
    source.add_argument("--live", action="store_true",
                        help="read the template from the published site instead of the local one")
    content = argparse.ArgumentParser(add_help=False, parents=[source])
    content.add_argument("--subject", required=True)
    content.add_argument("--preview", required=True, help="preview text shown after the subject")
    content.add_argument("--send-on", type=parse_date, default=next_send_time().date(), metavar="DATE",
                         help="planned send date, such as 2027-01-05 (default: the next weekday that "
                              "still has a 9 a.m. slot); decides whether the once-a-month ads are "
                              "included")
    content.add_argument("--lead", metavar="SLUG",
                         help="put this post first and keep the others in their usual order")
    which = content.add_mutually_exclusive_group()
    which.add_argument("--posts", type=int, metavar="N", help="use the N most recent posts")
    which.add_argument("--slugs", help="use these posts, in this order (comma-separated slugs)")

    commands.add_parser("setup", help="list contact lists, senders, and recent campaigns")
    commands.add_parser("posts", parents=[source], help="show the template's posts")
    stats = commands.add_parser("stats", help="show how the last newsletter did")
    stats.add_argument("--id", type=int, help="show this newsletter instead of the last one")
    stats.add_argument("--compare", type=int, default=5, metavar="N",
                       help="compare it with the N newsletters before it (default: 5)")
    commands.add_parser("build", parents=[content], help="build the newsletter locally")
    draft = commands.add_parser("draft", parents=[content], help="create a draft and send a test")
    draft.add_argument("--id", type=int, help="update this draft instead of creating one")
    draft.add_argument("--no-test", action="store_true", help="don't email a test copy")
    send = commands.add_parser("send", help="check a draft and schedule it")
    send.add_argument("--id", type=int, required=True)
    timing = send.add_mutually_exclusive_group()
    timing.add_argument("--at", metavar="TIME",
                        help="when to send it, for example 2027-01-05T09:00 (local time, weekdays "
                             "only; default for a dry run: the next weekday at 9 a.m.)")
    timing.add_argument("--now", action="store_true", help="send it immediately instead")
    send.add_argument("--confirm-recipients", type=int, metavar="COUNT",
                      help="contact count from the dry run; without this, nothing is sent")
    cancel = commands.add_parser("cancel", help="cancel a scheduled send")
    cancel.add_argument("--id", type=int, required=True)
    status = commands.add_parser("status", help="show recent campaigns")
    status.add_argument("--id", type=int)

    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args, load_settings())


if __name__ == "__main__":
    main()
