import datetime 
import speech
import speak
import time
import os
import dotenv
import webbrowser
import requests
from openai import OpenAI
import pyautogui



def help():
    speak.say("""I can help you with: 
    Check the current time, date, and weather
    Play songs on YouTube,
    Search on Google,
    Send whatsapp messages and make whatsapp calls,
    write essay's for you,
    Answer general questions,and more!
    (please note: that for whatsapp feature to work you need
    to have whatsapp installed from nmicrosoft app store and your account signed inn).
    """)



def date():
    current_date = datetime.date.today()
    current_date = current_date.strftime("%B %d, %Y")
    speak.say(f"it's {current_date} today. ")



def current_time():
    now = datetime.datetime.now()
    current_time = now.strftime("%I:%M %p") # to format time
    speak.say(f"The current time is: {current_time}")



def music():
    song_name=None
    got_name=False
    speak.say("What song do you want to play? ,Please only speak songs name. ")
    while song_name==None:
        song_name=speech.listen_command()
        if song_name != None:
            got_name=True
            break
        elif not got_name:
            speak.say("please speak the song's name or menu to go back")


    if got_name and song_name !="menu": 
        dotenv.load_dotenv()
        speak.say(f'playing {song_name}')
        key=os.getenv("youtube_apikey")
        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            'part': 'snippet',
            'q': song_name,
            'type': 'video',
            'maxResults': 5,
            'key': key
        }
        response = requests.get(url, params=params)
        response=response.json()
        video_id=response['items'][0]['id']['videoId'] 
        webbrowser.open(f'https://www.youtube.com/watch?v={video_id}')
        return True
    else:
        speak.say("you did not told me any name going back to main menu")
        speak.say("ask me anything or aske me what i can do ")
        return False



def google_search():
    speak.say("what do you want me to search for ")
    key=speech.listen_command()
    url=f"https://www.google.com/search?q={key}"
    webbrowser.open(url)



def ai_api(question):
    if not "detail" in question:
        question=f"{question} explain in max 3 lines and do not say anything about me saying you to explain in 4 lines"
    dotenv.load_dotenv()
    key=os.getenv("chatbot_key")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=key,
    )
    completion = client.chat.completions.create(
    model="meta-llama/llama-3.3-8b-instruct:free",
    messages=[
        {
          "role": "user",
          "content": f"{question}"
        }
    ]
    )
    return completion.choices[0].message.content


class whatsapp:



    def whatsapp_message(self):
        got_name=False
        got_message=False
        name=None
        Message=None
        speak.say("Who do you want to message ? ")
        while name==None:
            name=speech.listen_command()
            if name!=None:
                got_name=True
            if not got_name:
                speak.say("please say name or just say menu to return to main menu")
            if name=="menu":
                speak.say("returning to menu ")
                return 0
        speak.say(f"what message do you want to send to {name}? ")
        while Message==None:
            Message=speech.listen_command()
            if Message!=None:
                got_message=True
            if not got_message:
                speak.say("please tell what to send or just say menu to return to main menu")
            if Message=="menu":
                speak.say("returning to menu ")
                return 0
        speak.say(f"sending the message {Message} to {name}  if you wish to cancel it please say cancel ")
        print("checking if user wish to cancel....")
        if coice:=speech.listen_command() == "cancel":
            speak.say("you canceled the message returning to menu ")
            return 0
        else:
            print("sending message.... ")
            os.system("start whatsapp:")
            pyautogui.hotkey("ctrl", "f")
            time.sleep(1)
            pyautogui.typewrite(name)
            time.sleep(1)
            pyautogui.press("down")
            time.sleep(1)
            pyautogui.press("enter")
            time.sleep(1)
            pyautogui.typewrite(Message)
            time.sleep(1)
            pyautogui.press("enter")
            time.sleep(1)
            button = pyautogui.locateCenterOnScreen("assets\\close_whatsapp.png", confidence=0.8)
            pyautogui.click(button)
            speak.say("message sent returning to menu ")



    def whatsapp_call(self):
        got_name=False
        name=None
        speak.say("Who do you want to call ? ")
        while name==None:
            name=speech.listen_command()
            if name!=None:
                got_name=True
            if not got_name:
                speak.say("please say name or just say menu to return to main menu")
            if name=="menu":
                speak.say("returning to menu ")
                return 0
        speak.say(f"calling {name}  if you wish to cancel it please say cancel ")
        print("checking if user wish to cancel....")
        if coice:=speech.listen_command() == "cancel":
            speak.say("you canceled the call returning to menu ")
            return 0
        else:
            print(f"calling {name}....")
            os.system("start whatsapp:")
            pyautogui.hotkey("ctrl", "f")
            time.sleep(1)
            pyautogui.typewrite(name)
            time.sleep(1)
            pyautogui.press("down")
            time.sleep(1)
            pyautogui.press("enter")
            time.sleep(4)
            button = pyautogui.locateCenterOnScreen("assets\\whatsapp_call.png", confidence=0.8)
            pyautogui.click(button)



def weather():
    dotenv.load_dotenv()
    key=os.getenv("weather_apikey")
    base_url="http://api.weatherapi.com/v1"
    city=get_user_city()
    prams={
        'key':key,
        'q':city
    }
    weather=requests.get(f"{base_url}/current.json",params=prams).json()
    speak.say(f"""Right now the temperature in {city} is {weather['current']['temp_c']}°C which feels like {weather['current']['feelslike_c']}°C,
                oor {weather['current']['temp_f']}°F which feels like {weather['current']['feelslike_c']}°F, the wind is blowing at {weather['current']['wind_mph']} miles
                per hour or {weather['current']['wind_kph']} kilometers per hour, the humidity is {weather['current']['humidity']} percent,
                and the visibility is around {weather['current']['vis_km']} kilometers or {weather['current']['vis_miles']} miles.""")



def get_user_city():
    # Get public IP
    ip = requests.get("https://api.ipify.org").text
    # Get location info using IP   
    response = requests.get(f"http://ip-api.com/json/{ip}").json()
    return response.get("city")



def write_essay(): 
    topic=None
    got_topic=False
    speak.say("Please tell topic for essay ")
    print("listening for topic.....")
    while topic==None:
        topic=speech.listen_command()
        if topic!=None:
            got_topic=True
        if not got_topic:
            speak.say("please tell the topic or just say menu to return to main menu")
            print("listening for topic.....")
        if topic=="menu":
            speak.say("returning to menu ")
            return 0
    print(f"your topic {topic}....")
    essay=ai_api(f"write a detail eassy on the topic {topic}.")
    folder="YOUR_ESSAYS"
    try:
        os.mkdir(folder)
    except FileExistsError:
        pass
    print("writing.....")
    speak.say(f"writing your essay on topic {topic}. ")
    file=os.path.join(folder,f"{topic}_ESSAY.doc")
    with open(file,"w") as f:
        f.write(essay)
    speak.say(f"essay completed, saved as {topic}_ESSAY.doc in folder your_essays")




