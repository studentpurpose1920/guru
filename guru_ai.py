import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import datetime
import wikipedia
import pywhatkit
import ollama

# ==============================
# SETTINGS
# ==============================

WAKE_WORDS = ["guru", "hey guru"]

# ==============================
# VOICE ENGINE
# ==============================

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ==============================
# LISTEN FUNCTION (STABLE)
# ==============================

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language="en-in")
        print("You:", command)
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Internet error.")
        return ""

# ==============================
# OFFLINE AI (OLLAMA)
# ==============================

def ask_ai(prompt):
    try:
        response = ollama.chat(
            model="llama3:latest",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['message']['content']
    except Exception as e:
        print("AI ERROR:", e)
        return "Ollama is not running properly."
# ==============================
# OPEN CHROME FIXED
# ==============================

def open_chrome():
    try:
        chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        os.startfile(chrome_path)
    except:
        try:
            chrome_path = "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(chrome_path)
        except:
            speak("Chrome not found.")

# ==============================
# START ASSISTANT
# ==============================

speak("System ready. Say Guru to activate me Shiva.")

while True:
    command = listen()
    print("DEBUG:", command)

    if command and any(wake in command for wake in WAKE_WORDS):
        speak("Activated. How can I help you Shiva?")
    else:
        speak("NOT ACTIVATED. tO CORRECT CODE ")

        while True:
            command = listen()
            print("DEBUG:", command)

            if not command:
                continue

            # OPEN CHROME
            if "open chrome" in command:
                speak("Opening Chrome")
                open_chrome()

            # OPEN YOUTUBE
            elif "open youtube" in command:
                speak("Opening YouTube")
                webbrowser.open("https://youtube.com")

            # OPEN CAMERA
            elif "open camera" in command:
                speak("Opening Camera")
                os.system("start microsoft.windows.camera:")

            # OPEN NOTEPAD
            elif "open notepad" in command:
                speak("Opening Notepad")
                os.system("start notepad")

            # PLAY SONG
            elif "play" in command:
                song = command.replace("play", "")
                speak("Playing " + song)
                pywhatkit.playonyt(song)

            # TIME
            elif "time" in command:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                speak("Current time is " + current_time)

            # DATE
            elif "date" in command:
                current_date = datetime.datetime.now().strftime("%d %B %Y")
                speak("Today is " + current_date)

            # WIKIPEDIA
            elif "wikipedia" in command:
                topic = command.replace("wikipedia", "")
                try:
                    result = wikipedia.summary(topic, sentences=2)
                    speak(result)
                except:
                    speak("Topic not found.")

            # GOOGLE SEARCH
            elif "search" in command:
                query = command.replace("search", "")
                webbrowser.open(f"https://google.com/search?q={query}")
                speak("Searching " + query)

            # SLEEP
            elif "sleep" in command:
                speak("Going to sleep mode.")
                break

            # SHUTDOWN
            elif "shutdown assistant" in command:
                speak("Goodbye Shiva")
                exit()
            elif "find" in command and "song" in command:
                speak("Tell me the song name")
                song_name = listen()
                if song_name:
                    speak("Playing " + song_name)
                    pywhatkit.playonyt(song_name)

            # OFFLINE AI
            else:
                answer = ask_ai(command)
                speak(answer)