import urllib.request
req = urllib.request.Request('https://koreagoldx.co.kr/price/gold', headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')
        with open('koreagoldx_raw.html', 'w', encoding='utf-8') as f:
            f.write(html)
except Exception as e:
    print(e)
