import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SCRAPE_CREATORS_API_KEY")
BASE_URL = "https://api.scrapecreators.com/v1/reddit/subreddit"

def scrape_subreddit(subreddit, sort=None, timeframe=None, after=None, trim=True):
    headers = {
        "x-api-key": API_KEY
    }

    params = {
        "subreddit": subreddit,
        "sort": sort,
        "timeframe": timeframe,
        "after": after,
        "trim": str(trim).lower()
    }

    try:
        response = requests.get(BASE_URL, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"❌ Request failed: {e}")
        return None
