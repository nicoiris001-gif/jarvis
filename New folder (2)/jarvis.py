import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser
import os

# ------------------ SPEAK ENGINE ------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ------------------ LISTEN ------------------
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I did not understand")
        return ""

# ------------------ WISH ------------------
def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")

    speak("I am Jarvis. How can I help you?")

# ------------------ MAIN JARVIS ------------------
def run_jarvis():
    wish_me()

    while True:
        command = take_command()

        if "time" in command:
            time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time}")

        elif "date" in command:
            date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {date}")

        elif "who is" in command:
            person = command.replace("who is", "")
            info = wikipedia.summary(person, 2)
            speak(info)

        elif "search" in command:
            query = command.replace("search", "")
            speak("Searching on Google")
            pywhatkit.search(query)

        elif "open youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "open google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif "exit" in command or "quit" in command:
            speak("Goodbye! Have a nice day.")
            break

        elif command != "":
            speak("I am still learning. Please try another command.")

# ------------------ START ------------------
run_jarvis()
