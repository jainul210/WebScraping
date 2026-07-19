import requests
a = requests.get("https://books.toscrape.com/")
# print(a.text)
with open(f"htmls/page1.html", "w") as f:
    f.write(a.text)