# from src.transform import transform_record


# def test_transform_records():

#     records = [
#         {
#             "battery_id": "B0005",
#             "voltage": "4.1",
#             "temperature": "25",
#             "capacity": "1.95"
#         },
#         {
#             "battery_id": "B0006",
#             "voltage": "4.2",
#             "temperature": "30",
#             "capacity": "1.80"
#         },
#         {
#             "battery_id": "B0007",
#             "voltage": "",
#             "temperature": "28",
#             "capacity": "1.75"
#         }
#     ]

#     clean, rejected = transform_record(records)

#     assert len(clean) == 2
#     assert len(rejected) == 1