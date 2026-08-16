import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1  
        audio = r.listen(source)
    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in') 
        print(f"User said: {query}\n")
    except Exception:
        return "None"
    return query

if __name__ == "__main__":
    speak("Hello Sir, I am Jarvis. Your setup is ready.")
    while True:
        query = takeCommand().lower()
        if 'hello' in query:
            speak("Hello Sir, how are you?")
        elif 'stop' in query:
            speak("Goodbye Sir!")
            break