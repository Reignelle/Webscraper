from bs4 import BeautifulSoup
import requests

response = requests.get("https://appbrewery.github.io/news.ycombinator.com/")
yc_web_page = response.text

soup = BeautifulSoup(yc_web_page, "html.parser")
articles= soup.find_all(name='a', class_="storylink")
article_texts = []
article_lists = []
for article in articles:
    text = article.getText()
    article_texts.append(text)
    list = article.get("href")
    article_lists.append(list)

article_upvotes = [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_="score")]

#print(article_texts)
#print(article_lists)
#print(article_upvotes)

max_value_index = article_upvotes.index(max(article_upvotes))
print(max_value_index)
print(article_texts[max_value_index])
print(article_lists[max_value_index])


