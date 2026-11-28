from tkinter import *

# Widget => a GUI elements like; labels, buttons, textboxes, labels, images
# Window => a container that holds widgets
# Label => an area widget that holds text and/or photo images

#Creating a Window
My_window = Tk() #instantiate an instance of a window
#My_window.geometry("450x450")  // Using .geometry('XxY') to resize our window
My_window.title("My Gui")  #Titling our window
#Creating a window icon using window.iconphoto()
# .iconphoto( True, image in var)
icon = PhotoImage(file='my_GUI_icon.png')  #converting our pic into a photo image
My_window.iconphoto(True,icon)

My_window.config(background="#f7dcdc")     #setting a bckg color to our window

# Widgets

#Creating a label
# Label(master, options)
# Label() options include; text='', font=('-family', -size, 'style'), bg='color', fg(foreground)='color', relief= , bd= , padx= , pady=, image= , compound=
label_image = PhotoImage(file='my_GUI_image.png')
label = Label(My_window, text="My first GUI",
              font=("Comic sans", 20),       #styling a font
              fg='black',                     #styling text color
              bg='#c0f8ea',                   #styling label background
              padx=20,                        #styling padding on the x-axis
              pady=10,                        #styling padding on the y-axis
              relief=RAISED,                  #Adding a border. We could also use SUNKEN
              bd=2,                           #styling borderwidth
              image= label_image,             #Adding an image and image optn only takes images in vars
              compound='bottom')   #compund is mandatory with more objects in a label and it allocates the next item )
# .pack() => aligns the widget to the center, .place(x= ,y=) gives specific coordiantes
label.pack()


#Creating Buttons using Button()
# Button(master, options)
click_count = 0
def on_click():
    global click_count   #listing count as a global var
    click_count +=1
    print("A button has been clicked ",click_count," times")
button = Button(My_window,
                text="click me!",           #adding text
                command=on_click,           #command= callback(func without ()) assigns a func to the btn
                font=("Comic Sans",30),     #styling the text font
                fg="black",                 #styling the foreground
                bg="#c0f8ea",                 #styling background
                activeforeground="#00FF00", #activeforeground='' defines the foreground when the btn is active
                activebackground="black",   #activebackground='' defines the background when the btn is active
                state=ACTIVE,               #state= is normally set to ACTIVE but can also be ste to DISABLED
                compound='bottom')
button.pack()    #Display btn


#Entry widget
text_entry = Entry(My_window,
                   fg='grey',
                   font=("Comic-sans", 20))
text_entry.insert(0,'Enter your name')     #Adding a place holder to our entery box
text_entry.pack(side='left')    #Display entry
#Delete Button
def delete_func():     #Creating a function that deletes the whole entry
    entry_val = text_entry.get()
    text_entry.delete(len(entry_val) - 1, END)  #the .delete() takes a start and a stop index
text_delete_btn = Button(My_window,
                            command=delete_func,     #passing a callback
                            text='Delete',
                            bg='grey',
                            fg='black',
                            font=('Comic-sans', 20))

text_delete_btn.pack(side='left')    #Display btn
#Submit Button
def text_submit_func():
    entry_val = text_entry.get()
    print('Hey there ',entry_val,'!')
    text_entry.config(state=DISABLED)     #the .config() mthd is used to add new options
text_submit_btn = Button(My_window,
                         command=text_submit_func,
                         text='Submit',
                         font=('comic-sans', 20),
                         activebackground='grey',
                         activeforeground='black')
text_submit_btn.pack(side='left')    #Display btn


#CheckbButtons
check_btn_var = BooleanVar()   #Defining a var to store the checkbtn values
#the ---Var() func indicates the type of value stored(i.e StringVar(), IntVar() etc)
def check_btn_func():
    check_btn_val = check_btn_var.get()
    if check_btn_val == True:
        print('You agreed to our terms')
    else:
        print('You declined our terms')
check_btn = Checkbutton(My_window,
                        text='Do you agree to our terms?',
                        font=('comic-sans', 15),
                        background='#f7dcdc',
                        foreground='skyblue',
                        variable=check_btn_var,  # asigning a var that stores the on and off values #Essential
                        onvalue=True,  # By default onvalue= 1
                        offvalue=False, # By default offvalue= 0
                        command=check_btn_func)
check_btn.pack()

#Radio Buttons
carriers = ['Sports', 'Engineering', 'Music', 'Animation production']
radio_btns_var = IntVar()
def radion_btn_func():
    radio_btn_choice = radio_btns_var.get()
    if radio_btn_choice == 0:
        print('You love Sports')
    elif radio_btn_choice == 1:
            print('You love Engineering')
    elif radio_btn_choice == 2:
            print('You love Music')
    elif radio_btn_choice == 3:
            print('You love Animatrion production')
for carrier in range(len(carriers)):
    radio_btn = Radiobutton(My_window,
                            text=carriers[carrier],
                            variable= radio_btns_var,  #assignig the radio btns to a var groups them together #Essential
                            value = carrier, #this assigns each radio btn a value wc is stored in the var #Essential
                            bg = '#f7dcdc',
                            fg= 'black',
                            activebackground='#f7dcdc',
                            font=('cosmic-sans, 15'),
                            command=radion_btn_func
                            #width=                 #styles the width but disbales anchor
                            # indicatoron= 0 //removes the cricles of the radio btns
                            )
    radio_btn.pack(anchor=W) #anchor= uses cardinal points and it aligns the items in block indentation

#Scales
scale = Scale(My_window,
              #the scale value can acces the .get() mthd so we don't need a var
              from_=100,         #gives the scale a top value
              to=0,              #gives the scale a bottom value
              length=1000,       #specifies the length of the bar
              orient=HORIZONTAL, #specifies the orientation
              tickinterval=10,   #adds numeric intervals for each value
              resolution=1,       #specifies the flexibility of the scroll
              troughcolor='skyblue',   #styles the bg color of the bar
              font=('cosmic-sans', 10)
              # showvalue= 0     #will hide the current pop up value when scrolling
              )
scale.set((scale['from']-scale['to'])/2 + scale['to'])    #sets the scroll of the scale to a default value
#the formula above sets the scroll to the mid-value by default  #notice its 'from' and not 'from_'
scale.pack()
def scale_btn_func():
    print('Your scale value is ',scale.get())
scale_btn = Button(My_window,
                   command=scale_btn_func, text='Submit value',font=('Comic Sans', 10))
scale_btn.pack()

My_window.mainloop()


