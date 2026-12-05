from src.logger import logger

def read_battery_file(file_path):

    try:
        with open(file_path, "r") as file:
            records = file.readlines()

        logger.info("File loaded successfully")

        return records

    except FileNotFoundError:
        logger.exception("Battery file not found")
        raise