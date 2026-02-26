import requests 
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"

reaction = requests.get(url)
content = reaction.text

soup = BeautifulSoup(content, 'html.parser')
titles = soup.find_all("span", class_="titleline")
print("Top 10 article Titles: \n")

for i, title in enumerate(titles[:10], start=1):
    print(i, "-", title.text)

