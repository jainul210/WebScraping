from bs4 import BeautifulSoup
import pandas as pd
items = []
for i in range (1,51):
    with open (f"htmls/page{i}.html", "r") as f:
        content = f.read()
    soup = BeautifulSoup(content, "html.parser")

    articles = soup.select("article.product_pod")
    for article in articles :
        title = article.find("h3").find("a")['title']
        price = article.select_one("p.price_color").text.split("£")[1]
        rating_element = article.select_one("p.star-rating")
        rating = rating_element['class'][1]
        items.append([title, price, rating])
df = pd.DataFrame(items, columns=["Book Title", "Price", "Rating"])
print(df)
df.to_csv("data.csv", index=False)