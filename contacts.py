import os
import requests
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()
HUNTER_API_KEY = os.getenv("HUNTER_API_KEY")

# Job titles that usually decide on buying new tools
DECISION_MAKER_WORDS = ["founder", "ceo", "head", "director", "vp", "chief", "marketing", "growth", "ecommerce"]


def get_contacts(website):
    # Ask Hunter for people and emails working at this domain
    url = "https://api.hunter.io/v2/domain-search"
    params = {"domain": website, "api_key": HUNTER_API_KEY}

    try:
        response = requests.get(url, params=params, timeout=15)
        data = response.json()
        return data["data"]["emails"]
    except:
        return []


def find_decision_maker(contacts):
    # Go through each contact and return the first one with a decision-maker title
    for person in contacts:
        title = person["position"]

        if title is None:
            continue

        title = title.lower()

        for word in DECISION_MAKER_WORDS:
            if word in title:
                name = str(person["first_name"]) + " " + str(person["last_name"])
                return name, person["position"], person["value"]

    return "", "", ""