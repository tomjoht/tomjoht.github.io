---
title: "Submit requests through Postman"
permalink: learnapidoc/docapis_postman.html
categories:
- api-doc
keywords:
course: "Documenting REST APIs"
weight: 2.3
sidebar: docapis
section: likeadeveloper
path1: learnapidoc/likeadeveloper.html
last-modified: 2026-10-17
redirect_from:
- /learnapidoc/postman_request.html
- /ai/docapis_postman.html
---

{% include coffeeshopbook.html %}

When you're testing endpoints with different parameters, you can use one of the many GUI REST clients available to make the requests. (By "GUI," I mean there's a graphical user interface with boxes and buttons for you to click.) You can also use [curl](docapis_install_curl.html) (which we'll cover soon), but GUI clients tend to simplify testing with REST APIs.

* TOC
{:toc}

## Why use a GUI client

With a GUI REST client, you can:

*  Save your requests (and numerous variations) in a way that's easy to run again
*  More easily enter information in the right format
*  See the response in a prettified JSON view or a raw format
*  Easily include header information

With a GUI REST client, you won't have to worry about getting curl syntax right and analyzing requests and responses from the command line.

## Popular GUI clients

Some popular GUI clients include the following:

* [Postman](https://www.postman.com/)
* [Insomnia](https://insomnia.rest/)
* [Bruno](https://www.usebruno.com/)
* [Hoppscotch](https://hoppscotch.io/)

Of the various GUI clients available, Postman is probably the best option, since it allows you to save both calls and responses, is free, works on both Mac and PC, and is easy to configure.

## Current Postman Features

Postman has evolved significantly and now offers many advanced features beyond basic API testing:

* **Postman Flows** - Visual API workflow tool for creating complex API workflows
* **Spec Hub** - Centralized API specification management and governance
* **Agent Mode** - AI assistance that sends requests, fixes errors, and updates tests based on natural language instructions
* **VS Code Extension** - Seamless Postman integration within VS Code
* **Postman CLI** - Command-line interface for automation and CI/CD integration
* **Workspaces** - Team collaboration features for sharing collections and environments
* **Environment Variables** - Secure management of API keys and configuration
* **Monitors** - Automated API testing and monitoring
* **Mock Servers** - Create mock APIs for development and testing

For comprehensive learning resources, visit the [official Postman documentation](https://learning.postman.com/).

{: .note}
A lot of times, abstract concepts don't make sense until you can contextualize them with an action. In this course, I'm following more of an "experience-first" methodology. After you do an activity, we'll explore the concepts in more depth. So if it seems like I'm glossing over concepts now, such as what a GET method is or an endpoint, hang in there. When we deep dive into these points in [Documenting API endpoints](docendpoints.html), these concepts will be a lot clearer.

{% include random_ad2.html %}


## <i class="fa fa-user-circle"></i> Activity: Make requests with Postman {#make_postman_requests}

In this exercise, you'll use Postman to make a request using OpenWeatherMap's [current weather data API endpoint](https://openweathermap.org/api/current). To make the request:

1.  If you haven't already done so, download and install the Postman app at [https://www.postman.com/downloads/](https://www.postman.com/downloads/). (You can also use the web version of Postman, but the desktop app works more reliably with the activities in this course.)
2.  Start the Postman app and sign in when prompted. Close any welcome screens so you can make a request.
3.  Click the **+** tab to create a new tab. Insert the following endpoint into the box next to **GET**: `https://api.openweathermap.org/data/2.5/weather`
4.  Click the **Params** tab (below the box where you inserted the endpoint) and then add the following three parameters in the **key** and **value** rows:

    * key: `zip` / value: `95050`
    * key: `units` / value: `imperial`
    * key: `appid`/ value: &lt;insert your own API key&gt;

    For the value for `appid`, use your own API key (see [Get authorization keys](docapis_get_auth_keys.html)). Your Postman UI should look like this:

    <img src="{{site.api_media}}/postmanopenweatherapi3.png" class="medium"/>

	  When you add these parameters, they appear as a query string to the endpoint URL in the GET box. For example, your endpoint will now look like this: `https://api.openweathermap.org/data/2.5/weather?zip=95050&units=imperial&appid=APIKEY` (but with different query string values and with your own API key instead of `APIKEY`). Query string parameters appear after the question mark `?` symbol and are separated by ampersands `&`. The order of query string parameters doesn't matter.

    Note that many APIs pass the API key in the header rather than as a query string parameter in the request URL. (If that were the case, you would click the **Headers** tab and insert the required key-value pairs in the header. But OpenWeatherMap passes the API key as a query string parameter.)

5.  Click **Send**.

	  The response appears in the lower pane. For example:

    <img src="{{site.api_media}}/postmanopenweatherapiresponse3.png" class="medium"/>

### Authentication methods in Postman

Besides API keys in query strings, Postman supports other authentication methods on the **Authorization** tab:

* **API Key** - Passed in headers or query parameters (as shown above)
* **Bearer Token** - Used in Authorization header for OAuth 2.0 and JWT tokens
* **OAuth 2.0** - Complete OAuth flows with automatic token management
* **Basic Auth** - Username/password authentication
* **Digest Auth** - Challenge-response authentication
* **AWS Signature** - For AWS API authentication
* **NTLM Authentication** - Windows authentication

For sensitive data like API keys, use Postman's **Environment Variables** feature to store them securely and avoid hardcoding them in your requests.

### Save the request

1.  In Postman, click the **Save** button (above Send). The Save Request dialog box appears.
1.  In the **Request name** box, type a friendly name for the request, such as "OpenWeatherMap Current API."
1.  In the **Request description (Optional)** field, type a description such as "gets the current weather for 95050 in imperial units."
3.  Scroll down a bit and click **New Collection** to create a folder to save the request in. Name your new collection (e.g., "OpenWeatherMap") and click the check mark or **Create** button. Then select the new collection you just created.

    After you create the collection, the Save button will be enabled. Your Postman collection dialog should look something like this:

    <figure><img class="docimage small" src="{{site.api_media}}/postmancollectiondialog2.png" alt="Collection dialog box" /><figcaption>Collection dialog box</figcaption></figure>

4.  Click **Save**.

    Saved requests appear in the left side pane on the Collections tab. (If you don't see the Collections pane, click the **Show Sidebar** button <img src="{{site.api_media}}/show_hide_sidebar.png" style="width: 20px"/> in the lower-left corner to expand it.

### (Optional) Make a request for the OpenWeatherMap 5 day forecast

Now instead of getting the current weather, let's use another OpenWeatherMap endpoint to get the forecast. Enter details into Postman for the [5 day forecast request](https://openweathermap.org/api/forecast5). In Postman, you can click a new tab, or click the arrow next to Save and choose **Save As**. Then choose your collection and request name.

A sample endpoint for the 5 day forecast, which specifies location by zip code, looks like this:

```bash
https://api.openweathermap.org/data/2.5/forecast?zip=95050,us
```

Add in the query parameters for the API key and units:

```bash
https://api.openweathermap.org/data/2.5/forecast?zip=95050&appid=APIKEY&units=imperial
```

(In the above code, replace `APIKEY` with your own API key.)

Observe how the response contains a `list` that provides the forecast details for five days. The list contains 40 entries, one for every three hours.

### (Optional) Make one more OpenWeatherMap API request

Make one more OpenWeatherMap API request, this time changing the way you specify the location. Instead of specifying the location by zip code, specify the location using `lat` and `lon` geocoordinates instead. For example:

```bash
https://api.openweathermap.org/data/2.5/weather?lat=37.3565982&lon=-121.9689848&units=imperial&appid=APIKEY
```

(In the above code, replace `APIKEY` with your actual API key.)

Postman has a lot of other functionality you can use. We'll revisit Postman later in the course for some other activities.

{% include random_ad3.html %}

## Other REST clients

Although Postman is a popular REST client, you can also use others, such as [Insomnia](https://insomnia.rest/), [Bruno](https://www.usebruno.com/), [Hoppscotch](https://hoppscotch.io/), and [RapidAPI for Mac](https://paw.cloud/) (formerly Paw).

## <i class="fa fa-user-circle"></i> Enter several requests for the Xweather API into Postman

Now let's switch APIs a bit and see some weather information from the [Xweather API](https://www.xweather.com/), which you explored a bit in [Scenarios for using a weather API](docapis_scenario_for_using_weather_api.html#xweather). Constructing the endpoints for the Xweather API is a bit more complicated since there are many different queries, filters, and other parameters you can use to configure the endpoint.

{% include ads.html %}

Here are a few pre-configured requests to configure for Xweather. You can paste the requests directly into the URL request box in Postman (after customizing the `CLIENTID` AND `CLIENTSECRET` values), and the parameters will auto-populate in the parameter fields.

As with the OpenWeather Map API, the Xweather API doesn't use a Header field to pass the API keys &mdash; the key and secret are passed directly in the request URL as part of the query string.

{: .note}
When you make the following requests, insert your own values for the <code>CLIENTID</code> and <code>CLIENTSECRET</code> (assuming you retrieved them in [Get the authorization keys](docapis_get_auth_keys.html#xweather_apikey)).

Get the weather forecast for your area using the [observations endpoint](https://www.xweather.com/docs/weather-api/endpoints/observations/):

```
https://data.api.xweather.com/observations/Santa+Clara,CA?client_id=CLIENTID&client_secret=CLIENTSECRET&limit=1
```

Get the weather from a city on the equator &mdash; Chimborazo, Ecuador using the same [observations endpoint](https://www.xweather.com/docs/weather-api/endpoints/observations/):

```bash
https://data.api.xweather.com/observations/Chimborazo,Ecuador?client_id=CLIENTID&client_secret=CLIENTSECRET&limit=1
```

Find out if all the country music in Knoxville, Tennessee is giving people migraines using the [indices endpoint](https://www.xweather.com/docs/weather-api/endpoints/indices/):

```bash
https://data.api.xweather.com/indices/migraine/Knoxville,TN?client_id=CLIENTID&client_secret=CLIENTSECRET
```

You're thinking of moving to Arizona, but you want to find a place that's cool. Use the [normals endpoint](https://www.xweather.com/docs/weather-api/endpoints/normals/):

```bash
https://data.api.xweather.com/normals/flagstaff,az?client_id=CLIENTID&client_secret=CLIENTSECRET&limit=5&filter=hassnow
```

{: .tip}
With both the OpenWeatherMap and Xweather API, you can also make these requests by simply going to the URL in your address bar (because the API keys are passed in the query string rather than the header). If so, use the [JSON Formatter extension for Chrome](https://chromewebstore.google.com/detail/json-formatter/bcjindcccaagfpapjjmafapmmgkkhgoa) to automatically format the JSON response in the browser view.

By looking at these two different weather APIs, you can see some differences in the way the information is called and returned. However, fundamentally both APIs have endpoints that you can configure with parameters. When you make requests with the endpoints, you get responses that contain information, often in JSON format. This is the core of how REST APIs work &mdash; you send a request and get a response.

{% include image_ad_right.html %}

## Automatically import the Postman collections

Postman has a nifty import feature that will automatically pull in the same requests you've been entering. You can click the Run in Postman buttons below to automatically import these two collections into your own instance of Postman.

{% if site.format == "print" %}

To view these buttons, go to the web page for this content at [https://idratherbewriting.com/learnapidoc/docapis_postman.html](docapis_postman.html).

{% elsif site.format == "web" %}

### OpenWeatherMap API collection

<div class="postman-run-button"
data-postman-action="collection/import"
data-postman-var-1="abd0d0741e8206266958"></div>
<script type="text/javascript">
  (function (p,o,s,t,m,a,n) {
    !p[s] && (p[s] = function () { (p[t] || (p[t] = [])).push(arguments); });
    !o.getElementById(s+t) && o.getElementsByTagName("head")[0].appendChild((
      (n = o.createElement("script")),
      (n.id = s+t), (n.async = 1), (n.src = m), n
    ));
  }(window, document, "\_pm", "PostmanRunObject", "https://run.pstmn.io/button.js"));
</script>

If this button doesn't work for you, copy this [import link](https://www.postman.com/collections/abd0d0741e8206266958).

### Xweather API collection

<div class="postman-run-button"
data-postman-action="collection/fork"
data-postman-visibility="public"
data-postman-var-1="3578416-3a4406a9-ac44-40ed-a055-5eea38f0f541"
data-postman-collection-url="entityId=3578416-3a4406a9-ac44-40ed-a055-5eea38f0f541&entityType=collection&workspaceId=73810636-a2b3-4f75-8a12-ac06e8424d8b"></div>
<script type="text/javascript">
  (function (p,o,s,t,m,a,n) {
    !p[s] && (p[s] = function () { (p[t] || (p[t] = [])).push(arguments); });
    !o.getElementById(s+t) && o.getElementsByTagName("head")[0].appendChild((
      (n = o.createElement("script")),
      (n.id = s+t), (n.async = 1), (n.src = m), n
    ));
  }(window, document, "_pm", "PostmanRunObject", "https://run.pstmn.io/button.js"));
</script>

If this button doesn't work for you, copy this [import link](https://www.postman.com/tomjoht/workspace/xweather/request/3578416-5a7aa9d4-3eee-4977-a18b-98e53c665246?action=share&creator=3578416&ctx=documentation).

{% endif %}

{% include random_ad4.html %}

Clicking the Run in Postman buttons should automatically prompt you to import the collections into Postman. If it doesn't work, copy the import link address and, in Postman, click **Import**. Then paste the address into the import field.

{: .note}
**Note**: The Postman interface may vary slightly depending on your version. If you encounter any issues with the import process, refer to the [official Postman documentation](https://learning.postman.com/docs/getting-started/importing-and-exporting/importing-data/) for the most current instructions.

{: .tip}
If you'd like to learn more about Postman, listen to this [interview with the Postman founder](https://idratherbewriting.com/2018/01/22/postman-for-docs-podcast/). We recorded this as part of the [Write the Docs podcast](https://podcast.writethedocs.org/) and focused on the documentation features within Postman. For more information on creating the Run in Postman buttons, see the [Run in Postman button](docapis_doc_getting_started_section.html#runinpostmanbutton) section in the [Getting started tutorial](docapis_doc_getting_started_section.html).

For the most current Postman documentation and tutorials, visit [learning.postman.com](https://learning.postman.com/).
