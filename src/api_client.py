import requests
from src.logger import logger


def fetch_data(url):

    try:
        response = requests.get(url, timeout=10)

        response.raise_for_status()

        data = response.json()

        logger.info("API request successful")

        return data

    except requests.exceptions.Timeout:
        logger.error("API request timed out")
        raise

    except requests.exceptions.HTTPError:
        logger.exception("HTTP error occurred")
        raise

    except requests.exceptions.RequestException:
        logger.exception("API request failed")
        raise


if __name__ == "__main__":

    url = "https://jsonplaceholder.typicode.com/posts/1"

    data = fetch_data(url)

    print(data)