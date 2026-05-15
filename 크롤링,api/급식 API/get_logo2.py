import urllib.request
import re

html = urllib.request.urlopen("http://jawoon.sen.hs.kr/").read().decode('utf-8', errors='ignore')
for img in re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', html):
    if 'logo' in img.lower() or 'mark' in img.lower():
        print(img)
