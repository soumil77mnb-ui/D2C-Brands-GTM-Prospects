import os
import requests
from dotenv import load_dotenv

load_dotenv()
HUBSPOT_TOKEN = os.getenv("HUBSPOT_TOKEN")
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")


def send_to_hubspot(brand, website, platform, chat, score, label):
    # Create a new company record in HubSpot CRM
    url = "https://api.hubapi.com/crm/v3/objects/companies"

    headers = {
        "Authorization": "Bearer " + HUBSPOT_TOKEN,
        "Content-Type": "application/json",
    }

    summary = "Lead score: " + str(score) + " (" + label + "). Platform: " + platform + ". Chat widget: " + chat

    data = {
        "properties": {
            "name": brand,
            "domain": website,
            "description": summary,
        }
    }

    response = requests.post(url, headers=headers, json=data, timeout=15)

    if response.ok:
        return True
    else:
        print("HubSpot error:", response.status_code, response.text)
        return False


def send_slack_alert(brand, website, score, label, decision_maker, title):
    # Post a short message into the Slack channel
    message = "New " + label + " lead: *" + brand + "* (" + website + ")\n"
    message = message + "Score: " + str(score) + "\n"

    if decision_maker != "":
        message = message + "Contact: " + decision_maker + ", " + title

    response = requests.post(SLACK_WEBHOOK_URL, json={"text": message}, timeout=15)

    if response.ok:
        return True
    else:
        print("Slack error:", response.status_code, response.text)
        return False