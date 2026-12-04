# import csv
# from extract import extract_battery_data
# from transform import transform_record

# raw_data = extract_battery_data("data/raw/battery_data.csv")

# clean_records = []
# rejected_records = []

# for row in raw_data:

#     clean_record, error = transform_record(row)

#     if error is None:
#         clean_records.append(clean_record)

#     else:
#         rejected_records.append({
#             "record": row,
#             "reason": error
#         })

# print("Total records:", len(raw_data))
# print("Clean records:", len(clean_records))
# print("Rejected records:", len(rejected_records))

# print("\nClean data:")
# print(clean_records)

# print("\nRejected data:")
# print(rejected_records)
import csv

from extract import extract_battery_data
from transform import transform_record
from load import load_battery_data


def run_pipeline():

    # EXTRACT
    raw_data = extract_battery_data(
        "data/raw/battery_data.csv"
    )

    clean_records = []
    rejected_records = []

    # TRANSFORM
    for row in raw_data:

        clean_record, error = transform_record(row)

        if error is None:
            clean_records.append(clean_record)

        else:
            rejected_records.append({
                "record": row,
                "reason": error
            })

    # SAVE REJECTED RECORDS
    with open(
        "data/processed/rejected_records.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["record", "reason"]
        )

        writer.writeheader()
        writer.writerows(rejected_records)

    # LOAD
    load_battery_data(clean_records)

    # REPORT
    print("\nPIPELINE SUMMARY")
    print("----------------")
    print("Extracted:", len(raw_data))
    print("Clean:", len(clean_records))
    print("Rejected:", len(rejected_records))


if __name__ == "__main__":
    run_pipeline()