import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import pyjokes
import smtplib
from email.message import EmailMessage


# ---------------- TEXT TO SPEECH SETUP ----------------
engine = pyttsx3.init()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()


# ---------------- GREETING FUNCTION ----------------
def wish_me():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("I am your Voice Assistant. How can I help you?")


# ---------------- VOICE INPUT FUNCTION ----------------
def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
        return query.lower()

    except Exception:
        speak("Sorry, I didn't catch that. Please say that again.")
        return ""


# ---------------- EMAIL FUNCTION (SAFE VERSION) ----------------
def send_email(to, content):
    try:
        email_user = os.getenv("EMAIL_USER")
        email_pass = os.getenv("EMAIL_PASS")

        if not email_user or not email_pass:
            speak("Email credentials are not set in environment variables.")
            return

        msg = EmailMessage()
        msg.set_content(content)
        msg["Subject"] = "Voice Assistant Message"
        msg["From"] = email_user
        msg["To"] = to

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(email_user, email_pass)
        server.send_message(msg)
        server.quit()

        speak("Email has been sent successfully!")

    except Exception as e:
        print(e)
        speak("Sorry, I was unable to send the email.")


# ---------------- MAIN PROGRAM ----------------
if __name__ == "__main__":
    wish_me()

    while True:
        query = take_command()

        if not query:
            continue

        # Wikipedia Search
        elif "wikipedia" in query:
            speak("Searching Wikipedia...")
            topic = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(topic, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except:
                speak("Sorry, I could not find information.")

        # Open Websites
        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        # Play Music
        elif "play music" in query:
            music_dir = "songs"
            if os.path.exists(music_dir):
                songs = os.listdir(music_dir)
                if songs:
                    speak("Playing music")
                    os.startfile(os.path.join(music_dir, songs[0]))
                else:
                    speak("No songs found in folder.")
            else:
                speak("Songs folder not found.")

        # Joke
        elif "tell me a joke" in query:
            joke = pyjokes.get_joke()
            print(joke)
            speak(joke)

        # Time
        elif "time" in query:
            str_time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {str_time}")
            print(str_time)

        # Date
        elif "date" in query:
            today = datetime.date.today()
            speak(f"Today's date is {today}")
            print(today)

        # Send Email
        elif "send email" in query:
            speak("What should I say?")
            content = take_command()
            speak("Please type the receiver email address in the terminal.")
            to = input("Enter receiver email: ")
            send_email(to, content)

        # Exit
        elif "exit" in query or "quit" in query or "stop" in query:
            speak("Goodbye! Have a nice day!")
            break

        else:
            speak("Sorry, I don't know how to do that yet.")
