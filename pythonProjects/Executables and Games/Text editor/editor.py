import os
from tkinter import *
from tkinter import filedialog, colorchooser, font
from tkinter.messagebox import *
from tkinter.filedialog import *

#Define functions
def change_color():
    color = colorchooser.askcolor(title='Pick a color')
    print(color)
    text_area.config(fg=color[1])
def change_font(*args):  #(*args) becuase not all widgets assigned pass in arguments
    text_area.config(font=(font_name.get(), font_size_SB.get()))
    #notice for font unlike size we use the value stored in var because the optionmenu stores no values
    #for size use the direct value gotten from the spinbox
def copy():
    text_area.event_generate("<<Copy>>")  #Copies anything to the clipboard
def cut():
    text_area.event_generate("<<Cut>>")  #Cuts hilighted text to the clipboard
def paste():
    text_area.event_generate("<<Paste>>")  #Pastes text copied to the clipboard
def new():
    window.title("Untitled")
    text_area.delete(1.0, END)
    pass
def exit():
    window.destroy()  #To close window
def text_editor_save():

    #Saving files using file dialog
    content = text_area.get('0.0', END)   # '1.0' is interpreted as the first line
    text_file_path = filedialog.asksaveasfilename(   #this mthd opens a file dialog used to save files
        initialfile='untitled.txt',
        defaultextension='.txt',  #defining a default extension for the text file
        filetypes=(('text files', ".txt"),   #adding optional file types
                   ('HTML', ".html"),
                   ('all files', ".*"))    #Notice no * infront of exts bcz we are rather saving a file
    )   #this mthd returns a file path & mode etc the mode is determined by the specified filetypes
    #the value filedialog.asksaveasfile() returns can be used to write a file directly

    if text_file_path is None:    #this is so if we cancel our program doesn't return errors
        return      #returns nothing
    else:
        try:
            text_file_path.write(content)  # writting the content form our editor into an actual file
        except AttributeError:
            showerror("Something went wrong", "Sorry couldn't save file")  #messagebox.showerror(title, message)
        finally:
            try:
                print(text_file_path)
                text_file_path.close  # closing the file automatically after we're done
            except Exception:
                return

def Open_new_file():
    file_path = filedialog.askopenfilename(defaultextension=".txt",
        initialdir='C:\\Users\\ATZ COMPUTERS\\OneDrive\\Documents',
        title='Select a file to open',
        filetypes=[('text files', '*.txt'),  # filetypes('file type name', 'file type ext')
                   ('all files', '*.*')])  # we use * infront the exts bcz we are opening a file

    try:
        file_content = open(file_path,
                            'r')  # this could also be written as // with open('dst', "mode") as file_content:
        # the mode above is 'rt' (read text) by default, 'rb' reads binary

        text_area.delete(0.0, END)  # deletes any existing written text
        text_area.insert(0.0, file_content)  # displays opened text in our editor
    except Exception:
        showerror("Something went wrong", "Sorry couldn't open file")
    finally:
        try:
            file_content.close  # closing the file automatically after we're done
        except Exception:
            return




window = Tk()
window.title('Word Pad')
window.config(bg='white')


#centralize the window
w_height = 500
w_width = 700
screen_width = window.winfo_screenwidth()  #obtain width of screen
screen_height = window.winfo_screenheight()  #obtain height of screen

x = int((screen_width / 2) - (w_width / 2))  #how much we need to move our window on x-axis
y = int((screen_height / 2) - (w_height / 2))  #how much we need to move our window on y-axis#
print(x, y, screen_width, screen_height, w_height, w_width)

window.geometry("{}x{}+{}+{}".format(w_width, w_height, x, y)) #Defining window size




#Creating a menu bar
text_editor_menubar = Menu(window, font=('MV Boli',25))#define menubar
window.config(menu=text_editor_menubar)     #set window's menu bar to our menu bar

file_menu = Menu(text_editor_menubar,    #define menu
                 font=('MV Boli',15),tearoff=0 ,
                 activebackground='#f4fffe', activeforeground='grey')
text_editor_menubar.add_cascade(menu=file_menu ,label='File')   #add menu to our menu bar
file_menu.add_command(label='Save as', command=text_editor_save)     #add dropdown item
file_menu.add_command(label='New', command=new)
file_menu.add_command(label='Open', command=Open_new_file)
file_menu.add_separator()   #add separator
file_menu.add_command(label='Exit', command=exit)  #add separator

edit_menu = Menu(text_editor_menubar, tearoff=0)
text_editor_menubar.add_cascade(menu=edit_menu, label='Edit')
edit_menu.add_command(label='Copy', command=copy)
edit_menu.add_command(label='Cut', command=cut)
edit_menu.add_command(label='Paste', command=paste)
#Notice we don't pack menubar and menu




font_name = StringVar(window)  #Create font name string holder
font_name.set('MV Boli')  #define a default font name
font_size = StringVar(window)
font_size.set(25)


#Create formatting frame
frame = Frame(window, bg='white')
frame.grid()  #using .grid() makes sure it covers the full width od the window

#Color btn
color_btn = Button(frame, text='Color', font=('Sans serrif', 12),bg='white', fg='skyblue',
                   padx=5 ,command=change_color)
color_btn.grid(row=0, column=0)

#font chooser Option menu
font_OM = OptionMenu(frame, font_name, *font.families(), command=change_font)  #OptionMenu(master, var, options)
font_OM.grid(row=0, column=1)
#OptionMenu strored the selected option in the var #  *font.families() is a function that returns all font families

#font size spinbox
font_size_SB = Spinbox(frame, from_=1, to= 50, textvariable=font_size,
                       font=8, command=change_font)
#SpinBox(master, from_= startnum, to= endnum) #SpinBox passes the font size as an argument to the function
font_size_SB.grid(row=0, column=2)

text_area = Text(window,     #creating text area
                 bg='light yellow',
                 padx=5,
                 pady=5,
                  #height => number of characters high
                   #width => number of characters wide
                 font=(font_name.get(), font_size.get()))
text_area.insert(1.0, 'Write something ')

scroll_bar = Scrollbar(text_area) #creating a scroll bar for the text area

window.grid_rowconfigure(1, weight=1)#allow our text area to expand
window.grid_columnconfigure(0, weight=1)
text_area.grid(sticky=N + E + S + W)

scroll_bar.pack(side=RIGHT, fill=Y)  #configure scrollbar
text_area.config(yscrollcommand=scroll_bar.set)


window.mainloop()