import speech_recognition as sr
import random
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import pprint

listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def talk(text):
    engine.say(text)
    engine.runAndWait()


def hear_me():
    try:
        with sr.Microphone() as source:
            print('listening...')

            voice = listener.listen(source)
            cmd = listener.recognize_google(voice)
            cmd = cmd.lower()
            if 'Jarvis' in cmd:
                cmd = cmd.replace('Jarvis', '')
    except:
        pass

    return cmd


def Jarvis_():
    while True:
        cmd = hear_me()
        print(cmd)
        if 'play' in cmd:
            song = cmd.replace('play', '')
            talk('playing ' + song)
            pywhatkit.playonyt(song)
            print('playing'+song)
        elif 'time' in cmd:
            time = datetime.datetime.now().strftime('%I:%M %p')
            resp = "current time is" + time
            talk(resp)
            print(resp)
        elif 'Tell me about' in cmd:
            subject = cmd.replace('Tell me about', '')
            info = wikipedia.summary(subject, 4)
            print(info)
            talk(info)
        elif 'joke' in cmd:
            talk(pyjokes.get_joke())
        elif 'what can you do' in cmd:
            li_commands = {
                "open websites": "Example: 'open youtube.com",
                "time": "Example: 'what time it is?'",
                "date": "Example: 'what date it is?'",
                "launch applications": "Example: 'launch chrome'",
                "tell me": "Example: 'tell me about India'",
                "weather": "Example: 'what weather/temperature in Mumbai?'",
                "news": "Example: 'news for today' ", }
            ans = '''I can do lots of things,
            for example you can ask me time, date, weather in your city.
            I can open websites, launch application and more. '''
            print(ans)
            pprint.pprint(li_commands)
            talk(ans)
        else:
            talk("Sorry I can't understand. Can you say that again?")


Jarvis_()

