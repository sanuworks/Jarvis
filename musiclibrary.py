# Importing Modules
import pywhatkit

# Importing Py Files
from text2speech import speak

def playSong(song_name):
    pywhatkit.playonyt(song_name)
    speak(f"Playing {song_name}")