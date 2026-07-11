import requests
from dotenv import load_dotenv
import os
from mbta.client import MBTAClient

load_dotenv()

api_key = os.getenv("MBTA_API_KEY")

client = MBTAClient(api_key)
alerts = client.alert.get()
print(alerts.json())
