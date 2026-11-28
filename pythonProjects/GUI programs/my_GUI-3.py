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
tab_3 = Frame(notebook)
tab_4 = Frame(notebook)

notebook.add(tab_1, text='TAB 1')
notebook.add(tab_2, text='TAB 2')
notebook.add(tab_3, text='TAB 3')
notebook.add(tab_4, text='TAB 4')

notebook.pack(fill= BOTH, expand=TRUE)


#   Tab 1
def load_func():

    #loop so the value adds so long as it isn't > bar's limit(100)
    total_GB = 50    # GB * speed == 100(bar's max limit)
    speed = 2
    downloaded = 0
    while(downloaded < total_GB):
        time.sleep(0.1)   #slow the motion so we can see
        load_bar['value'] += (speed/ total_GB) * 100
        downloaded += speed
        current_val = str(downloaded * 100/ total_GB)
        value.set(current_val+'%')  #var.set  updates a var's text if it was set to StringVar()
        tab_1.update_idletasks()  #.update_idletasks refreshes the window after every loop
                                   #so the bar doesn't wait till completion before displaying


load_bar = Progressbar(tab_1, orient=HORIZONTAL,  #CAN BE HORI __ or VERTI |
                       length= 300)
load_bar.pack(pady=110)  #the bar var must be packed separately or else the object bcomes unsubscriptiptable

value = StringVar()  #allows you update the var with text
loaded_percent = Label(tab_1,
                       textvariable= value)  #text variable allows you to modify the label with some text
loaded_percent.pack(pady=1)

load_btn = Button(tab_1, command=load_func, text='Download').pack()


#Key Events
#we use the .bind("<Keyevent>", callbackFunction)
#When the window, widget is selected, this mthd listens for the Key event

def EventFunc(event):  #The event parameter must be declared for an event function
    key_label.config(text=event.keysym)
    print("'"+event.keysym+"' " + 'key pressed')  # .keysym means keysymbol(character)

window.bind("<Key>", EventFunc)  # "<key>" listens for any keyevent (letters)
#"<event>"can also be set to individual letters(e.g J,Y, m, o)

key_label = Label(window, font=('Helvetical', 20),width=10, height=1, relief=RAISED, borderwidth=1)
key_label.pack()     #must be packed seperately lest cannot acces config

#for some reason the code ^^ only works you bind the window

#Mouse Events
#We use the .bind("<keyEvent">, callbackFunc)
#To get mouse coords, we use event.x and event.y

def EventFunc_2(event):    #The event parametr must be dclared for an event func
    print("You clicked a mouse button, I don't know which")

tab_1.bind("<Button-1>", EventFunc_2)    #Button-1 is the right mouse button
tab_1.bind("<Button-2>", EventFunc_2)    #Button-2 is the middle mouse button
tab_1.bind("<Button-3>", EventFunc_2)    #Button-3 is the left mouse button
tab_1.bind("<ButtonRelease>",)    #Listens for mouse releases
tab_1.bind("<Enter>",)    #Listens for when you enter the window/ widget
tab_1.bind("<Leave>",)    #Listens for when you leave the window/ widget
tab_1.bind("<Motion>",)    #Listens for mouse coords when moving


#   Tab 2
#Python canvas (Used to create graphic objects)
canvas = Canvas(tab_2, height=450, width=450)

#Arc
canvas.create_arc(0, 0, 450, 450,   #450, 450 specifies the space which the arc will cover(x,y)
                  style=PIESLICE,  #style=PIESLICE by default, can also be CHORD, ARC, defines the area within arc
                  start=0, width= 5,    #start=0 by default and specifies the angle the arc begins
                  extent= 359, fill='skyblue')  #extent=90 by default, defines the angle arc ends
#Line
canvas.create_line(0,0, 150, 150,           #  .create_line(from-x, from-y, to-x, to-y)
                   fill='black', width=4)  #fill= styles the color
canvas.create_line(300,150, 450, 0, fill='black', width=4)
canvas.create_line(0, 450, 150, 300, fill='black', width=4)
canvas.create_line(300, 300, 450, 450, fill='black', width=4)
#Rectangle
canvas.create_rectangle(150, 150, 300, 300, width=4,  # .create_rectangle(f-x, f-y, t-x, t-y)
                        fill='purple', outline='black') # outline= creates a border
#Polygon
canvas.create_polygon(150, 150, 225, 300, 300,150,  # .create_polygon(coords for all vertices, ...)
                      fill='yellow', outline='black', width=5)
#Circles/ Ovals
canvas.create_oval(180, 150, 270, 240,  #creates all round circles
                   fill='white', width= 2)
canvas.pack()



#Creating Draggable widgets

def click(event):
    label = event.widget  #records the active widget's events under a var
    label.startX = event.x  #Recording click values under an attribute
    label.startY = event.y  #creating label.start.. coords is very essential to create movement

def drag_motion(event):
    label = event.widget #redefining the active widget's events under a var
    X = label.winfo_x() - label.startX + event.x #label.winfo_x() gets the widgets current position relative to the window
    Y = label.winfo_y() - label.startY + event.y #label.winfo_y() gets the widgets current position relative to the window
    label.place(x=X, y=Y)
    print("This is the starting x coord ", (label.startX))
    print("this is the current x coord ", (event.x))
    print("This is the winfo_x() coord ", (label.winfo_y()))
    #Note that the widets current location differs from that of the mouse(if you don't drag from the same point)

drag_widget = Label(tab_3, width=20, height=10, bg='red')
drag_widget.place(x=0, y=0)  #Must be packed seperately lest drag_widget canot acces bind

drag_widget.bind("<Button-1>", click)   #listens for a click on the widget
drag_widget.bind("<B1-Motion>", drag_motion)  #listens for when you click and move the widget

drag_widget_2 = Label(tab_3, width=20, height=10, bg='blue')
drag_widget_2.place(x=150, y=150)

drag_widget_2.bind("<Button-1>", click)
drag_widget_2.bind("<B1-Motion>", drag_motion)


#2D Animations in python

C_WIDTH = 500  #Declare canvas width constant(a value we don't plan to change)
C_HEIGHT = 500 #Declare canvas length constant
dx = 5
dy = 3

canvas_2 = Canvas(tab_4, width=C_WIDTH, height=C_HEIGHT, relief=RAISED, bd=3)  #declare canvas

ball_image = PhotoImage(file='download.png')
ball = canvas_2.create_image(0,0, image= ball_image, anchor=NW)  #Using the canvas to create an image

canvas_2.pack()

image_width = ball_image.width()   #PhotoImage.width() | gets the width
image_height = ball_image.height()   #PhotoImage.height() | gets the height

while True:  #until the program's shut down
    image_coords = canvas_2.coords(ball)   #master.coords(widget) returns a list with the coords
    print()
    canvas_2.move(ball, dx, dy)  # master.move(widget, dx, dy) moves the widget by given distances
    time.sleep(0.01)
    canvas_2.update()        #must update and clear canvas after every interation to create effect
    window.update()

    #### the if statements must be defined before the .move for prefrence reasons


window.mainloop()