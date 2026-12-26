
import os
import requests

URL = (
    "https://dw.uptodown.net/dwn/"
    "3LHzay5uAN-GqdOJyWc_saQ7YHFKLM9SDBxqFWnBxcr24ODhMCujMKLISowA6jbCEqVHu-5y_llDjy0q283q4YZ6cz7eK7Elal3jj-fRcLDb4CHaAr-z5S6630mSU3o8/"
    "-INHCkXgqFhH2ysP4PVLyrQIU87xXqLO6laDmpOdmI964Q3jDd_lWqhCTnvsQBziaNFgCKsmU5S8DKDNxsmnWaWBwE7HMhy16dDuTCxozp1jgV8swb5WNtkCRQ3W40dT/"
    "fekbC0SFBmGEv3NzyBzsz1GyGJBYIrlfNO_e4xozAZ7Gohs_Su67d6lEO9aEkvuKeGIjzGDUGay7Fz7TjwN4J2F3zAgm8HLa-Wef5te_8V9-K0qXKbYehj_sl36QHQR4/"
    "-wntDT9YBLCrXnU7b4wGkQVSKh7myRL_XD1flfGqhIQ=/free-fire-1-135-1.apk"
)

OUTPUT_DIR = "downloads"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "free-fire-1-135-1.apk"
)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/159.0.0.0 Safari/537.36"
    ),
    "Referer": "https://free-fire-battlegrounds.id.uptodown.com/",
    "Accept": "*/*",
}

def download_file():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Starting download...")

    try:
        with requests.get(
            URL,
            headers=HEADERS,
            stream=True,
            timeout=(30, 300)
        ) as response:

            response.raise_for_status()

            with open(OUTPUT_FILE, "wb") as file:
                for chunk in response.iter_content(
                    chunk_size=1024 * 1024
                ):
                    if chunk:
                        file.write(chunk)

        print(f"Download completed: {OUTPUT_FILE}")
        print(f"File size: {os.path.getsize(OUTPUT_FILE)} bytes")

    except requests.RequestException as error:
        print(f"Download failed: {error}")
        raise

if __name__ == "__main__":
    download_file()
