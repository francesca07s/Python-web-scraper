# Hacker News headline scraper
# Created by Francesca

import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com"

response = requests.get (url)

page_parser = BeautifulSoup(response.text, "html.parser")

titles = page_parser. find_all("span", class_="titleline")

print ("Today's Hacker News headlines: \n" )

print( "Total headlines found:", len(titles))
print)

for i,
title in enumerate (titlesi:5], start=1):
print(f"{i}. (title.text}")
