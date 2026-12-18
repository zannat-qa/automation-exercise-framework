"""One place for URLs and test data.
Credentials are read from environment variables:
- on your computer: from the .env file
- on GitHub Actions: from repository Secrets
"""
import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://automationexercise.com"
API_URL = f"{BASE_URL}/api"

TEST_EMAIL = os.getenv("TEST_EMAIL", "")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "")
TEST_NAME = os.getenv("TEST_NAME", "QA Tester")
