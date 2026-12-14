import requests

# Pretend to be a normal browser so websites don't block us
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0"}

# Names of common chat widgets to look for on a website
CHAT_TOOLS = ["tawk.to", "intercom", "freshchat", "zendesk", "gorgias",
              "tidio", "haptik", "yellow.ai", "limechat", "interakt"]


def get_website_html(website):
    # Download the homepage. If it fails, return an empty string.
    try:
        response = requests.get("https://" + website, headers=HEADERS, timeout=15)
        return response.text.lower()
    except:
        return ""


def find_platform(html):
    # Each platform leaves a clue in the website's code
    if "cdn.shopify.com" in html:
        return "Shopify"
    elif "woocommerce" in html:
        return "WooCommerce"
    elif "magento" in html:
        return "Magento"
    else:
        return "Custom"


def has_chat_widget(html):
    # Check the website code for each chat tool name, one by one
    for tool in CHAT_TOOLS:
        if tool in html:
            return "Yes"
    return "No"