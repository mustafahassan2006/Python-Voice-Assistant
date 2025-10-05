#DEPENDACIES PYAUDIO SPEECHRECOGNITION
import speech_recognition as sr

def wake():
    Wake_Word="wake up jarvis"
    command=listen_command()
    try:
        if Wake_Word in command:
            return True
    except TypeError:
        pass
    return False
    
def listen_command():
    r = sr.Recognizer()
    r.pause_threshold = 1
    with sr.Microphone() as source:
        try:
            audio = r.listen(source)
            command = r.recognize_google(audio).lower()
            return command.lower()
        except sr.exceptions.UnknownValueError:
            pass

