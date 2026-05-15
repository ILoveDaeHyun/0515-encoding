import urllib.request
import re

req = urllib.request.Request('https://koreagoldx.co.kr/price/gold', headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')
        print("Fetched HTML length:", len(html))
        
        # Find potential API endpoints
        endpoints = set(re.findall(r'[\'"](/api/[^\'"]+|https?://api\.[^\'"]+|/ajax/[^\'"]+)[\'"]', html))
        print("API Endpoints:", endpoints)
        
        # Find other interesting urls
        urls = set(re.findall(r'[\'"](/price/[^\'"]+)[\'"]', html))
        print("Price URLs:", urls)
except Exception as e:
    print(e)
