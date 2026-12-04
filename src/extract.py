import csv

def extract_battery_data(file_path):

    records = []

    try:
        with open(file_path, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:
                records.append(row)

        print(f"Successfully extracted {len(records)} records")

        return records

    except FileNotFoundError:
        print("Error: CSV file not found")

        return []

    except Exception as error:
        print(f"Unexpected error: {error}")

        return []


data = extract_battery_data("data/raw/battery_data.csv")

print(data)