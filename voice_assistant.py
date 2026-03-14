import speech_recognition as sr
import pyttsx3
import webbrowser

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

speak("Hello Kanishka, how can I help you?")

while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio)
            command = command.lower()

            print("You said:", command)

            if "youtube" in command:
                speak("Opening YouTube")
                webbrowser.open("https://youtube.com")

            elif "hello" in command:
                speak("Hello Kanishka")

            elif "stop" in command:
                speak("Goodbye")
                break

        except:
            print("Could not understand")
