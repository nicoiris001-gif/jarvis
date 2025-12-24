import tkinter as tk
from tkinter import scrolledtext
import google as sr
import pyttsx3
import datetime
import pytz
import wikipedia
import pywhatkit
import webbrowser
import threading

# -------------------- SPEAK ENGINE --------------------
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()
    chat_log.config(state='normal')
    chat_log.insert(tk.END, f"Jarvis: {text}\n")
    chat_log.config(state='disabled')
    chat_log.see(tk.END)

# -------------------- LISTEN --------------------
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language="en-in")
        chat_log.config(state='normal')
        chat_log.insert(tk.END, f"You: {command}\n")
        chat_log.config(state='disabled')
        chat_log.see(tk.END)
        return command.lower()
    except:
        return ""

# -------------------- TIME & DATE --------------------
def tell_time_date(location=None):
    if location:
        try:
            tz = pytz.timezone(location)
            now = datetime.datetime.now(tz)
        except:
            speak("Sorry, location not found. Showing local time.")
            now = datetime.datetime.now()
    else:
        now = datetime.datetime.now()

    hour = now.hour
    minute = now.minute
    day = now.day
    month = now.strftime("%B")  # Full month name
    year = now.year

    # Convert 24-hour to 12-hour format
    am_pm = "in the morning" if hour < 12 else "in the afternoon" if hour < 18 else "in the evening"
    hour_12 = hour % 12
    hour_12 = 12 if hour_12 == 0 else hour_12

    # Convert minute to human-friendly
    if minute == 0:
        minute_text = "o'clock"
    else:
        minute_text = f"{minute}"

    speak(f"It is {hour_12} {minute_text} {am_pm} on {month} {day}, {year}")

# -------------------- COMMAND HANDLER --------------------
def handle_command(command):
    if "time" in command or "date" in command:
        if "in" in command:
            loc = command.split("in")[-1].strip().replace(" ", "_")
            tell_time_date(loc)
        else:
            tell_time_date()

    elif "wikipedia" in command:
        speak("Searching Wikipedia")
        command = command.replace("wikipedia", "")
        try:
            result = wikipedia.summary(command, sentences=2)
            speak(result)
        except:
            speak("Sorry, no results found.")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)

    elif "who are you" in command:
        speak("I am Jarvis, your personal AI assistant")

    elif "exit" in command or "quit" in command:
        speak("Goodbye Irish")
        root.destroy()

# -------------------- WAKE WORD LISTENER --------------------
def wake_word_listener():
    while True:
        command = take_command()
        if "hey jarvis" in command:
            speak("Yes boss, I am listening")
            command2 = take_command()
            handle_command(command2)

# -------------------- GUI --------------------
root = tk.Tk()
root.title("Jarvis AI")
root.geometry("500x500")

chat_log = scrolledtext.ScrolledText(root, state='disabled', wrap='word')
chat_log.pack(pady=10, padx=10, fill='both', expand=True)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

exit_btn = tk.Button(btn_frame, text="Exit", command=root.destroy, width=15, bg="red", fg="white")
exit_btn.pack(side='left', padx=10)

speak("Hello Irish, I am Jarvis. Say 'Hey Jarvis' to give me a command!")

# -------------------- START WAKE WORD THREAD --------------------
listener_thread = threading.Thread(target=wake_word_listener)
listener_thread.daemon = True
listener_thread.start()

root.mainloop()
