import feedparser
import pandas as pd
from tabulate import tabulate


rss_url = "https://finance.yahoo.com/news/rssindex"


feed = feedparser.parse(rss_url)


news_data = []
for entry in feed.entries[:20]:  
    title = entry.title
    link = entry.link
    date = entry.published
    news_data.append([title, link, date])


df = pd.DataFrame(news_data, columns=["Title", "Link", "Date"])


print(tabulate(df, headers='keys', tablefmt='grid', showindex=True))


df.to_csv("stock_news.csv", index=False)
print("\nNews saved to 'stock_news.csv'.")