import requests
import json
import pyttsx3

def speak(say):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(say)
    engine.runAndWait()
    engine.stop()

speak("Hello, this is voice operated weather app. Please enter you city name below to get started.")
while True:
    try:
        city = input("Enter City or (exit) to quit: ")
        if not city:
            continue
        if city.lower() =="exit":
            speak("Exiting...")
            break
        url = f'https://api.weatherapi.com/v1/current.json?key=5b6df5c6c2a64af29c992630233005&q={city}'

        r = requests.get(url)
        weatherdic =json.loads(r.text)
        say = weatherdic["current"]["temp_c"]
        # print(f'Current Temperature of {city} in Celsius is: ', say)
        speak(f"Current temperature of {city} is {say} degree celsius")
    except Exception as ex:
        print("Invalid city name")
        pass