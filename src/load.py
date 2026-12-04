
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()


def load_battery_data(records):

    if not records:
        print("No valid records to load.")
        return

    try:
        with psycopg.connect(
            host=os.getenv("DB_HOST"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT", "5432")
        ) as conn:

            with conn.cursor() as cur:

                for record in records:

                    cur.execute(
                        """
                        INSERT INTO battery_measurements
                        (battery_id, voltage, temperature, capacity)
                        VALUES (%s, %s, %s, %s)
                        """,
                        (
                            record["battery_id"],
                            record["voltage"],
                            record["temperature"],
                            record["capacity"]
                        )
                    )

        print(f"Successfully loaded {len(records)} records.")

    except psycopg.Error as error:
        print(f"Database error: {error}")
        raise
