
import requests
import time

from requests.exceptions import Timeout, ConnectionError, HTTPError, JSONDecodeError


def safe_fetch(url):

    for attempt in range(3):

        try:
            response = requests.get(url, timeout=2)

            response.raise_for_status()

            data = response.json()

            return {
                "status": "success",
                "data": data
            }

        except Timeout:
            print("Error: Request timed out")

        except ConnectionError:
            print("Error: Connection failed")

        except HTTPError:
            print("Error: HTTP status error")

        except JSONDecodeError:
            print("Error: Invalid JSON format")

        except Exception as e:
            print("Unexpected error:", e)

        if attempt < 2:
            print("Retrying...", attempt + 1)
            time.sleep(1)

    return {
        "status": "fallback",
        "data": None
    }


url = "https://official-joke-api.appspot.com/jokes/random"

result = safe_fetch(url)

print("\nFinal Result:")
print(result)
