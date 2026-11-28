import os
import shutil

file_location = "D:\\sTTUf\\PROGRAMS\\PycharmProjects\\pythonProject\\Test file"

if os.path.exists(file_location):
    print("The file exists")
    if os.path.isdir(file_location):   #checks if the path is a directory
        print("This is a folder")
    elif os.path.isfile(file_location):  #checks if the path leads to a file
        print("This is a file")
print()

#Opening files  #Does not require the os module
# with open("file_path","mode") as file:       #This opens a file once and closes when the code has been ran
# the 'w' mode writes a new file, 'r' mode reads a file, 'a' mode for adds new text to a stored file
file_text = "Hello there!\nThis the first text\nWritten in the 'w' mode\n"  #the \n writes on a new line
add_text = "This is an added text ):"
with open('my_text.txt', 'w') as file:  #the 'w' mode indicates that we are writting a new file
     file.write(file_text)        #file.write writes text in our text file
     file.write(add_text)
with open('my_text.txt') as file: #the default mode is the 'r' mode which indicates we are reading a file
    print(file.read())    #file.read reads the text content of our text file

#Moving and deleting files using the os and shutil module
#We use the os.replace(src, dst) function to move
#We use the os.remove(path) => delete a file, the os.rmdir(path) => delete an empty folder
#We use the shutil.rmtree(path) => delete a folder
file_path = 'file.txt'

try:
    os.replace(file_path, 'C:\\Users\\ATZ COMPUTERS\\OneDrive\\Desktop\\file_moved.txt.txt') #moves the file to desktop
    os.remove(file_path) #to delete file from desktop
except FileNotFoundError:
    print()
    print("Sorry, this file doesn't exist")
except PermissionError:    #this code runs if we try to delete a folder with the .remove() function
    print("Sorry, you have no permission to delete empty directories with that function")
except OSError:    #this code runs if we try to delete a tree with the .rmdir() function
    print("Sorry, you cannot delete a folder that contains files using that funtion")
else:
    print(file_path + "was moved to desktop and then deleted")

#Copying files using the shutil module
#there are three functions we can use which each take (src, dst)
# .copyfile() => copies content, copy() => copyfile() + permission mode, copy2() => copy() + copies meta data

shutil.copyfile('my_text.txt', 'C:\\Users\\ATZ COMPUTERS\\OneDrive\\Desktop\\my_text_copy.txt')
print()
#Modular Programming      | help("modules") will display all default modules
#Modules are files containg python code
#we import modules by using their names or giving them nick names
#We could borrow functions from our module usings their names or using a * to borrow all the code

import my_module as mm  #impoting the module as a shorter name
mm.greeting()

from my_module import greeting, goodbye    #borrowing the greeting and goodbye functions from our module
goodbye()
greeting()

#Using classes from a module
from my_module import Cars

car_1 =  Cars("BMW", "blue")
wheels = str(car_1.car_wheels)   #class variables don't need parameters before their are called
print()
print("All cars have "+ wheels +" wheels")
print(car_1.name)      #calling an object value
print(car_1.color)

car_1.funtion()    #calling a class method

#Inheritance
#For a child class to inherit from a parent class >>>
class Parent:    #Declaring the parent class
    genes = "I have genes"

    def __init__(self,parent):  #Parent init constructor
        self.parent = parent
    def alive(self):
        print("I am alive")
        print("I live for Christ")

class Child(Parent):      #Declaring the child class and passing the parent class within the braces
    #Now this class inerits the properties from Parent class
    #But in order to use the __innit__ constructor of the parent we use a method super()
    def parents_init(self,parent):      #applying the object values of the parent constructor
        super().__init__(self,parent)      #borrowing the object values of the parent's __init__

child = Child("Father")   #creating an object using the parent __init__ constructor
#Now the Child class can access the code in the Parent class
print()
print(child.parent)      #calling the object of parent __init__
print(child.genes)
child.alive()

#Method chaning
#Calling mltiple methods at once sequentialy
class Methods:
    def method_1(self):
        print()
        print("Hi! I am method 1")
        return self     #we retun self so that we don't need to call the class name when calling the method
    def method_2(self):
        print("Hi! I am method 2")
        return self

Methods().method_1().method_2()     #Method chaning, we call the class name once

#Abstract Methods and classes using the abc module
#An abstract method is a method that is declared but not implemented
#An abstract class is a class with abstract methods
#An abstract parent class prevents its child from having abstract methods
#All abstract methods in the parent class must be overrode in the child class
from abc import ABC, abstractmethod         # abc means abstract base class

class Living_organism:                      #declaring the abstract parent
    @abstractmethod       #this code specifies that the method below is abstract
    def feed(self):          #declaring abstract method
        pass
    @abstractmethod
    def reproduce(self):
        pass
class Aqua_animal:
    def feed(self):       # overridig the prnt mthd
        print("I am a fish")
        return self
    def reproduce(self):
        print("I reproduce through my mouth")
        return self

fish = Aqua_animal()
fish.feed().reproduce()

#Walrus operator or assignment expression  :=
#It is usd to assign a value to a variable within an expression
print(var := "I am a variable")

#Assigning functions to variables
#if we call a function without its braces(), it returns the address where its stored
def func():
    print("Hey! i'm Jay Jay")
jay = func   #we assigned the function to a var
print(func)    #returns the address of storage
jay()    #we can call the var as a func

#Higher order Functions
#The are functions that return functions or accept functions as arguments
def high_order_func(dividend):
    def just_func(divisor):
        return dividend / divisor
    return just_func              #notice that in the return statement we are not calling thus the absence of  ()

divide = high_order_func(10)   #Passing an argument for the higher function
print(divide(2))             #pASSING AN ARGUMENT FOR THER SMALLER FUNCTION and calling


#Lambda Functions (Functions written in one line)
#They are similar to arrow functions in JavaScript and are defined under vars
#  |funcName = lamda parameter: //code block  |    if the code block is a return statement, we just write it e.g
lambda_func = lambda x, y : x + y      #the code block is a return statement
print(lambda_func(100000000, 9863824647))    #calling the lambda_func with arguments
age_check = lambda age: "You are allowed!" if age >= 18 else "You're not allowed!"
print(age_check(12))
print()

#sort method and function
#.sort() method => sort out only lists and can takes 2 kwargs; key = , reverse =
#sorted() function => sort out other iterables like tuple and can takes 2 kwargs; key = , reverse =
list = ["B", "H", "A", "X"]
list.sort(reverse=True)  #sort the list in reverese chrono order
for i in list:
    print(i, end= " ")   #prints avery list_element in reverse chrono

tuple = ("A", "N", "F", "M", "Y")
sorted_tuple = sorted(tuple, reverse= True)      #sort the tuple in reverse chrono order
for i in sorted_tuple:
    print(i, end=" ")
print()

#Sorting rows by their columns using the .sort(key= kwarg)
#the key= kwarg is passed into sort to return the specififc index of the coloumn we want to sort by
list_rows = [("jACOB", 19, "A"),
             ("Angela", 21, "C")]
#sort by the 2nd cols
Age = lambda age: age[1]    #set to index 1 cz that is the index for the 2nd col
list_rows.sort(key=Age)
for i in list_rows:
    print(i)
print()

tuple_rows = (("Kela", 5, "A"),
              ("Martin", 4, "E"))
#sort reversely by the 3rd cols
Grade = lambda grades: grades[2]  #set to index 2 cz that's the index for the 3rd col
sorted_tuple_rows = sorted(tuple_rows, reverse=True)
for i in sorted_tuple_rows:
    print(i)




