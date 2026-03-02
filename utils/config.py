import os

from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("AMAZON_EMAIL")
PASSWORD = os.getenv("AMAZON_PASSWORD")
HEADLESS = os.getenv("HEADLESS" "True") =="True"