import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://dummyjson.com"
USERNAME = os.getenv("API_USERNAME")
PASSWORD = os.getenv("API_PASSWORD")