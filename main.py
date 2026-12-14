from csv_files import read_brands, save_results
from website_check import get_website_html, find_platform, has_chat_widget
from contacts import get_contacts, find_decision_maker


brands = read_brands("brands.csv")

# Test on the first 3 brands only, to save free Hunter credits
brands = brands[:3]

results = []

for brand in brands:
    # Step 1: check the website
    html = get_website_html(brand["website"])

    if html == "":
        platform = "Not reachable"
        chat = "Unknown"
    else:
        platform = find_platform(html)
        chat = has_chat_widget(html)

    # Step 2: find contacts at the company
    contacts = get_contacts(brand["website"])
    name, title, email = find_decision_maker(contacts)

    print(brand["brand"], "-", platform, "- Chat:", chat, "- Contacts:", len(contacts), "-", name, title)

    results.append([brand["brand"], brand["website"], brand["category"], platform, chat,
                    len(contacts), name, title, email])

save_results("results.csv", results)
print("\nSaved", len(results), "brands to results.csv")