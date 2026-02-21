#from cProfile import label
from asyncio.windows_events import NULL
from tkinter import*
from tkinter import font
from PIL import Image, ImageTk
import action

import speech_to_text

#from tkinter.tix import COLUMN
root = Tk()
root.title("AI Assistant")
root.geometry("500x675")
root.resizable(False, False)  # now we can't resize the frame
root.config(bg="#6F8FAF")

# Ask Function
# Ask Function
def ask():
    user_val = speech_to_text.speech_to_text()

    if user_val is None:
        return   # stop if speech failed

    bot_val = action.Action(user_val)

    text.insert(END, "user---> " + user_val + "\n")

    if bot_val is not None:
        text.insert(END, "BOT <--- " + str(bot_val) + "\n")

    if bot_val == "okay":
        root.destroy()
# Send function
def send():
    user_val = entry.get()
    bot_val = action.Action(user_val)
    text.insert(END, "user---> " + user_val + "\n")
    if bot_val:
        text.insert(END, "BOT <--- " + str(bot_val) + "\n")
    entry.delete(0, END)

# Delete Function 
def delete():
    text.delete("1.0", END)

# frame 
frame = LabelFrame(root, padx=80, pady=20, borderwidth=3, relief="raised", bg="#6F8FAF")
frame.grid(row=0, column=0, padx=55, pady=20)
frame.grid_columnconfigure(0, weight=1)

# text label 
text_label = Label(frame, 
                text ="AI Assistant",
                font=("Comic Sans MS",16 ,"bold"),
                bg="#4F81BD",
                fg="black",
                padx=10,
                pady=5) 
text_label.grid(row=0, column=0 , padx=20, pady=10)

# Image Label 
img = Image.open("assistant.png")      # open image
img = img.resize((250, 250))          # resize to proper size
image = ImageTk.PhotoImage(img)       # convert for Tkinter

image_label = Label(frame, image=image, bg="#6F8FAF")
image_label.image = image
image_label.grid(row=1, column=0, pady=20)

# Adding a text widget 
text = Text(root, font=('Courier', 10, 'bold'), bg="#356693", width=45, height=5)
text.place(x=70, y=430)

# Entry Widget 
entry= Entry(root,justify=CENTER)
entry.place(x=78,y=520, width=350,height=40) 

# Button-1
button1= Button(root,text="ASK", bg="#356696", pady=16, padx=40,borderwidth=3,relief=SOLID, command=ask)
button1.place(x=70,y=575)

# Button-2
button2= Button(root,text="Send", bg="#356696", pady=16, padx=40,borderwidth=3,relief=SOLID, command=send)
button2.place(x=360,y=575)

#Button-3
button3= Button(root,text="Delete", bg="#356696", pady=16, padx=40,borderwidth=3,relief=SOLID, command=delete)
button3.place(x=212,y=575)

root.mainloop()