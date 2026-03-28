# Importing Modules
import webbrowser

# Importing Py Files
import getnews
import musiclibrary
import client

def processCommand(text):
    if (text.lower() == "open google"):
        webbrowser.open("https://google.com/")

    elif (text.lower() == "open facebook"):
        webbrowser.open("https://facebook.com/")

    elif (text.lower() == "open instagram"):
        webbrowser.open("https://instagram.com/")

    elif (text.lower() == "open linkedin"):
        webbrowser.open("https://linkedin.com/")

    elif (text.lower() == "open discord"):
        webbrowser.open("https://discord.com/app")

    elif (text.lower() == "open snapchat"):
        webbrowser.open("https://snapchat.com/")

    elif text.lower().startswith("play"):
        song = text.lower().replace("play", "").strip()
        musiclibrary.playSong(song)

    elif "news" in text.lower():
        if text.lower() == "read news":
            getnews.getNews()
        elif "sports" in text.lower():
            getnews.getNews(category="sports")
        elif "tech" in text.lower():
            getnews.getNews(category="technology")
        elif "business" in text.lower():
            getnews.getNews(category="business")
        elif "health" in text.lower():
            getnews.getNews(category="health")
        elif "entertainment" in text.lower():
            getnews.getNews(category="entertainment")
        elif "about" in text.lower():
            topic = text.lower().replace("news about", "").strip()
            getnews.getNews(topic=topic)

    else:
        client.aiResponse(text) 