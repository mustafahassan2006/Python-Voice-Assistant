# dependacies pyttsx3
import pyttsx3

def say(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 220)        # speed (words per minute)
    engine.setProperty('volume', 1.0)      # volume: 0.0 to 1.0
    engine.say(text)
    engine.runAndWait()

def greet():
    say("""Hey, this is your personal assistant jarvis.
           To wake me up say "Wake up jarvis". just ask me
           "What can you do " an i will tell you. When you, 
           are done with me just say "goodbye jarvis".
        """)
    
def bye():
    say("""Bye for now. If you want anything again just say my wake word "wake up jarvis " """)