import ntpath
import os
import sys
from gtts import gTTS  
import requests
from requests.api import request
import speech_recognition as sr 
import datetime
import os
import time
import cv2  
import random
from requests import get
import wikipedia  
import webbrowser    
import webbrowser                           
import smtplib  
import pyjokes  
import pyautogui  
import psutil  
import PyPDF2  
import pywikihow  
from audioplayer import AudioPlayer
from PyQt5 import QtWidgets, QtGui, QtCore  
from PyQt5.QtCore import QTimer, QTime, QDate, Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUiType
from JarvisUI import Ui_Jarvis
import audioplayer  
from polygon import RESTClient
from polygon import WebSocketClient
import wolframalpha 
import pygetwindow as gw
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart



class person:
    name = 'suraj vishwakarma '

    def setName(self, name):
        self.name = name


class Jarvis:
    name = 'Jarvis'

    def setName(self, name):
        self.name = name


person_obj = person()
Jarvis_obj = Jarvis()
Jarvis.name = "Jarvis"
person_obj.name = "suraj vishwakarma"



def speak(audio):
    tts = gTTS(audio)
    tts.save('Jarvis.mp3')
    audioplayer.AudioPlayer('Jarvis.mp3').play(block=True)




def wish():
    hour = int(datetime.datetime.now().hour)

    if hour >= 8 and hour < 12:
        speak("good morning")
    elif hour >= 13 and hour < 18:
        speak("good afternoon")
    else:
        speak("good evening")
    speak("i am Jarvis sir. please tell me how can i help you")




def news():
    # paste your key in the dash
    main_url = "https://www.hindustantimes.com/"
    main_page = requests.get(main_url).json()
    articles = main_page["articles"]
    head = []
    day = ["fist", "second", "third", "fourth", "five",
           "six", "seven", "eight", "ninth", "tenth"]
    for ar in articles:
        head.append(ar["title"])
    for i in range(len(day)):
        speak(f"today's {day[i]} news is: {head[i]}")




def tellDay():

    day = datetime.datetime.today().weekday() + 1

    Day_dict = {1: 'Monday', 2: 'Tuesday',
                3: 'Wednesday', 4: 'Thursday',
                5: 'Friday', 6: 'Saturday',
                7: 'Sunday'}

    if day in Day_dict.keys():
        day_of_the_week = Day_dict[day]
        print(day_of_the_week)
        speak("The day is " + day_of_the_week)




def date():
    year = int(datetime.datetime.now().year)
    month = int(datetime.datetime.now().month)
    date = int(datetime.datetime.now().day)
    speak("the current date is")
    speak(date)
    speak(month)
    speak(year)




def screenshot():
    img = pyautogui.screenshot()
    img.save("screen.png")




def cpu():
    usage = str(psutil.cpu_percent())
    speak("CPU is at" + usage)
    battery = psutil.sensors_battery()

    plugged = battery.power_plugged
    percent = str(battery.percent)
    plugged = "Plugged In" if plugged else "Not Plugged In"
    speak("battery is at ")
    speak(percent+'% | '+plugged)
    



def cam():
    video_capture = cv2.VideoCapture(0)

    cv2.namedWindow("Facecam")

    while True:
        ret, frame = video_capture.read()
        cv2.imshow("Facecam", frame)

        # This breaks on 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()




def pdf_reader():
    book = open(input("enter path to pdf:"), 'rb')
    pdfReader = PyPDF2.PdfFileReader(book)
    pages = pdfReader.getNumPages()
    speak(f"total number of pages in this book {pages}")
    speak("please enter a page number from 0 to something i have to read")
    pg = int(input("enter here:"))
    page = pdfReader.getPage(pg)
    text = page.extractText()
    speak(text)




def support():
    url = "https://github.com/https-github-com-zameel28/F.R.I.D.A.Y"
    webbrowser.get().open(url)




def setup():
    list = ["Ironman Airborne.mp3","Iron Man Music.mp3","Iron Man.mp3"]
    audioplayer.AudioPlayer(random.choice(list)).play(block=True)




def intro():
    list = ["Ironman Airborne.mp3","Iron Man Music.mp3","Iron Man.mp3"]
    audioplayer.AudioPlayer(random.choice(list)).play(block=True)




class MainThread(QThread):
    def __init__(self):
        super(MainThread, self).__init__()

    def run(self):
        self.TaskExecution()



    def takecommand(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 1
            audio = r.listen(source,timeout=5,phrase_time_limit=8)

        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")

        except Exception as e:
            # print(e)
            print("Say that again please...")
            return "None"
        return query



    def TaskExecution(self):
        setup()
        wish()
        while True:
            self.query = self.takecommand().lower()

            if "open calendar" in self.query:
                url = "https://calendar.google.com/calendar/u/0/r"
                webbrowser.get().open(url)

            elif "open command prompt" in self.query:
                os.system("start cmd")

            elif "open camera" in self.query:
                cam()

            elif "ip address" in self.query:
                ip = get('http://api.ipify.org').text
                speak(f"your ip address is {ip}")

            elif 'introduce yourself' in self.query:
                intro()
                speak("Hello sir, I am J.A.R.V.I.S.")
                speak("I am created by suraj brijesh vishwakarma")
                speak("I was made by using python")
                speak("You can ask me to perform tasks, fetch information, control your system, and much more.")
                speak("Let’s get started.")

            elif 'time' in self.query:
                strTime = datetime.datetime.now().strftime("%H:%M")
                speak(f"Sir, the time is {strTime}")

            elif "take a screenshot" in self.query:
                screenshot()
                speak("Done!")
            
            elif 'open google' in self.query:
                webbrowser.open_new_tab("https://google.com")

            elif "open facebook" in self.query:
                speak("Opening Facebook...")
                webbrowser.open_new_tab("https://www.facebook.com") 

            elif "open insta" in self.query:
                speak("Opening instagram...")
                webbrowser.open_new_tab("https://www.instagram.com")

    

            elif "best detailing studio" in self.query:
                speak("Opening page...")
                webbrowser.open_new_tab("https://www.google.com/search?q=diesel+revolution+custom+and+care&client=ms-android-oppo&sca_esv=2f9c8c540533396c&sxsrf=AHTn8zpCStUyYLAdafxWoh0FWQ96gMDYoQ:1742236909087&source=lnms&sa=X&ved=0ahUKEwi_s9Kg4pGMAxUSZfUHHZUxByYQ0pQJCBc&biw=360&bih=661&dpr=3#ebo=0")
            
            elif "support" in self.query:
                support()

            elif "stock price of" in self.query:
                search_term = self.query.split("for")[-1]
                url = "https://www.google.com/search?q=tesla+stock+price" + search_term
                webbrowser.get().open(url)
                speak("Here is what I found for " + search_term + " on google")

            elif "open youtube" in self.query:
                search_term = self.query.split("for")[-1]
                search_term = search_term.replace(
                    "open youtube", "").replace("search", "")
                url = "https://www.youtube.com/results?search_query=" + search_term
                webbrowser.get().open(url)
                speak("Here is what I found for " + search_term + "on youtube")

            elif "wikipedia" in self.query:
                speak("serching wikipedia")
                self.query = self.query.replace("wikipedia", "").strip()
                result = wikipedia.summary(self.query, sentence=2)
                speak("according to wikipedia:")
                speak(result)
                print(result)

            elif "search google" in self.query:
                speak("sir, what should i search")
                cm = self.takecommand().lower()
                webbrowser.open(f"https://www.google.com/search?q={cm}")

           
            elif "how are you" in self.query:
                list = ["I'm fine, glad you me that"]
                speak(random.choice(list))

            elif "i love you" in self.query:
                speak("i love you tooo")
                
            elif "open google" in self.query:
                url="https://www.google.com"
                cm = self.takecommand().lower()
                webbrowser.get.open(url)

            elif "write a note" in self.query:
                speak("What should i write, sir")
                note = self.takecommand()
                file = open('Jarvis/Jarvis.txt', 'w')
                speak("Sir, Should i include date and time")
                snfm = self.takecommand().lower()
                if 'yes' in snfm or 'sure' in snfm:
                    strTime = datetime.datetime.now().strftime("%H:%M")
                    file.write(strTime)
                    file.write(" :- ")
                    file.write(note)
                else:
                    file.write(note)

            elif "day" in self.query:
                tellDay()

            elif "show note" in self.query:
                speak("Showing Notes")
                file = open("Jarvis/Jarvis.txt", "r")
                print(file.read())
                speak(file.read())

            elif "route to" in self.query:
                search_term = self.query.split("to")[-1]
                url = "https://www.google.co.in/maps/dir/" + search_term
                webbrowser.get().open(url)
                speak("Here is what I found for" +
                      search_term + "on google maps")

          

            elif 'ask' in self.query or "question" in self.query:
                speak(
                    'I can answer to computational and geographical questions  and what question do you want to ask now')
                question = self.takecommand().lower()
                app_id = "your key"
                client = wolframalpha.Client('your key')
                res = client.query(question)
                answer = next(res.results).text
                speak(answer)
                print(answer)

            elif "send email" in self.query:
                speak("What should i say")
                self.query = self.takecommand().lower()

                email = "yourmail@gmail.com"
                password = "passcode"
                send_to_person = input("Enter the reciver ID:")
                message = self.query

                server = smtplib.SMTP('smtp.gmail.com', 587)
                server.starttls()
                server.login(email, password)
                server.sendmail(email, send_to_person, message)
                server.quit()
                speak("email has been sent to %s" % send_to_person)

            elif "where i am" in self.query or "where we are" in self.query:
                speak("wait sir, let me check")
                try:
                    ipAdd = requests.get("https://api.ipify.org").text
                    print(ipAdd)
                    url = 'https://get.geojs.io/v1/ip/geo'+ipAdd+'.json'
                    geo_request = requests.get(url)
                    geo_data = geo_request.json()
                    city = geo_data['city']
                    country = geo_data['country']
                    speak(
                        f"sir i an not sure, but i think we are in {city} city of {country} country")
                except Exception as e:
                    speak("sorry sir")
                    pass

           

            elif "tell me a joke" in self.query:
                joke = pyjokes.get_joke()
                speak(joke)

            elif "shutdown the system" in self.query:
                os.system("shutdown -s -t -0")

            elif "restart the system" in self.query:
                os.system("shutdown -r -t -0")

            elif "sleep the system" in self.query:
                os.system("rundll32.exe powerprof.dll,SetSuspendState 0,1,0")

            elif "change window" in self.query:
                speak("switching windows")
                pyautogui.keyDown("alt")
                pyautogui.keyDown("tab")
                time.sleep(1)
                pyautogui.keyUp("alt")

            elif " me news" in self.query:
                speak("please wait sir, fetching the latest news")
                news()

            elif "open control panel" in self.query:
                speak("Opening Control Panel")
                os.system("control")

            elif "open network settings" in self.query:
                speak("Opening Network and Sharing Center")
                os.system("control.exe /name Microsoft.NetworkAndSharingCenter")

            elif "open sound settings" in self.query:
                speak("Opening Sound Settings")
                os.system("control mmsys.cpl")

            elif "open mouse settings" in self.query:
                speak("Opening Mouse Settings")
                os.system("control main.cpl")

            elif "open keyboard settings" in self.query:
                speak("Opening Keyboard Settings")
                os.system("control keyboard")

            elif "open device manager" in self.query:
                speak("Opening Device Manager")
                os.system("devmgmt.msc")

            elif "open programs and features" in self.query:
                speak("Opening Programs and Features")
                os.system("appwiz.cpl")

            elif "close tab" in self.query:
                speak("Closing the tab")
                pyautogui.hotkey("ctrl", "w")

            elif "close application" in self.query:
                speak("Closing the application")
                pyautogui.hotkey("alt", "f4")

            elif "restore" in self.query:
                speak("Restoreing the window")
                pyautogui.hotkey("win", "up")
                

        

            elif "sleep now" in self.query:
                speak("okay sir")
                break

            elif "activate how to do mode" in self.query:
                from pywikihow import search_wikihow
                speak("activated how to do mode")
                how = self.takecommand()
                max_result = 1
                how_to = search_wikihow(how, max_result)
                assert len(how_to) == 1
                how_to[0].print()
                speak(how_to[0].summary)

            elif "exit" in self.query:
                sys.exit()

            elif 'hey' in self.query or 'hi' in self.query or 'hello' in self.query or 'ok' in self.query:
                greetings = ["hey, how can I help you" + person_obj.name, "hey, what's up?" + person_obj.name,
                             "I'm listening" + person_obj.name, "how can I help you?" + person_obj.name, "hello" + person_obj.name]
                greet = greetings[random.randint(0, len(greetings)-1)]
                speak(greet)

            elif "what is your name" in self.query or "what's your name" in self.query or "tell me your name" in self.query:

                if person_obj.name:
                    # gets users name from voice input
                    speak(f"My name is {Jarvis.name}, {person_obj.name}")
                else:
                    # incase you haven't provided your name.
                    speak(
                        f"My name is {Jarvis_obj.name}. what's your name sir?")

            elif "my name is" in self.query:
                person_name = self.query.split("is")[-1].strip()
                speak("okay, i will remember that sir" + person_name)
                # remember name in person object
                person_obj.setName(person_name)

            elif "what is my name" in self.query:
                speak("Your name must be " + person_obj.name)

            elif "your name should be" in self.query:
                Jarvis_name = self.query.split("be")[-1].strip()
                speak("okay, i will remember that my name is " + Jarvis_name)
                Jarvis.setName(Jarvis_name)  # remember name in asis object

            elif "how are you" in self.query or "how are you doing" in self.query:
                speak("I'm very well, thanks for asking " +
                      person_obj.name + "sir")

            elif "toss coin" in self.query or "flip coin" in self.query:
                moves = ["head", "tails"]
                cmove = random.choice(moves)
                speak("I chose " + cmove)


startExecution = MainThread()


class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Jarvis()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.startTask)
        self.ui.pushButton_2.clicked.connect(self.close)

    def startTask(self):
        self.ui.movie = QtGui.QMovie("untitled-6.gif")
        self.ui.label.setMovie(self.ui.movie)
        self.ui.movie.start()
        startExecution.start()




app = QApplication(sys.argv)
Jarvis = Main()
Jarvis.show()
sys.exit(app.exec_())
