# Importing Modules
import os
import requests
from dotenv import load_dotenv

# Importing Py Files
from text2speech import speak

load_dotenv()
newsapi = os.getenv("NEWS_API_KEY")

def getNews(topic=None, category="general"):
    if topic:
        url = f"https://newsapi.org/v2/top-headlines?q={topic}&apiKey={newsapi}"
    else:
        url = f"https://newsapi.org/v2/top-headlines?category={category}&apiKey={newsapi}"

    data = requests.get(url).json()
    articles = data["articles"]

    if not articles:
        speak("No news found.")
        return

    speak(f"Here are the top {min(5, len(articles))} headlines.")
    for i, article in enumerate(articles[:5]):
        print(f"News {i+1}. {article['title']}", flush=True)
        speak(f"News {i+1}. {article['title']}")