from csv_files import read_brands, save_results
from website_check import get_website_html, find_platform, has_chat_widget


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