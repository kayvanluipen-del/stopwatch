from tkinter import *
import time
from tkinter import messagebox
from tkinter import font

stopwatch = Tk()
stopwatch.geometry("300x250")
stopwatch.title("stopwatch")


hour = StringVar()
hour.set("00")
H_input = Entry(stopwatch, width=3,font=("Arial", 18, ""),textvariable=hour)
minute = StringVar()
minute.set("00")
M_input = Entry(stopwatch, width=3,font=("Arial", 18, ""),textvariable=minute)
second = StringVar()
second.set("00")
S_input = Entry(stopwatch, width=3,font=("Arial", 18, ""),textvariable=second)

H_input.place(x=70,y=20)
M_input.place(x=140,y=20)
S_input.place(x=210,y=20)

def countdown():
    try:
        temp = int(H_input.get()) * 3600 +int(M_input.get()) * 60 + int(S_input.get())
    except:
        print("Please input the right value.")
    while temp > -1:
        mins, secs = divmod(temp, 60)
        hours = 00
        if mins > 60:
            hous, mins = divmod(mins, 60)
        hour.set("{:02d}".fromat(hours))
        minute.set("{:02d}".fromat(mins))
        second.set("{:02d}".fromat(secs))
        temp -= 1


set_time_countdown = Button(stopwatch, text= "Time countdown")#command=countdown)
set_time_countdown.place(x=100,y=50)







stopwatch.mainloop()