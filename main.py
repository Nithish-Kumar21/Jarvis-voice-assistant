import speech_Recognition as sr
import random
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import pprint

cmd = ""

listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def talk(text):
    engine.say(text)
    engine.runAndWait()


def jarvis_():
    cmd1 = hear_me()
    if 'play' in cmd1:
        song = cmd1.replace('play', '')
        talk('playing ' + song)
        pywhatkit.playonyt(song)
        print('Jarvis: playing' + song)
    elif 'time' in cmd1:
        time = datetime.datetime.now().strftime('%I:%M %p')
        resp = "current time is" + time
        talk(resp)
        print("Jarvis:" + resp)
    elif 'tell me about' in cmd1:
        subject = cmd.replace('Tell me about', '')
        info = wikipedia.summary(subject, 4)
        print("Jarvis:" + info)
        talk(info)
    elif 'joke' in cmd1:
        joke = pyjokes.get_joke()
        talk(joke)
        print("Jarvis:" + joke)

    elif 'what can you do' in cmd1:
        li_commands = {
            "open websites": "Example: 'Jarvis open youtube.com.",
            "time": "Example: 'what time it is now? Jarvis'",
            "date": "Example: 'Jarvis what date it is Today?'",
            "launch applications": "Example: 'Jarvis launch chrome.'",
            "tell me": "Example: 'Tell me about something Jarvis'",
            "weather": "Example: 'What is the weather in Chennai Jarvis ? '",
            "news": "Example: 'Update me with news Jarvis' ", }
        ans = '''I can do lots of things,
                    for example you can ask me time, date, weather in your city.
                    I can open websites, launch application and more. '''
        print("Jarvis" + ans)
        pprint.pprint(li_commands)
        talk(ans)
    else:
        mem_process(cmd1)


def hear_me():
    try:
        with sr.Microphone() as source:
            print('listening...')
            voice = listener.listen(source)
            cmdinput = listener.recognize_google(voice)
            cmdinput = cmdinput.lower()
            if 'jarvis' in cmdinput:
                cmdinput = cmdinput.replace('jarvis', '')

    except :
        pass
    return cmdinput


def mem_process(inp):
    request1 = inp
    x = open("Memory.txt", "r")
    file=open("Memory.txt",'a')
    y = x.readlines()
    key = []
    for i in y:
        if request1 in i:
            final = i.split("|")
            key.extend(final)
            break
    if key==[]:
        key.append("Sorry can't Understand")

    for i in key:
        if request1 in key:
            res = key[random.randint(-2, -1)]
            #talk(res)
            print("Jarvis:"+res)
        else:
            out = "Sorry I can't understand what you are saying."
            print("Jarvis:"+out)
            answer="y"
            q=[]
            a=[]
            while True:
                print("If you allow me i can learn that\n")
                answer=input("enter your request: ")
                if answer == "y":
                    print("Enter the question\n")
                    question= input(">>>")
                    q.append(question)
                    while True:
                        print("Is there any other question??")
                        y=input("enter y or n")
                        while y=="y":
                            print("Enter the question\n")
                            question= input(">>>")
                            q.append(question)
                            print("Is there any other question??")
                            y=input("enter y or n")
                        break
                    print("Enter my response\n")
                    answer_q=input('>>>')
                    a.append(answer_q)
                    while True:
                        print("Is there any other answer??")
                        y=input("enter y or n")
                        while y=="y":
                            print("Enter the answer\n")
                            answer_q= input(">>>")
                            a.append(answer_q)
                            print("Is there any other answer??")
                            y=input("enter y or n")
                        break
                    q_append=""
                    a_append=""
                    line=""
                    for i in q:
                        q_append+= i+"|"
                    for i in a:
                        a_append+=i+"|"
                    lst=list(a_append)
                    lst.pop(-1)
                    a_append=""
                    for i in lst:
                        a_append+=i
                    line="\n"+q_append+a_append
                    file.write(line)
                    file.close()
                break
        key.clear()


while True:
    jarvis_()

