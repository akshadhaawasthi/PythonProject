from gtts import gTTS
import os
import keyboard
import tkinter as tk
from tkinter import *
from tkinter import filedialog
from tkinter import PhotoImage
import pyaudio
import docx
from docx import Document
import time
import PyPDF2
from PyPDF2 import PdfReader
from playsound import playsound
import easyocr

#############################################################################################################

parent = tk.Tk()
parent.title("Title Screen")
image = PhotoImage(file=r"C:\Users\aksha\Downloads\Techlogo.png")
label = Label(parent, image=image)
label.pack()
label.image = image
parent.update()


def speak(words):
    tts = gTTS(text=words, lang='en')
    tts.save("output.mp3")
    playsound("output.mp3")
    os.remove("output.mp3")


intro = "...Hi this is a software to help you read text out loud.. please select a file.."
speak(intro)

name = filedialog.askopenfilename(initialdir=r'C:\\',
                                  filetypes=(("PDF files", "*.pdf"), ("Word files", "*.docx"), ("Text files", "*.txt"),
                                             ("Image files", "*.jpg *.jpeg *.png")))

if name:

    x = (f'.... File path selected is {name}. to read it press R. ')
    speak(x)

    keyboard.wait('r')
    if name.endswith(".pdf"):
        reader = PdfReader(name)
        for page in reader.pages:
            x = page.extract_text()
            speak(x)

    elif name.endswith(".docx"):
        docu = docx.Document(name)
        for para in docu.paragraphs:
            x = para.text
            speak(x)
    elif name.endswith(".txt"):
        with open(name, "r") as file:
            x = file.read()
            speak(x)
    elif name.endswith((".jpg", ".jpeg", ".png")):
        speak("this may take some time")
        reader = easyocr.Reader(['en'])
        x = reader.readtext(name, detail=0)
        text = " ".join(x)
        speak(text)
        print(text)
    else:

        x = "please try again"
        speak(x)



else:

    x = (f'no file selected')
    speak(x)

speak("Task complete. You may close the window.")

parent.mainloop()
