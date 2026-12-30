---
name: send-newsletter
description: Check how the last email newsletter did, build a new one from Tom's latest blog posts, load it into Mailjet as a campaign draft, email Tom a test copy, check every link, and schedule it for subscribers after he approves. Use when the user says "send the newsletter," "create a newsletter," "draft the newsletter," "email my latest posts," or similar.
metadata:
  author: tomjohnson
  version: "1.2"
---

# Send the newsletter

This skill turns the latest blog posts into an email newsletter and sends it through Mailjet. The script `newsletter.py` in the repo root does the mechanical work. It reads the rendered template from the local Jekyll site at `http://127.0.0.1:4000/newslettertemplate/`, removes the posts that already went out in earlier newsletters, adds the subject and preview text, and creates the campaign draft through the Mailjet API. Your job is to report how the last newsletter did, choose the lead post, write the subject and preview text, send Tom a test, check the links and content, and get his approval. Work through Steps 1 to 7 without stopping to ask questions, and then ask for his approval in Step 8.

## Approval rule

Invoking this skill authorizes you to create a draft and email a test copy to Tom. It doesn't authorize sending to subscribers.

An email to the list can't be taken back. Run `send` with `--confirm-recipients` only after Tom has received the test for the current version of the draft and has told you to send it, in the current conversation. If you change the draft after he approves it, send a new test and ask again. The `--confirm-recipients` count is a safety check against sending the wrong draft or list. It isn't a substitute for Tom's approval.

## First-time setup

Skip this section if `python3 newsletter.py status` lists recent campaigns and `mailjet.local.env` exists.

1. Ask Tom to add his Mailjet API keys to `~/.zshrc`, next to `REBRANDLY_API_KEY`. The keys are in Mailjet under **Account Settings > API Keys**. He should add them himself and not paste them into the chat.

   ```bash
   export MJ_APIKEY_PUBLIC="..."
   export MJ_APIKEY_PRIVATE="..."
   ```

   The script reads `~/.zshrc` directly, so there's no need to restart the terminal. Never print the keys, and never write them to a file in the repo. The repo is public.

2. Look up the list and sender:

   ```bash
   python3 newsletter.py setup
   ```

   Find the past blog newsletters in the list of recent campaigns (for example, "Latests posts from I'd Rather Be Writing" from December 14, 2026), and note the list ID, segment, and sender name they used. The blog newsletter goes to the current subscribers list. The AI Book Club emails used a separate list, so don't copy the settings from those.

3. Copy `mailjet.local.env.example` to `mailjet.local.env` and fill in the values. This file is gitignored. Confirm the list name and contact count with Tom before you continue.

## Step 1: Start the local site

If `http://127.0.0.1:4000/newslettertemplate/` already loads, skip this step. Otherwise, start the site in the background and wait for the page to load, which takes about 40 seconds:

```bash
./test.sh
```

The local site includes edits that haven't been pushed, so there's no need to push anything to build the newsletter. When you're finished, stop the server if you started it. To use the published template instead, add `--live` to the `posts`, `build`, or `draft` command.

## Step 2: Check how the last newsletter did

```bash
python3 newsletter.py stats
```

Do this before every new newsletter, and give Tom the results in a few sentences. Include how many people clicked, how that compares with the five newsletters before it, which posts did best, and how many people clicked the sponsor. If something stands out (for example, a topic that did much better than usual), say how it might affect the new newsletter.

Use the numbers for people and confirmed opens, not the ones that Mailjet reports. About two thirds of the reported clicks come from security scanners at companies, which open every link in an email to check it. The script finds them by their timing and by the number of links they click. For background, see `pages/general/newsletter-stats.md`.

Google Analytics can also show what readers did on the site after they clicked. The links in each newsletter have tags with the source `newsletter`, the medium `email`, and the campaign `newsletter-SLUG`, where `SLUG` is the first post. If you have access to Tom's Google Analytics, look up the sessions and engagement time for the last campaign. Newsletters sent before 2027 don't have the tags. Some scanners show up in Google Analytics too, so don't treat its session count as the number of people.

## Step 3: See which posts are new

```bash
python3 newsletter.py posts
```

Tom usually writes two to four posts between newsletters, and the number varies. The script compares the template with the last eight newsletters sent to the list and marks each post as `NEW` or `sent`. The `draft` command leaves out the ones marked `sent`, so don't change `number_of_posts` in `newslettertemplate.html` to match the number of new posts. Check the following:

- **Is a recent post missing?** Look for `published: false` in the post's frontmatter, and tell Tom.
- **Are all of the posts new?** If every post is marked `NEW`, older new posts might be cut off. In this case, raise `number_of_posts` until at least one post is marked `sent`.
- **Is a new post not on the live site yet?** The local site can show posts that haven't been pushed. Subscribers would get a broken link, so the post has to be live before the newsletter goes out. The check in Step 7 catches this.
- **Are there typos in the descriptions?** The descriptions come from each post's `description` frontmatter, and subscribers read them as is. If you find a mistake, include the fix in your summary in Step 8.

## Step 4: Choose the strongest post

The first post gets about three times as many clicks as any other post, so the strongest post always goes first. Use your own judgment to choose it, and don't ask Tom. Tell him which post you chose and why in Step 8, and he'll correct you if it's the wrong one. If he already named the lead post in his request, use that one.

To choose, look at what has done well. In 2026, the top posts were about careers, the future of tech writing, and Tom's own opinions on how to work. Posts about the mechanics of making docs work for agents got about a quarter to a third as many clicks. Announcements, recordings, and site updates rarely make a good lead. The results from Step 2 are more recent, so give them weight too.

## Step 5: Write the subject and preview text

Lead the subject with the post that you chose, using its title or a shortened version of it. Then summarize the other posts, either in the rest of the subject or in the preview text, which appears after the subject in the inbox. Tom approved the following example, which covered four posts:

- **Subject:** `Tech comm predictions for 2027, a roadmap for agent-focused docs, and other posts`
- **Preview text:** `Plus 2026 site analytics, a new agent traffic report, and making agent analytics actionable`

Don't use a general subject such as "Latest posts from I'd Rather Be Writing." Tom prefers a specific one. (In 2026, both kinds had about the same open rate, so don't tell him that a specific subject gets more opens.)

Keep the preview text under about 100 characters. Name the topics plainly, without clickbait, emoji, or marketing language, and follow the writing style rules in `CLAUDE.md`.

## Step 6: Create the draft and send the test

```bash
python3 newsletter.py draft --lead SLUG --subject "SUBJECT" --preview "PREVIEW TEXT"
```

The `--lead` option puts the strongest post first and keeps the other new posts after it, newest first. The slugs are in the output of the `posts` command. To choose the posts yourself, add one of these options:

- `--posts 3` uses the three most recent posts.
- `--slugs slug-a,slug-b` uses only those posts, in that order.

The script creates the draft and emails a test copy to `MAILJET_TEST_EMAIL`. Note the draft ID that it prints. The script stops if a post doesn't have a Rebrandly link. In that case, tell Tom which post it is, because `post.sh` normally creates the link when he publishes.

Before you create a draft, run `python3 newsletter.py status`. If there's already an unsent newsletter draft, reuse it by adding `--id DRAFT_ID` to the `draft` command. Without `--id`, the script creates a second draft.

The script also adds the Google Analytics tags to the links that go to the site. It doesn't tag sponsor links.

### Ads that run once a month

The Mintlify ad runs in at most one newsletter per calendar month. The script checks the newsletters that were already sent or scheduled for that month, and leaves the ad out if it already ran. The output lists each ad and says why it was included or left out.

The rule depends on the month when the newsletter goes out, and not when you create the draft. The script assumes that it goes out at the next default time, which is the next weekday at 9 a.m. If it's going out on another day, add the date, for example `--send-on 2027-01-05`. The `send` command checks again, and refuses to send a draft with an ad that already ran that month. If the ad is still due that month and the draft doesn't have it, `send` prints a note. In both cases, rebuild the draft with the command that it suggests.

The ad is a short text item after the first post, with "(Sponsor)" in the title. Text items get about four times as many clicks as the banner that used to be at the bottom. To change the ad, edit the `ad_slot` block in `_layouts/newsletter.html`. If Tom adds or drops a sponsor with a monthly limit, update `MONTHLY_SPONSORS` near the top of `newsletter.py`.

### Revising the draft

To revise the draft, run the same command again with `--id DRAFT_ID`. This sends a new test. Repeat Step 7 after every revision.

## Step 7: Check the links and the draft

After the test goes out, run `send` without `--confirm-recipients`. This is a dry run, and it doesn't send or schedule anything:

```bash
python3 newsletter.py send --id DRAFT_ID
```

The dry run reads the draft back from Mailjet and checks the following:

- Every post link is a Rebrandly link (`https://idbwrtng.com/...`), it works, and it goes to the right post on the live site.
- The Google Analytics tags are still there after the redirect.
- The sponsor links, the images, and the other links load.
- The subject, preview text, unsubscribe links, plain text version, descriptions, and alt text are all there.
- None of the posts went out in an earlier newsletter, and the sponsor hasn't already run that month.

If it reports a problem, fix it, run `draft` again with `--id`, and repeat the dry run. It also prints notes, which don't block the send. Read each one, and mention it in Step 8 if it matters. For example, a note about a different title usually means that a post has changes that Tom hasn't pushed yet.

Then do the checks that the script can't do:

- If you have access to Tom's Gmail, find the test message. Confirm that it arrived with the right subject, posts, and order.
- Read the whole email for typos, cut-off descriptions, and anything that's out of date, such as an event that already happened.
- Confirm that the subject and preview text match the posts in the email.

## Step 8: Ask Tom to confirm

Give Tom a short summary with the following details:

- The subject and preview text
- The posts, in order, and why you chose the first one
- The results of the link check and the other checks
- Whether the Mintlify ad is included, and why
- The list name and contact count
- The day and time that it will go out

The default time is 9 a.m. Pacific on the next weekday, and the dry run prints it. Never schedule a newsletter for a Saturday or Sunday. The script refuses weekend times, but it doesn't know about holidays. If the date is a holiday, such as January 1, suggest the next weekday that isn't one. Then repeat the dry run with that time, for example `--at 2027-01-04T09:00`. If the new date is in a different month, rebuild the draft with `--send-on` first, because the ad might change.

End with a confirmation question that names the list and the time. For example: "If the test email looks good to you, should I schedule the newsletter to go to the entire list on Monday, January 4, at 9 a.m.?"

Stop here and wait for his answer.

## Step 9: Schedule it

After Tom says yes, run the exact command that the dry run printed. It includes the time and the contact count:

```bash
python3 newsletter.py send --id DRAFT_ID --at 2027-01-04T09:00 --confirm-recipients COUNT
```

The script repeats all of the checks from Step 7, and stops if one fails. If Tom asks to send it immediately, use `--now` instead of `--at TIME`. This also works only on weekdays.

To cancel a scheduled newsletter, run `python3 newsletter.py cancel --id DRAFT_ID`. There's no way to cancel one that was sent immediately.

If the command fails or times out, don't run it again right away. Run `python3 newsletter.py status --id DRAFT_ID` first, because the request might have gone through.

## Step 10: Confirm and report

Run `python3 newsletter.py status --id DRAFT_ID` and confirm that the status is `scheduled` (or `sent`, if you used `--now`). Report the subject, the number of posts, the contact count, and the send time, and give Tom the command to cancel it. The contact count includes people who unsubscribed and people Tom excluded. Mailjet skips both groups, so the number of emails delivered is lower.

## Check these on the first real send

The draft, test, and dry run steps were confirmed against the real Mailjet account on December 29, 2026. The preview text, unsubscribe links (HTML and plain text), link checks, and detection of already-sent posts all worked. The following steps have only been tested against a mock Mailjet server. Check them the first time you use them, and then delete this section:

- `send` with `--confirm-recipients`, using `--at` or `--now`. Confirm the result with `status`.
- `cancel`. Confirm that the campaign goes back to `draft`.

## Reference

| File | Purpose |
|---|---|
| `newsletter.py` | The script. Run it with `--help` to see all of the options |
| `pages/general/newsletter-stats.md` | The public report on how the newsletter did in 2026 |
| `mailjet.local.env` (gitignored) | List ID, sender, and test address |
| `~/.zshrc` | Mailjet API keys |
| `newslettertemplate.html` | The template page. Sets `number_of_posts` |
| `_layouts/newsletter.html` | The email's HTML, including the sponsor slot |
| `~/Library/Caches/idratherbewriting-newsletter/` | The last newsletter that the script built. It's outside the repo so that Jekyll doesn't rebuild the site after each run |

The script depends on some details in `_layouts/newsletter.html`: the `<h2>` and "Read more" structure of each post, the `<span class="preheader">` element, and the `[[UNSUB_LINK_EN]]` placeholder. If any of these change, the script stops with an error that says what's missing.

The script also removes the analytics script that Cloudflare adds to the page. When the source is copied from a browser by hand, that script ends up in the email, as it did in the December 14, 2026 newsletter.
