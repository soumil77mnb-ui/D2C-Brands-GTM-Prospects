def calculate_score(platform, chat, contacts_found, decision_maker):
    # Start at zero and add points for each good signal
    score = 0

    if decision_maker != "":
        score = score + 2

    if contacts_found >= 5:
        score = score + 1

    if chat == "No":
        score = score + 1

    if platform == "Shopify" or platform == "WooCommerce":
        score = score + 1

    return score


def get_label(score):
    # Turn the number into a simple label
    if score >= 4:
        return "Hot"
    elif score >= 2:
        return "Warm"
    else:
        return "Cold"