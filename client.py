# Importing Modules
import os
from groq import Groq
from dotenv import load_dotenv

# Importing Py Files
from text2speech import speak

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def aiResponse(text):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": text}
        ]
    )

    reply = response.choices[0].message.content
    print(reply, flush=True)
    speak(reply)