from tkinter import *

My_window = Tk()


#Creating tabs
#we use the Notebook mthd from tkk
from tkinter import ttk
notebook = ttk.Notebook(My_window)  #.Notebook => manages a collection of windows and frames

tab_1 = Frame(notebook)   #defining tab 1
tab_2 = Frame(notebook)   #deinin tab 2
notebook.add(tab_1, text='TAB 1')  #adding the tabs to the Notebook   # .add(master,option)
notebook.add(tab_2, text='TAB 2')
notebook.pack(expand=True,      #causes the widget to expand to fill any space not used
          fill=BOTH)  #fill= can be set to 'x', 'y', 'both'  #and it fills the space on x/y axises
  #notice we pack the Notebook last


#Listbox
#It can function like a list and a checkbutton

def listbox_add_func():
    new_item = listbox_entry.get()
    num_of_items = listbox.size()  # .size() returns the number of items
    listbox.insert(num_of_items, new_item)
    listbox.config(height=listbox.size())  #readjusting the size after new value is added
def listbox_delete_func():
    # .currentselection() mthd harnesses the indexes of the selected values
    for item in reversed(listbox.currentselection()): #reverse() starts counting indexes from the last item
        #reverse() so that we delete after every loop with indexes automaticaly shifting
        listbox.delete(item)  #Notice delete() can also take specific indexes
def listbox_submit_func():
    listbox_items = []   #declaring a var to hold looped selected itmes
    for index in listbox.curselection():
         listbox_items.append(listbox.get(index))  #.get(index) gets the item at that index
    print('You play:')
    #looping through our slected listbox items
    for item in listbox_items:
        print(item+',')

listbox = Listbox(tab_1,
                  # variable= is not needed, we can use the .currentselection() thd instead
                  font=('cosmic-sans', 20),
                  selectmode=MULTIPLE )  #selectmode=MULTIPLE enables the user to choose multiple items
listbox.insert(0, 'Basketball')    # .insert(index, value)  is used to add values to the listbox
listbox.insert(1, 'Soccer')
listbox.insert(2, 'Volleyball')
listbox.insert(3, 'Pingball')
listbox.insert(4, 'Tennis')
listbox.config(height=listbox.size()) #styling the height according to the number of listbox items
# .size() mthd specifies the number of added listbox items
listbox.pack(anchor=W)

listbox_entry = Entry(tab_1, font=('cosmic-sans', 15), fg='grey')
listbox_entry.insert(0, 'Add another sports')
listbox_entry.pack(side='left')
listbox_submit_btn = Button(tab_1, text='Submit', font=('cosmic-sans', 10), command=listbox_submit_func)
listbox_submit_btn.pack(side='left')
listbox_add_btn = Button(tab_1, text='Add', font=('cosmic-sans', 10), command=listbox_add_func)
listbox_add_btn.pack(side='left')
listbox_delete_btn = Button(tab_1, text='Delete', font=('cosmic-sans', 10), command=listbox_delete_func)
listbox_delete_btn.pack(side='left')


#Messageboxes  using the messagebox func
# messagebox.type(title= , message=, [icon= ])
from tkinter import messagebox    #importing messagebox cz its a sub module

def message_func():
    while 1:          #This is a trick many programs/viruses use
        messagebox.showwarning(title='Message warning', message='WARNING ')  #used to alert warning
    #other type of messageboxes;
    #messagebox.showinfo()   // used to alert info
    #messagebox.showerror()   //used to alert an error

message_btn = Button(tab_1, text='MESSAGE BTN', relief=RAISED, fg='orange',
                     command=message_func, font=('comic-sans', 10), bd=3)
message_btn.pack()

def message_ask_func():
    if messagebox.askokcancel(title='Message ask', message='Run program?', icon='question'):   #returns True/False
        print('You ran program *_^')   #runs this code if user clicks ok
    else:
        print('You canceled program );')
    #Others include;
    #messagebox.askretrycancel()  ///returns True or False
    #messagebox.askyesno()     ///returns True or False
    #messagebox.askquestion()     ///returns 'yes' or 'no'
    #messagebox.askyesnocancel()     ///returns True or False or None
#Also you can set the icon to 'error', 'info' or eve 'warning'
message_ask_btn = Button(tab_1, text='MESSAGE ASK BTN', relief=RAISED, fg='skyblue',
                     command=message_ask_func, font=('comic-sans', 10), bd=3)
message_ask_btn.pack()


#Colorchooser
from tkinter import colorchooser
def colorchooser_func():
    color_tuple = colorchooser.askcolor() #this opens a color chooser on the window
    print('Choosen color: ',color_tuple)   #this returns a tuple of a the choosen color in rgb and hexadecimal
    tab_1.config(background=color_tuple[1])
color_btn = Button(tab_1, text='Select BG Color', command=colorchooser_func, fg='white',
                   bg='#6a4ef3' ,font=('cosmic-sans', 10), relief=RAISED, bd=4)
color_btn.pack()


#Opening a file using filedialog
from tkinter import filedialog
def select_file_func():
    file_path = filedialog.askopenfilename( #this mthd aids the user open a file and then stores the path
                    initialdir='C:\\Users\\ATZ COMPUTERS\\OneDrive\\Desktop',   #specifies a default dir to select file
                     title='Select a file to open',   #adds a title to our file dialog
                      filetypes=(('text files', '*.txt'),  #filetypes('file type name', 'file type ext')
                                 ('all files', '*.*')))  #we use * infront the exts bcz we are opening a file

    print('This text file is from:  ',file_path)
    print()
    file_content = open(file_path, 'r') #this could also be written as // with open('dst', "mode") as file_content
    # the mode above is 'rt' (read text) by default and 'rb' reads binary

    print(file_content.read())   #prints the content of the text file
    file_content.close()    #closes the file automaticaly when we have gotten wht's needed

select_file_btn = Button(tab_1, text='Select file', fg='grey', font=('Ink free', 10),
                         command=select_file_func)
select_file_btn.pack(side='bottom')

#Menu Bar
#There are a few steps to creating a menu bar and its menus
def dropdown_1():
    print('You clicked dropdown 1')
def dropdown_2():
    print('You clicked dropdown 2')

Our_menubar = Menu(My_window) #stp1 define the menu bar
My_window.config(menu=Our_menubar) #stp2 set the window's menu bar to our menu bar

menu_1 = Menu(Our_menubar,  #stp3 define a menu and asign it to our menu bar
              tearoff=0,   #Get rid of tear off line
              font=('MV Boli', 10))  #styledropdown items
Our_menubar.add_cascade(menu=menu_1, label='Menu 1', ) #stp4 add our menu to our menu bar
menu_1.add_command(label='Dropdown 1', command=dropdown_1)  #stp5 add a dropdown item
menu_1.add_separator()    # faint line that seperates dropdown items(optional)
menu_1.add_command(label='Dropdown 2', command=dropdown_2)

#Frames
#They are containers that hold other widgets together
my_frame = Frame(tab_1, relief='sunken', bd=3)     #Create the frame
my_frame.pack(side=BOTTOM)
Button(my_frame,        #set the master to the frame
       text='W').pack(side=TOP)
Button(my_frame, text='A').pack(side=LEFT)
Button(my_frame, text='S').pack(side=LEFT)
Button(my_frame, text='D').pack(side=LEFT)

#Top level windows
#it is a window that opens due to another window
def new_window_func():
    new_window = Toplevel()  #top level creates a new window on an old window
    new_window.mainloop()
    Label(new_window, text='Welcome to my new window',
          font=('MV Bolir', 20)).pack()    #adding some text
    My_window.destroy()   #the .destroy() mthd deletes the old window
Button(tab_1, command=new_window_func, text='New Window').pack(side=BOTTOM)

#The python grid geometry manager
#similar to that in bootstrap  // row => horizontal, column => vertical
#the default nuber of rows and cols is 1 and whe you start adding them we start counting from 0
#we access the grid manager using the .grid(row= , column= , [columnspan= , rowspan= ]) in the place of .pack()/ .place()
Label(tab_2, text='Log In', font=('Sans Serrif', 25)).grid(row=0, column=0, columnspan=2)
#columnspan= merges the value assigned of columns together
Label(tab_2, text='Firstname', font=('Comic Sans', 20)).grid(row=1, column=0)
Entry(tab_2, font=('MV Boli', 30), width=15).grid(row=1, column=1)
Label(tab_2, text='Lastname', font=('Comic Sans', 20)).grid(row=2, column=0)
Entry(tab_2, font=('MV Boli', 30), width=15).grid(row=2, column=1)



My_window.mainloop() #place window on computer screen, listen for events









#Text widget
Text_editor = Tk()
Text_editor.title('My Text Editor')


def text_editor_save():

    #Saving files using file dialog
    content = text_area.get('1.0', END)   # '1.0' is interpreted as the first line
    text_file_path = filedialog.asksaveasfilename(   #this mthd opens a file dialog used to save files
        defaultextension='.txt',  #defining a default extension for the text file
        filetypes=(('text files', ".txt"),   #adding optional file types
                   ('HTML', ".html"),
                   ('all files', ".*"))    #Notice no * infront of exts bcz we are rather saving a file
    )   #this mthd returns a file path, mode etc the mode is determined by the specified filetypes
    #the value filedialog.asksaveasfile() returns can be used to write a file directly

    text_file_path.write(content)   #writting the content form our editor into an actual file
    text_file_path.close    #closing the file automatically after we're done

    if text_file_path is None:    #this is so if we cancel our program doesn't return errors
        return      #returns nothing
    print(text_file_path)

def Open_new_file():
    file_path = filedialog.askopenfilename(
        initialdir='C:\\Users\\ATZ COMPUTERS\\OneDrive\\Desktop',
        title='Select a file to open',
        filetypes=(('text files', '*.txt'),  # filetypes('file type name', 'file type ext')
                   ('all files', '*.*')))  # we use * infront the exts bcz we are opening a file

    print('This text file is from:  ', file_path)
    print()
    file_content = open(file_path, 'r')  # this could also be written as // with open('dst', "mode") as file_content:
    # the mode above is 'rt' (read text) by default and 'rb' reads binary

    text_area.delete(1.0, END)   #deletes any existing written text
    text_area.insert(1.0, file_content)   #displays opened text in our editor
    file_content.close()


#Creating a menu bar
text_editor_menubar = Menu(Text_editor)    #define menubar
Text_editor.config(menu=text_editor_menubar)     #set window's menu bar to our menu bar

file_menu = Menu(text_editor_menubar,    #define menu
                 font=('MV Boli', 15),tearoff=0 ,
                 activebackground='#f4fffe', activeforeground='grey')
text_editor_menubar.add_cascade(menu=file_menu ,label='File')   #add menu to our menu bar
file_menu.add_command(label='Save as', command=text_editor_save)     #add dropdown item
file_menu.add_separator()   #add separator
file_menu.add_command(label='Open', command=Open_new_file)
#Notice we don't pack menubars and menus

text_area = Text(Text_editor,     #creating text area
                 bg='light yellow',
                 padx=5,
                 pady=5,
                 height=10,  #height => number of characters high
                 width=30,   #width => number of characters wide
                 font=('Ink free',30))
text_area.insert(1.0, 'Write something ')
text_area.pack()


Text_editor.mainloop()










