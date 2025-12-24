import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser
import os
import random

# ------------------ SPEAK ENGINE ------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# ------------------ LISTEN ------------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        return ""

# ------------------ WISH ------------------
def wish():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

# ------------------ SMART REPLIES ------------------
def smart_reply(command):
    command = listen()

# 1️⃣ TIME
if "time" in command:
    speak(datetime.datetime.now().strftime("%H:%M:%S"))

# 2️⃣ DATE
elif "date" in command:
    speak(datetime.datetime.now().strftime("%d %B %Y"))

# 3️⃣ WIKIPEDIA
elif "who is" in command:
    person = command.replace("who is", "")
    speak(wikipedia.summary(person, 2))

# 4️⃣ SMART TALK (THIS WAS MISSING)
else:
    reply = smart_reply(command)
    if reply:
        speak(reply)
    else:
        speak("I am still learning")


# ------------------ MAIN ------------------
def jarvis():
    wish()
    speak("Say hey Jarvis to wake me up")

    while True:
        wake = listen()

        if "hey jarvis" in wake:
            speak("yes boss, i am listening")
            command = listen()

            if "time" in command:
                speak(datetime.datetime.now().strftime("%H:%M:%S"))

            elif "date" in command:
                speak(datetime.datetime.now().strftime("%d %B %Y"))

            elif "who is" in command:
                person = command.replace("who is", "")
                speak(wikipedia.summary(person, 2))

            elif "play" in command:
                song = command.replace("play", "")
                speak(f"Playing {song}")
                pywhatkit.playonyt(song)

            elif "open google" in command:
                webbrowser.open("https://google.com")
                speak("Opening Google")

            elif "open youtube" in command:
                webbrowser.open("https://www.youtube.com/")
                speak("Opening YouTube")

            elif "joke" in command:
                speak(random.choice([
                    "Why do programmers hate nature? Too many bugs.",
                    "Why did the computer get cold? It forgot to close windows."
                ]))

            elif "exit" in command or "quit" in command:
                speak("Goodbye")
                break

            else:
                reply = smart_reply(command)
                if reply:
                    speak(reply)
                else:
                    speak("I am still learning")

# ------------------ START ------------------
jarvis()
