import speech
import speak
import computaion

def main():
    speak.greet()
    while True:
        print("waiting for wakeup call....")
        awake=speech.wake()
        if awake:
            speak.say("hey there! im awake now ask me anything ")
            while awake:
                print("listining command....")
                command=speech.listen_command()
                print(f'you said {command}')
                handaled=False
                try:
                    if "what can you do" in command or "help" in command:
                        computaion.help()
                        handaled=True
                    if "essay" in command:
                        computaion.write_essay()
                        handaled=True
                    if "time" in command:
                        computaion.current_time()
                        handaled=True
                    if "whatsapp" in command:
                        if "call" in command:
                            computaion.whatsapp().whatsapp_call()
                            handaled=True
                        elif "message" in command:
                            computaion.whatsapp().whatsapp_message()
                            handaled=True
                        else:
                            handaled=False
                    if "date" in command:
                        computaion.date()
                        handaled=True
                    if "search" in command or "google" in command:
                        computaion.google_search()
                        handaled=True
                    if "song" in command or "music" in command:
                        played_music=computaion.music()
                        if played_music:
                            speak.say("going to sleep wake me up after song ends ")
                            awake=False
                        handaled=True
                    if "temprature" in command or "weather" in command:
                        computaion.weather()
                        handaled=True
                    if "goodbye jarvis" in command:
                        speak.bye()
                        awake = False
                        handaled=True
                    if not handaled:
                        speak.say(computaion.ai_api(command))
                except TypeError:
                    pass

if __name__=="__main__":
    main()