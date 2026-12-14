import csv
import requests

# Pretend to be a normal browser so websites don't block us
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0"}

# Names of common chat widgets to look for on a website
CHAT_TOOLS = ["tawk.to", "intercom", "freshchat", "zendesk", "gorgias",
              "tidio", "haptik", "yellow.ai", "limechat", "interakt"]


def read_brands(file_name):
    # Open the CSV and turn every row into a dictionary
    file = open(file_name, "r", encoding="utf-8")
    brands = list(csv.DictReader(file))
    file.close()
    return brands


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


def save_results(file_name, results):
    # Write all results into a new CSV file
    file = open(file_name, "w", newline="", encoding="utf-8")
    writer = csv.writer(file)

    # First row = column names
    writer.writerow(["brand", "website", "category", "platform", "chat_widget"])

    # One row per brand
    for row in results:
        writer.writerow(row)

    file.close()


# ---- Program starts here ----

brands = read_brands("brands.csv")
results = []

for brand in brands:
    html = get_website_html(brand["website"])

    if html == "":
        platform = "Not reachable"
        chat = "Unknown"
    else:
        platform = find_platform(html)
        chat = has_chat_widget(html)

    print(brand["brand"], "- Platform:", platform, "- Chat widget:", chat)

    # Store this brand's result as one row
    results.append([brand["brand"], brand["website"], brand["category"], platform, chat])

save_results("results.csv", results)
print("\nSaved", len(results), "brands to results.csv")