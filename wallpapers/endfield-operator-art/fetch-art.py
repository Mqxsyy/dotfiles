import os

import requests
from bs4 import BeautifulSoup

OPERATOR_BASE_URL = "https://warfarin.wiki/en/operators/"
SELECTOR = 'a[href*="/imageposter/"][href$=".png"]'
OUT = "out"

os.makedirs(OUT, exist_ok=True)

s = requests.Session()
s.headers["User-Agent"] = "Mozilla/5.0"

with open("downloading-names.txt") as names:
    for name in names:
        name = name.strip()
        operator_page_url = OPERATOR_BASE_URL + name

        try:
            html = s.get(operator_page_url, timeout=5).text
        except Exception as e:
            print("fail:", name, e)
            continue

        el = BeautifulSoup(html, "html.parser").select_one(SELECTOR)
        if not el or not el.get("href"):
            print("no element", operator_page_url)
            continue
        base_img_url = str(el["href"])

        for i in range(1, 6, 2):
            img_url = base_img_url.replace("pic_1", "pic_" + str(i))
            try:
                res = s.get(img_url, timeout=10)
                res.raise_for_status()
            except Exception as e:
                print("fail:", img_url, e)
                continue

            path = os.path.join(OUT, os.path.basename(img_url))
            with open(path, "wb") as f:
                _ = f.write(res.content)

            print("ok:", path)
