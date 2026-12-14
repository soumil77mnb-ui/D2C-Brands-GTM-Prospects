from csv_files import read_brands, save_results
from website_check import get_website_html, find_platform, has_chat_widget
from contacts import get_contacts, find_decision_maker
from scoring import calculate_score, get_label
from integrations import send_to_hubspot, send_slack_alert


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
    contacts_found = len(contacts)
    name, title, email = find_decision_maker(contacts)

    # Step 3: score the lead
    score = calculate_score(platform, chat, contacts_found, name)
    label = get_label(score)

    print(brand["brand"], "-", platform, "- Chat:", chat, "- Contacts:", contacts_found, "- Score:", score, label)

    # Step 4: send good leads to the CRM and alert the team
    if label == "Hot" or label == "Warm":
        send_to_hubspot(brand["brand"], brand["website"], platform, chat, score, label)
        send_slack_alert(brand["brand"], brand["website"], score, label, name, title)

    results.append([brand["brand"], brand["website"], brand["category"], platform, chat,
                    contacts_found, name, title, email, score, label])

save_results("results.csv", results)
print("\nSaved", len(results), "brands to results.csv")