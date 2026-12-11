# Oxylabs Python SDK

[![Oxylabs promo code](https://raw.githubusercontent.com/oxylabs/product-integrations/refs/heads/master/Affiliate-Universal-1090x275.png)](https://oxylabs.io/pages/gitoxy?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&utm_campaign=banner&groupid=877)

<a href="https://oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&utm_campaign=banner&groupid=877"><img src="https://img.shields.io/badge/🚀_Get_Started-FF6B35?style=for-the-badge" alt="Get started"></a>
<a href="https://developers.oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&utm_campaign=banner&groupid=877"><img src="https://img.shields.io/badge/📚_Documentation-4A90E2?style=for-the-badge" alt="Documentation"></a>
<a href="https://dashboard.oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&utm_campaign=banner&groupid=877"><img src="https://img.shields.io/badge/📊_Dashboard-2EA44F?style=for-the-badge" alt="Dashboard"></a>
<a href="https://discord.gg/Pds3gBmKMH"><img src="https://img.shields.io/badge/💬_Discord-5865F2?style=for-the-badge" alt="Discord"></a>
<a href="https://www.youtube.com/@oxylabs"><img src="https://img.shields.io/badge/▶️_YouTube-FF0000?style=for-the-badge" alt="YouTube"></a>

> **Before you start:** Web Scraper API is currently available to existing customers only — the documentation now lists it as *Web Scraper API (Classic)*. This SDK wraps Web Scraper API and is kept for customers who already use it. If you are new to Oxylabs, start with [Web API](https://oxylabs.io/products/web-api?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877) and the [Web API documentation](https://developers.oxylabs.io/products/web-api?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877) instead.

This is a Python SDK for the [Oxylabs](https://oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877)
[Scraper APIs](https://developers.oxylabs.io/products/web-scraper-api?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877#getting-started).

This SDK helps integrate with Oxylabs’ all-in-one Web Scraper API. 
It can help you retrieve data from e-commerce websites, search engines (SERP), 
real estate platforms, and more.

The Python SDK provides you with several benefits over using the raw APIs
directly:

- **Simplified Interface**: abstracts away complexities, offering a
straightforward user interface for interacting with the Oxylabs API.
- **Automated Request Management**: streamlines the handling of API requests and
 responses for enhanced efficiency and reliability.
- **Error Handling**: provides meaningful error messages and handles common API
errors, simplifying troubleshooting.
- **Result Parsing**: streamlines the process of extracting relevant data from HTML results,
allowing developers to focus on application logic.

- [What is the Oxylabs Python SDK?](#what-is-the-oxylabs-python-sdk)
- [Requirements](#requirements)
- [Authentication](#authentication)
- [Installation](#installation)
- [Integration Methods](#integration-methods-2)
- [Practical use cases](#practical-use-cases)
- [Why choose Oxylabs?](#why-choose-oxylabs)
- [FAQ](#faq)
- [Additional Resources](#additional-resources)
- [Contacts](#contacts)

## What is the Oxylabs Python SDK?

A Python wrapper around [Oxylabs Web Scraper API](https://developers.oxylabs.io/products/web-scraper-api?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877). Instead of hand-building JSON payloads
and polling for results, you call typed methods: pick a source, pass a query or URL, and get the
parsed result back.

It covers all three ways of talking to the API — **Realtime** (send and wait), **Push-Pull** (submit
and collect later) and the **Proxy Endpoint** (point an existing HTTP client at Oxylabs) — plus
dedicated parsers for supported targets and custom parsing instructions for everything else.

## Requirements

- Python 3.5 or above.

You can check your Python version by running the following command in your
preferred terminal:

```sh
python --version
```

Or, for systems with multiple Python versions installed:

```sh
python3 --version
```

If you need to install or update python you can do so by following the steps
mentioned [here](https://www.python.org/downloads/).

## Authentication

You will need an Oxylabs API username and password which you can get by signing
up at [oxylabs.io](https://oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877). You can check things out at
[Web Scraper API](https://oxylabs.io/products/web-api/scrape?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877).

To evaluate our products before purchasing, you may request a free trial by submitting an inquiry. Free trials are subject to approval and involve no upfront commitment.

## Installation

```bash
pip install oxylabs
```

### Quick Start

```python
from oxylabs import RealtimeClient

# Set your Oxylabs API Credentials.
username = "username"
password = "password"

# Initialize the Realtime client with your credentials.
client = RealtimeClient(username, password)

# Use `google_search` as a source to scrape Google with nike as a query.
result = client.google.scrape_search("nike")

print(result.raw)
```

### Integration Methods

There are three integration methods for the Oxylabs Web Scraper API, each exposed via
different packages:

- Realtime (Sync) - `RealtimeClient(username, password)`
- Push-Pull (Async) - `AsyncClient(username, password)`
- Proxy Endpoint - `ProxyClient(username, password)`

Learn more about integration methods [on the official documentation](https://developers.oxylabs.io/products/web-scraper-api/integration-methods?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877)
and how this SDK uses them [here](#integration-methods-1).

### Sources

These are the targets and methods available for scraping in the Python SDK:

| Target                    | Methods
|---------------------------| --------------
| **amazon**                | `scrape_search`, `scrape_url`, `scrape_product`, `scrape_pricing`, `scrape_reviews`, `scrape_questions`, `scrape_bestsellers`, `scrape_sellers`
| **bing**                  | `scrape_search`, `scrape_url`
| **google**                | `scrape_search`, `scrape_url`, `scrape_ads`, `scrape_travel_hotels`, `scrape_images`, `scrape_trends_explore`, `scrape_lens`, `scrape_ai_mode`, `scrape_news`, `scrape_scholar`
| **google_shopping**       | `scrape_shopping_search`, `scrape_shopping_url`, `scrape_shopping_products`
| **ebay**                  | `scrape_search`, `scrape_product`, `scrape_url`
| **etsy**                  | `scrape_search`, `scrape_product`, `scrape_url`
| **youtube**               | `scrape_search`, `scrape_search_max`, `scrape_metadata`, `scrape_channel`, `scrape_subtitles`, `scrape_transcript`, `scrape_video_trainability`, `scrape_autocomplete`, `scrape_download` (async only)
| **tiktok**                | `scrape_shop_search`, `scrape_shop_product`, `scrape_shop_url`
| **chatgpt**               | `scrape`
| **kroger**                | `scrape_product`, `scrape_search`, `scrape_url`
| **walmart**               | `scrape_search`, `scrape_product`, `scrape_url`
| **bestbuy**               | `scrape_search`, `scrape_product`
| **target_store**          | `scrape_search`, `scrape_product`, `scrape_category`, `scrape_url`
| **costco**                | `scrape_search`, `scrape_product`, `scrape_url`
| **lowes**                 | `scrape_search`, `scrape_product`, `scrape_url`
| **menards**               | `scrape_search`, `scrape_product`, `scrape_url`
| **instacart**             | `scrape_search`, `scrape_product`, `scrape_url`
| **bedbathandbeyond**      | `scrape_search`, `scrape_product`, `scrape_url`
| **petco**                 | `scrape_search`, `scrape_url`
| **grainger**              | `scrape_search`, `scrape_product`, `scrape_url`
| **publix**                | `scrape_search`, `scrape_product`, `scrape_url`
| **staples**               | `scrape_search`
| **wayfair**               | `scrape_search`, `scrape_url`
| **allegro**               | `scrape_search`, `scrape_product`
| **cdiscount**             | `scrape_search`, `scrape_product`, `scrape_url`
| **idealo**                | `scrape_search`
| **mediamarkt**            | `scrape_search`, `scrape_product`, `scrape_url`
| **alibaba**               | `scrape_search`, `scrape_product`, `scrape_url`
| **aliexpress**            | `scrape_search`, `scrape_product`, `scrape_url`
| **flipkart**              | `scrape_search`, `scrape_product`, `scrape_url`
| **indiamart**             | `scrape_search`, `scrape_product`, `scrape_url`
| **lazada**                | `scrape_search`, `scrape_product`, `scrape_url`
| **rakuten**               | `scrape_search`, `scrape_url`
| **tokopedia**             | `scrape_search`, `scrape_url`
| **shein**                 | `scrape_search`
| **avnet**                 | `scrape_search`
| **dcard**                 | `scrape_search`
| **mercadolibre**          | `scrape_search`, `scrape_product`, `scrape_url`
| **mercadolivre**          | `scrape_search`, `scrape_product`
| **magazineluiza**         | `scrape_search`, `scrape_product`, `scrape_url`
| **falabella**             | `scrape_search`, `scrape_product`, `scrape_url`
| **bodegaaurrera**         | `scrape_search`, `scrape_product`, `scrape_url`
| **airbnb**                | `scrape_url`, `scrape_product`
| **zillow**                | `scrape_url`
| **universal**             | `scrape_url`

In the SDK you'll just need to call the relevant method name from the client.

For example if you wish to scrape Google search you can do it with the following code:

```python
client = RealtimeClient(username, password)
result = client.google.scrape_search("football")
```

### Query Parameters

Each source has different accepted query parameters. For a detailed list of
accepted parameters by each source you can head over to
[Web Scraper API Documentation](https://developers.oxylabs.io/scraping-solutions/web-scraper-api?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877).

By default, scrape functions will use default parameters. If you need to send
specific query parameters, here is an example of how to do it:

```python
client = RealtimeClient(username, password)
result = client.google.scrape_search(
    "football",
    start_page=1,
    pages=3,
    limit=4,
)
```

### Configurable Options

For consistency and ease of use, this SDK provides a list of pre-defined
commonly used parameter values as constants in our library. You can use them by
importing the oxylabs type module.

```python
from oxylabs.utils.types import user_agent_type, render
```

For the full list you can check the `types` directory. You can send in these
values as strings too.

These can be used as follows:

```python
from oxylabs import RealtimeClient
from oxylabs.utils.types import user_agent_type, render

client = RealtimeClient(username, password)
result = client.google.scrape_search(
    "adidas",
    user_agent_type=user_agent_type.DESKTOP,
    render=render.HTML,
)
```

### Context Options for Google sources

You can send in context options relevant to `google`, `amazon` and `universal`
sources. Here are the [supported context values for google search](https://developers.oxylabs.io/api-targets/search-engines/google/search?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877).
Similarly you can find supported context values for other sources in the
documentation.
Here's an example for Google Search scraping:

```python
client = RealtimeClient(username, password)
result = client.google.scrape_search(
    "adidas",
    parse=True,
    context=[
        {"key": "results_language", "value": "en"},
        {"key": "filter", "value": 0},
        {"key": "tbm", "value": "isch"},
        {
            "key": "limit_per_page",
            "value": [
                {"page": 1, "limit": 10},
                {"page": 2, "limit": 10},
            ],
        },
    ],
)
```

### Parse instructions

SDK supports [custom parsing](https://developers.oxylabs.io/products/web-scraper-api/features/custom-parser?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877) which lets
you define your own parsing and data processing logic that is executed on a raw scraping result.

```python
# Use `google_search` as a source to scrape Google using custom parsing
# instructions.
client = RealtimeClient(username, password)
result = client.google.scrape_url(
    "https://www.google.com/search?q=nike",
    parse=True,
    parsing_instructions={
        "number_of_results": {
            "_fns": [
                {
                    "_fn": "xpath_one",
                    "_args": [".//div[@id='result-stats']/text()"],
                }
            ]
        }
    },
)
```

### Browser instructions

SDK allows you to define your own [browser instructions](https://developers.oxylabs.io/products/web-scraper-api/features/js-rendering-and-browser-control?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877#browser-instructions)
that are executed when rendering JavaScript.

```python
client = RealtimeClient(username, password)
result = client.universal.scrape_url(
    "https://www.ebay.com/",
    render="html",
    browser_instructions=[
        {
            "type": "input",
            "value": "pizza boxes",
            "selector": {
                "type": "xpath",
                "value": "//input[@class='gh-tb ui-autocomplete-input']"
            }
        },
        {
            "type": "click",
            "selector": {
                "type": "xpath",
                "value": "//input[@type='submit']"
            }
        },
        {
            "type": "wait",
            "wait_time_s": 10
        }
])
```

### Dedicated parsers
Oxylab's Web Scraper API has dedicated parsers for some sources. You can find a list of available
dedicated parsers [here](https://developers.oxylabs.io/products/web-scraper-api/features/result-processing-and-storage/dedicated-parsers?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877). If you want to use a dedicated parser to get structured data,
then add **parse=True** parameter when calling scrape method.

Here is an example of using a dedicated parser:

```python
# Scrape Amazon search results for keyword "headset"
# Then print a list of products including their ASIN and title
client = RealtimeClient(username, password)
response = client.amazon.scrape_search("headset", parse=True)

for result in response.results:
    for item in result.content["results"]["organic"]:
        print(f'{item["asin"]}: {item["title"]}')
```

## Integration Methods

### Realtime Integration

Realtime is a synchronous integration method. This means that upon sending your
job submission request, **you will have to keep the connection open** until we
successfully finish your job or return an error.

The **TTL** of Realtime connections is **150 seconds**. There may be rare cases
where your connection times out before you receive a response from us, for
example, if our system is under heavier-than-usual load or the job you submitted
was extremely hard to complete:

### Push-Pull(Polling) Integration <a id="push-pull"></a>

Push-Pull is an asynchronous integration method. This SDK implements this
integration with a polling technique to poll the endpoint for results after a
set interval of time.

Using it is as straightforward as using the Realtime integration. The only
difference is that it will return an asyncio Task that will eventually contain
the Response. Below is an example of this integration method:

```python
import asyncio
from oxylabs import AsyncClient

async def main():
    # Set your Oxylabs API Credentials.
    username = "username"
    password = "password"

    # Initialize the async client with your credentials.
    client = AsyncClient(username, password)

    # 'job_completion_timeout' specifies the maximum time (in seconds) to wait for the scraping
    #  job to complete.
    # It is applicable for both Realtime and Push-Pull integrations.
    # 'poll_interval' is used only in Push-Pull integrations to set the delay
    # (in seconds)
    # between consecutive status checks of the job.
    tasks = [
        client.google.scrape_url(
            "https://www.google.com/search?q=adidas",
            parse=True,
            job_completion_timeout=35,
            poll_interval=3,
        ),
        client.google.scrape_url(
            "https://www.google.com/search?q=puma",
            parse=True,
            timeout=45,
            job_completion_timeout=5,
        ),
    ]

    for future in asyncio.as_completed(tasks):
        result = await future


if __name__ == "__main__":
    asyncio.run(main())
```

### Proxy Endpoint

This method is also synchronous (like Realtime), but instead of using our
service via a RESTful interface, you **can use our endpoint like a proxy**. Use
Proxy Endpoint if you've used proxies before and would just like to access
web data from us.

Since the parameters in this method are sent as headers there are only a few
parameters which this integration method accepts. You can find those parameters
at
https://developers.oxylabs.io/products/web-scraper-api/integration-methods/proxy-endpoint?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877.

The Proxy endpoint integration is very open-ended allowing many different use
cases:

```python
from oxylabs import ProxyClient

# Set your Oxylabs API Credentials.
username = "username"
password = "password"

# Initialize the ProxyClient with your credentials.
proxy = ProxyClient(username, password)

# Customize headers for specific requirements (optional).
proxy.add_user_agent_header("desktop_chrome")
proxy.add_geo_location_header("Germany")
proxy.add_render_header("html")

# Use the proxy to make a request.
result = proxy.get("https://www.example.com")

print(result.text)
```

## Practical use cases

| Use case | How the SDK fits |
| --- | --- |
| Search engine results at scale | A `google_search` source returns parsed SERP data without writing selectors |
| E-commerce product and pricing data | Dedicated parsers return structured JSON for supported targets |
| Collecting thousands of URLs | Push-Pull submits the batch and you collect results when they are ready |
| Dropping Oxylabs into existing code | The Proxy Endpoint works with any HTTP client you already use |
| Pages that need a browser | Browser instructions drive rendering, clicks and scrolls before capture |
| Fields no parser covers | Custom parsing instructions describe the fields you want in the request itself |

## Why choose Oxylabs?

- **Access handled for you:** JavaScript rendering, proxy rotation and traffic challenges are the service's problem, not your code's.
- **Less code to own:** request handling, retries and result parsing live in the SDK instead of your application.
- **Built for scale:** the same infrastructure behind millions of daily requests, with a 195+ country proxy pool underneath.
- **Open source, MIT licensed:** read it, fork it, or send a pull request.
- **Pay for results, not attempts:** you are charged for successfully delivered results — see [pricing](https://oxylabs.io/products/web-api/scrape/pricing?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877).
- **Support around the clock:** 24/7 support, trusted by 15,000+ clients globally.

## FAQ

### Which Oxylabs product does this SDK call?

[Web Scraper API](https://developers.oxylabs.io/products/web-scraper-api?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877). The SDK wraps its Realtime, Push-Pull and Proxy Endpoint integration
methods; it does not cover the Oxylabs Web API, which uses a Bearer API key and its own endpoints.

### What credentials do I need?

An Oxylabs Web Scraper API username and password, created in the
[dashboard](https://dashboard.oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877). They are the same credentials you would send with Basic authentication to the
raw API.

### When should I use Realtime instead of Push-Pull?

Realtime holds the connection open and returns the result in the same response — simplest for a
handful of URLs. Push-Pull submits the job and lets you collect it later, which is what you want for
large batches or long-running jobs. Both are covered under [Integration Methods](#integration-methods-2).

### Do I have to write my own parsers?

Not for supported targets. Dedicated parsers return structured JSON directly, and custom parsing
instructions let you describe the fields you want for anything else.

### Where do I find every parameter?

In the [Web Scraper API documentation](https://developers.oxylabs.io/products/web-scraper-api?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877). This README covers the SDK's own surface; the
documentation is the reference for what each source and parameter accepts.

## Contacts

If you have questions or need support, reach out at [support@oxylabs.io](mailto:support@oxylabs.io), through live chat on the [Oxylabs Dashboard](https://dashboard.oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877), or join our [Discord community](https://discord.gg/Pds3gBmKMH). You can also watch on [YouTube](https://www.youtube.com/@oxylabs) and follow Oxylabs on [GitHub](https://github.com/oxylabs). For enterprise inquiries, contact your dedicated account manager.

## Additional Resources

See the official [API Documentation](https://developers.oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&groupid=877) for
details on each API's actual interface, which is implemented by this SDK.

## Contributing

See [CONTRIBUTING](CONTRIBUTING.md) for more information.

## Security

See [Security Issue
Notifications](CONTRIBUTING.md#security-issue-notifications) for more
information.

## License

This project is licensed under the [MIT License](LICENSE).

## About Oxylabs

Established in 2015, Oxylabs are a market-leading web intelligence collection
platform, driven by the highest business, ethics, and compliance standards,
enabling companies worldwide to unlock data-driven insights.

[![image](https://oxylabs.io/images/og-image.png)](https://oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=oxylabs-sdk-python&utm_campaign=banner&groupid=877)
