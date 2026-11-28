from tkinter.ttk import  *
import time
from tkinter import *
#Always import tkinter last cz some other imports mess with the rest of the code

window = Tk()
window.geometry("500x500")

#Moving widgets on a window
def move_up(event):
    moving_ball.place(x= moving_ball.winfo_x(), y=moving_ball.winfo_y()-10)
    print("Up, W key pressed")
    #the code ^^ changes only the widget's y-postion with respect to the window
def move_down(event):
    moving_ball.place(x= moving_ball.winfo_x(), y=moving_ball.winfo_y()+10)
    #the code ^^ changes the widget's y+postion with respect to the window
def move_left(event):
    moving_ball.place(x= moving_ball.winfo_x()-10, y=moving_ball.winfo_y())
    #the code ^^ changes the widget's x-postion with respect to the window
def move_right(event):
    moving_ball.place(x= moving_ball.winfo_x()+10, y=moving_ball.winfo_y())
    #the code ^^ changes the widget's x-postion with respect to the window

text =Label(window, text='Press arrow keys to move image', font=('Comic-sans', 25)).pack(side=TOP)

Bball =  PhotoImage(file="my_GUI_icon.png")
moving_ball = Label(window, image=Bball, height=100, width=100, relief=SUNKEN, bd=2)
moving_ball.place(x=0, y=60)
moving_ball.pack()

#Bind the window (listen for key events from the window)
window.bind("<w>", move_up)
window.bind("<s>", move_down)
window.bind("<a>", move_left)
window.bind("<d>", move_right)
window.bind("<Up>", move_up)    #Listens _for arrow key events
window.bind("<Down>", move_down)   #Listens for arrow key events
window.bind("<Left>", move_left)   #Listens for arrow key events
window.bind("<Right>", move_right)    #Listens for arrow key events

window.update()
window.mainloop()