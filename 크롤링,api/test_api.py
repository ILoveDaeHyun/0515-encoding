import urllib.request
import json

url = 'https://koreagoldx.co.kr/api/price/chart/list'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
try:
    with urllib.request.urlopen(req) as response:
        data = response.read().decode('utf-8')
        print(data[:500])
except Exception as e:
    print("GET error:", e)

# Try with some default GET params if needed, or POST
