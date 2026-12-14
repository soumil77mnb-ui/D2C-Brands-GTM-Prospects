import csv
import requests

# Some websites block requests that don't look like a real browser,
# so we send a browser-like "User-Agent" header.
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}

# Text patterns that reveal which ecommerce platform a site uses
PLATFORM_SIGNATURES = {
    "Shopify": ["cdn.shopify.com", "shopify.theme"],
    "WooCommerce": ["woocommerce", "wp-content"],
    "Magento": ["mage/", "magento"],
}

# Text patterns that reveal a chat or support widget on the site
CHAT_SIGNATURES = [
    "tawk.to", "intercom", "freshchat", "zendesk", "crisp.chat",
    "gorgias", "tidio", "haptik", "yellow.ai", "verloop",
    "limechat", "interakt", "wati.io",
]


def read_brands(file_name):
    """Read the brands CSV and return a list of rows (dictionaries)."""
    brands = []
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            brands.append(row)
    return brands


def fetch_homepage(website):
    """Download the homepage HTML. Returns None if the site can't be reached."""
    url = "https://" + website
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        return response.text.lower()
    except requests.RequestException:
        return None


def detect_platform(html):
    """Check the HTML for known platform patterns."""
    for platform, patterns in PLATFORM_SIGNATURES.items():
        for pattern in patterns:
            if pattern in html:
                return platform
    return "Custom/Unknown"


def detect_chat_widget(html):
    """Return True if any known chat widget pattern is found in the HTML."""
    for pattern in CHAT_SIGNATURES:
        if pattern in html:
            return True
    return False


brands = read_brands("brands.csv")
print("Checking", len(brands), "brands...\n")

for brand in brands:
    html = fetch_homepage(brand["website"])

    if html is None:
        print(brand["brand"], "| site not reachable")
        continue

    platform = detect_platform(html)
    has_chat = detect_chat_widget(html)

    print(brand["brand"], "|", platform, "| chat widget:", has_chat)