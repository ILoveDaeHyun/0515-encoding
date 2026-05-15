import urllib.request
import re

url = "https://namu.wiki/w/%EC%9E%90%EC%9A%B4%EA%B3%A0%EB%93%B1%ED%95%99%EA%B5%90"
try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req).read().decode('utf-8')
    images = re.findall(r'<img[^>]+src="([^"]+)"[^>]*>', html)
    print("Images found:")
    for img in images:
        if 'logo' in img.lower() or 'mark' in img.lower() or 'wiki' not in img.lower():
            print(img)
except Exception as e:
    print(e)
