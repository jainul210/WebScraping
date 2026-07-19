import requests
# print(a.text)
for i in range(1,51):
    a = requests.get(f"https://books.toscrape.com/catalogue/page-{i}.html")
    with open(f"htmls/page{i}.html", "w") as f:
        f.write(a.text)
    print(f"Downloaded page {i} Successfully")
