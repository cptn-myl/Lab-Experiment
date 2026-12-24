import requests

resp = requests.get("https://lab.example.com", timeout=10)
resp.raise_for_status()          # raises on 4xx/5xx
print(resp.status_code, len(resp.content))
