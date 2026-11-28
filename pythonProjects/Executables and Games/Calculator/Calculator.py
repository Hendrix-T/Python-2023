#Calculator code
from tkinter import *


window = Tk()
window.title("Calculator")
window.geometry("360x500")


#Define functions
def button_press(num):
    global equation_text   #converting to a global var

    equation_text = equation_text + str(num)  #adding button value to equation

    equation_label.set(equation_text)  #set equation text to display in label

    backspace_entry.delete(0, END)
    backspace_entry.insert(0, equation_text)  #update backspace entry

def equal_to():
    global equation_text   #accesing global var

    try:
        answer = str(eval(equation_text))  #eval(expression) evaluates a proper expression and returns the answer

        equation_label.set(answer)  #set answer to display answer

        equation_text = answer  #renew equation text to our answer

        backspace_entry.delete(0, END)
        backspace_entry.insert(0, equation_text)  # update backspace entry

    except ZeroDivisionError:
        equation_label.set('Arithmetic Error')

        equation_text = ""  #renew equation text

        backspace_entry.delete(0, END)
        backspace_entry.insert(0, equation_text)  # update backspace entry
    except SyntaxError:
        equation_label.set('Syntax Error')

        equation_text = ""  #renew equation text

        backspace_entry.delete(0, END)
        backspace_entry.insert(0, equation_text)  # update backspace entry

def all_clear():
    global equation_text

    equation_label.set("")

    equation_text = "" #renew equation text

    backspace_entry.delete(0, END)
    backspace_entry.insert(0, equation_text)  # update backspace entry


def backspace():
    global equation_text

    backspace_entry.delete(len(backspace_entry.get()) - 1, END)  #delete last character in entry
    backspaced_entry_val = backspace_entry.get()  #define new entry under a var

    equation_text = str(backspaced_entry_val)  #renew equation text into entry

    equation_label.set(equation_text)

#Create calculator frame
calc_frame = Frame(window, bg='black')
calc_frame.pack()

#Creat text Label
equation_text = ""

equation_label = StringVar()

label = Label(calc_frame, textvariable=equation_label, bg='white', font=('consolas', 20),
              width=24, height=2)
label.grid(row=0, column=0, columnspan=4)


#Create buttons
#Instead of clreating a function for each button, use lambda: to call thesame function for each btn
buttonAC = Button(calc_frame, text='AC', height=4, width=9, font=35, bg='#7E99EE', fg='white'
                  , command= all_clear)
buttonAC.grid(row=1, column=0)

backspace = Button(calc_frame, text='Backspace', height=4, width=19, font=35, bg='#7E99EE', fg='white'
                   , command= backspace)
backspace.grid(row=1, column=1, columnspan=2)
#Create text entry specificaly or backspacing(do not pack it)
backspace_entry = Entry(window)
backspace_entry.insert(0,equation_text)
backspace_entry.pack()

button_multiply = Button(calc_frame, text="*", height=4, width=9, font=35, bg='#7E99EE', fg='white'
                         , command= lambda: button_press('*'))
button_multiply.grid(row=1, column=3)

button7 = Button(calc_frame, text=7, height=4, width=9, font=35, bg='#F1FAF9', command= lambda: button_press(7))
button7.grid(row=2, column=0)

button8 = Button(calc_frame, text=8, height=4, width=9, font=35,  bg='#F1FAF9', command= lambda: button_press(8))
button8.grid(row=2, column=1)

button9 = Button(calc_frame, text=9, height=4, width=9, font=35,  bg='#F1FAF9', command= lambda: button_press(9))
button9.grid(row=2, column=2)

button_plus = Button(calc_frame, text="+", height=4, width=9, font=35, bg='#7E99EE', fg='white'
                     , command= lambda: button_press('+'))
button_plus.grid(row=2, column=3)

button4 = Button(calc_frame, text=4, height=4, width=9, font=35,  bg='#F1FAF9', command= lambda: button_press(4))
button4.grid(row=3, column=0)

button5 = Button(calc_frame, text=5, height=4, width=9, font=35, bg='#F1FAF9', command= lambda: button_press(5))
button5.grid(row=3, column=1)

button6 = Button(calc_frame, text=6, height=4, width=9, font=35, bg='#F1FAF9', command= lambda: button_press(6))
button6.grid(row=3, column=2)

button_minus = Button(calc_frame, text="-", height=4, width=9, font=35, bg='#7E99EE', fg='white'
, command = lambda: button_press('-'))
button_minus.grid(row=3, column=3)

button1 = Button(calc_frame, text=1, height=4, width=9, font=35, bg='#F1FAF9', command= lambda: button_press(1))
button1.grid(row=4, column=0)

button2 = Button(calc_frame, text=2, height=4, width=9, font=35, bg='#F1FAF9', command= lambda: button_press(2))
button2.grid(row=4, column=1)

button3 = Button(calc_frame, text=3, height=4, width=9, font=35, bg='#F1FAF9', command= lambda: button_press(3))
button3.grid(row=4, column=2)

button_divide = Button(calc_frame, text="/", height=4, width=9, font=35, bg='#7E99EE', fg='white'
                       , command= lambda: button_press('/'))
button_divide.grid(row=4, column=3)

button_percent = Button(calc_frame, text="%", height=4, width=9, font=35, bg='#7E99EE', fg='white'
                        , command= lambda: button_press('%'))
button_percent.grid(row=5, column=0)

button0 = Button(calc_frame, text=0, height=4, width=9, font=35, bg='#F1FAF9', command= lambda: button_press(0))
button0.grid(row=5, column=1)

button_decimal = Button(calc_frame, text=".", height=4, width=9, font=35, bg='#7E99EE', fg='white'
                        , command= lambda: button_press('.'))
button_decimal.grid(row=5, column=2)

button_equal = Button(calc_frame, text="=", height=4, width=9, font=35, bg='#F9F7FA', command= equal_to)
button_equal.grid(row=5, column=3)


window.mainloop()