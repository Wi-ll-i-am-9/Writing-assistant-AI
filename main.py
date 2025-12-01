import speech_recognition as sr
import pyttsx3
import config
from google import genai
from google.genai import types
def speak(text):
    engine=pyttsx3.init()
    engine.setProperty("rate",150)
    engine.say(text)
    engine.runAndWait()
client=genai.Client(api_key=config.APIKEY)
def generate_response(prompt,temperature=0.7):
    try:
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=config_params,
        )
        return response.text
    except Exception as e:
        return f"Sorry, the program had an error {str(e)}"
def generate_essay():
    print("************Welcome to the Essay Generator!************")
    topic=input("Enter the topic of your essay: ")
    essay_type=input("Enter the type of essay (e.g., argumentative, descriptive, narrative): ")
    lenght=int(input("Enter  the number of words: "))
    prompt=f"Write a {lenght}-word {essay_type} essay on {topic}."
    speak("Generating essay...")
    essay=generate_response(prompt)
    speak("Here is your essay:")
    print("="*50)
    print(essay)
    speak(essay)
    print("="*50)

if __name__=="__main__":
    generate_essay()  