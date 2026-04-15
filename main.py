import speech_recognition as sr
import pyttsx3
from datetime import datetime
import random

# NEW: global variables
user_name = ""
voice_gender = "female"

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)

    # NEW: voice switching
    voices = engine.getProperty('voices')
    if voice_gender == "male":
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)

    engine.say(text)
    engine.runAndWait()

def get_audio():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("???? Speak now...")
            audio = r.listen(source)

            command = r.recognize_google(audio)
            print(f"🤠🪅✔️ You said: {command}")
            return command.lower()

    # FIXED typo + better handling
    except sr.UnknownValueError:
        print("🤠🪅❌ Could not understand. Please try again.")
        speak("I didn't catch that. Please say it again.")

    except sr.RequestError as e:
        print(f"🤠🪅❌ API Error: {e}")
        speak("There seems to be an API error. Please try again later.")

    except Exception:
        print("🤠🪅❌ No voice detected.")
        speak("No voice detected. Please try again.")

    return ""

def respond_to_command(command):
    global user_name
    global voice_gender

    # NEW: store name
    if "my name is" in command:
        user_name = command.replace("my name is", "").strip()
        speak(f"Nice to meet you {user_name}")

    elif "hello" in command:
        if user_name:
            speak(f"Hi {user_name}! How can I help you?")
        else:
            speak("Heyy! How can I help you?")

    elif "your name" in command:
        speak("I am your Python voice assistant.")

    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")

    # NEW: date command
    elif "date" in command:
        today = datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {today}")

    # NEW: facts
    elif "fact" in command:
        facts = [
            "Honey never spoils.",
            "Octopuses have three hearts.",
            "Bananas are berries.",
            "The Eiffel Tower can grow taller in summer.",
            "Sharks existed before trees."
        ]
        speak(random.choice(facts))

    # NEW: voice change
    elif "use male voice" in command:
        voice_gender = "male"
        speak("Switched to male voice.")

    elif "use female voice" in command:
        voice_gender = "female"
        speak("Switched to female voice.")

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False

    else:
        speak("I'm not sure how to help with that")

    return True

def main():
    speak("Voice assistant activated. Say something!")

    while True:
        command = get_audio()

        # better handling when empty
        if not command:
            continue

        if not respond_to_command(command):
            break

if __name__ == "__main__":
    main()