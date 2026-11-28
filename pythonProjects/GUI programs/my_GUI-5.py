from tkinter.ttk import  *
import time
from tkinter import *
#Always import tkinter last cz some other imports mess with the rest of the code

window = Tk()


#Creating tabs
from tkinter import ttk
notebook = ttk.Notebook(window)
tab_1 = Frame(notebook)
tab_2 = Frame(notebook)

notebook.add(tab_1, text='TAB 1')
notebook.add(tab_2, text='TAB 2')

notebook.pack(fill= BOTH, expand=TRUE)

#Tab 2
#Creating a digital clock
def clock_update():
    #Most components of the clock are created using the .strftime("directives")

    time_string = time.strftime("%I:%M:%S %p")
    #%I gets the hour according to the 12hour clock, %M => minutes, %S => seconds, %p => AM/ PM
    time_label.config(text= time_string)

    day_string = time.strftime("%A")  # %A gets the day of the week
    Day_label.config(text=day_string)

    date_string = time.strftime("%B/%d/%Y")
    # %B gets the month of the year, %d => day of month, %Y => year
    Date_label.config(text=date_string)

    tab_2.after(1000, clock_update)  # .after(millisecs, call_func)
    # after every one second, the code will be ran again(updated)

clock = Frame(tab_2, relief=SUNKEN, bd=3, bg="black")  #Define clock frame
clock.pack()  #don't forget to pack with braces(You keep making that error)

time_label =  Label(clock, font=("Ink Free", 20), fg='#00ff00', bg="black")
time_label.pack()
Day_label =  Label(clock, font=("Ink Free", 15), fg='white', bg="black")
Day_label.pack()
Date_label =  Label(clock, font=("Ink Free", 13), fg='white', bg="black")
Date_label.pack()

clock_update()  #calling func

# Tab1
#Multiple balls
import my_module

WIDTH = 500  #Declare canvas width constant(a value we don't plan to change)
HEIGHT = 500 #Declare canvas length constant


canvas = Canvas(tab_1, relief=SUNKEN, bd=1, width=WIDTH, height=HEIGHT)
canvas.pack()

#Declare the class under a vars
Ball_white = my_module.Balls(canvas, 15, 15, 150, 2, 3, "white") #create ball
Ball_blue = my_module.Balls(canvas, 50, 50, 80, 3, 3, "blue") #create ball
Ball_orange = my_module.Balls(canvas, 20, 20, 140, 2, 4, "orange") #create ball
Ball_skyblue = my_module.Balls(canvas, 50, 50, 100, 5, 3, "skyblue") #create ball

while True:
    Ball_skyblue.move()  #Calling class function of particular var
    Ball_blue.move()  #Calling class function of particular var
    Ball_white.move()  #Calling class function of particular var
    Ball_orange.move()  #Calling class function of particular var

    tab_1.update()
    time.sleep(0.01)

#For some REASON!! the code returns an error when we loop(while) thus the whole code bunch must be the last



window.mainloop()