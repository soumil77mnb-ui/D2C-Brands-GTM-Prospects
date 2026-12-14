import csv


def read_brands(file_name):
    # Open the CSV and turn every row into a dictionary
    file = open(file_name, "r", encoding="utf-8")
    brands = list(csv.DictReader(file))
    file.close()
    return brands


def save_results(file_name, results):
    # Write all results into a new CSV file
    file = open(file_name, "w", newline="", encoding="utf-8")
    writer = csv.writer(file)

    # First row = column names
    writer.writerow(["brand", "website", "category", "platform", "chat_widget",
                     "contacts_found", "decision_maker", "title", "email", "score", "label"])
    # One row per brand
    for row in results:
        writer.writerow(row)

    file.close()