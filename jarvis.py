# Importing Modules
import speech_recognition as sr

# Importing Py Files
import functioning
from text2speech import speak

recognizer = sr.Recognizer()

if __name__ == "__main__":
    speak("Initializing Jarvis") 
    
    while True:
        with sr.Microphone() as source:
            print("Speak Something...")

            try:
                audio = recognizer.listen(source, phrase_time_limit=3)
                print("Recognizing...") 
                word = recognizer.recognize_google(audio)

                if (word.lower() == "jarvis"):
                    speak("Ya")
                    with sr.Microphone() as source:
                        print("Jarvis Active...")
                        audio = recognizer.listen(source)
                        text = recognizer.recognize_google(audio) 
                        functioning.processCommand(text)

            except sr.UnknownValueError:
                print("Couldn't Recognize Your Voice.")
                
            except Exception as e:
                print(f"Error: {type(e).__name__}: {e}") 