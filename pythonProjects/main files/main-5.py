#map() => applies a function to each item in an iterable
#map(func_name, iterable) e.g market items
items_in_FcFa = [("Nike Sneakers", 10000),
                 ("Purple Hoody", 15000)]
def currency_converter(price):
    return (price[0], price[1] * 0.66)    #Note that [0] is not changed but is needed for the func
items_in_CDollars = list(map(currency_converter, items_in_FcFa)) #Note no () are used with the func name cz we aren't calling it
print(items_in_CDollars)

#filter() => creates an array of items from an iterable
#filter(func_name, itearble)
sport_players = (("James", "Basketball"),
                 ("Ronaldino", "Soccer"))
sport = lambda data: data[1] == "Basketball"    #the [0] index is not needed
basketball_buddies = list(filter(sport, sport_players))
print(basketball_buddies)

#reduce() => used to reduce the items in an iterable to one long cumulative value
#reduce(func_name, iterable) |It applies the function on the first two items and repeats for the other items
#The functools module is needed
from functools import reduce
greeting_letters = ("H", "O", "L", "L", "A", "!", " ", "Como estas?")
combine = lambda letter_1, letter_2: letter_1 + letter_2  #the function adds the first two values
greeting_word = reduce(combine, greeting_letters)
print(greeting_word)

#List comprehension
#shorter syntax to create lists and can mimic some lambda functions
#list_name = [expression for item in iterable [if condition] (optional)]    with only an if statement
#list_name= [expression (if-statement else-statement) for item in iterable]   with an if/else satement

#e.g creating a list of nums from 1-20
numbers = [i for i in range(1,20)]
print(numbers)
#Creating a list of students with passed scores in an exam
scores = [100, 30, 20, 60,10 ,90 ,78, 99, 44, 30, 24, 66, 55, 49]
passed = [i for i in scores if i >= 50]   #instead of using a loop or the filter func we can do this
passed_failed = ["Pass" if i >= 50 else "Fail" for i in scores]
print(passed)
print(passed_failed)

#Dictionary comprehensions
#name = {key expression: value expression  for (key,value) in dict.items()}
#name = {key expression: value expression  for (key,value) in dict.items()  (if condition)}  with an if-statement
#name = {key expression: value expression (if-statement else-statement) for (key,value) in dict.items()}   with an if/else
prices_in_FcFa = {"Nike sneakers": 10000,
                  "Sky blue Hoody": 15000}
prices_in_CDollars = {key: round(value * 0.0022) for (key,value) in prices_in_FcFa.items()} #.items() is necessary cz we dealing with a dict
print(prices_in_CDollars)

#Zip class function
# zip(iterable)  => used to group the columns of iterables into zip object e.g
list_1 = ["Password", "Username", "Adress"]
tuple_1 = ("Hendrix.77", "Hendrix T.", "ht770700@gmail.com")
zip_class = dict(zip(list_1, tuple_1))   #converting the zip object into a dict
for key, value in zip_class.items():         #.items() because we are now dealing with a dict
    print(key+": "+value)

#if __name__ == '__main__' => used to make a module flexible
#__name__ is a defaualt var set by python.
#It is set to '__main__' when we are running code from page
#When we are running code from an imported module, it is set to the name of the module
#When a module cannot run code on its on for some reasons, it runs it under the if __name__ == '__main__' statement

import my_module
print(my_module.__name__)
from functools import __name__
print(__name__)


#the Time Module
#Some important time.methods()
import time

#time.ctime(seconds)  //calculates the seconds given from the epoch time and converts into a date string
print(time.ctime(0) +". This is my EPOCH time")  #tthis date is referred to as the computer's epoch time(where it starts counting time from)
#time.time()   //returns the number of seconds passed since computer's epoch according to computer's time
print(str(time.time())+" number of seconds have passed since epoch")  # num of secs since epoch
#time.ctime(time.time())   /is one of many ways to calculate the present date
print(time.ctime(time.time())+" is the date of today")

#Calculating the present date using the .localtime() and strftime() mthds
#time.localtime() creates a time object containing everything concerning the present date based on localtime
#time.gmtime() creates a time object containing everything concerning the present date based on universal time
#strftime('format string', time_object) //they are various format strings for different aspects of the date
# "%B" => month, "%d" => day, "%Y" => year, "%H" => hour, "%S" => secs, "%M" => mins are some format strings for strftime()
print(time.strftime("%Y/%d/%B %H: %M: %S ", time.localtime()))

#Creating a time object using the .strptime() mthd
#(year, mon, mday, hour, min, sec, wday, yday, daylight savings time[dst]) //is the format for time components in a time object
# .strptime("time string", "format sting") => creates a time object by storing various time components using format strings
my_time_object = time.strptime("2023 01 November", "%Y %d %B")
print(my_time_object)   #prints time object with its various time components

#the time.asctime() and time.mktime()
#.asctime() => takes a time object or a tuple representation of one and coverts it into a date string
#a time tuple contains only numbers and follows the order for time components in a time object
time_tuple = (2007, 11, 1, 3, 0, 0, 0, 0, -1)
print(time.asctime(time_tuple))
#.mktime() => takes a time object or tuple representation of one and calculates the seconds passed since epoch
print(time.mktime(my_time_object)) #similar to time.time() only you can use any time object

#Multithreading with the threading module (mostly used for io bound programs)
import threading
import time
#This the act of dividing a program into smaller tasks which are handled by threads concurently
#With multi threading, each taks takes turns to use the cpu because of the GIL(Global Interpreter Lock)
#The MainThread handles every task in a program and is in some ocassions slow
# threading.active_count()   // returns the number of threads running
# threading.enumerate()   /returns the threads currently running
# time.perf_counter() [from time module]  //returns num of secs the MainThread uses to complete its tasks

def morning():
    time.sleep(5)       #the MainThread waits +5 secs b4 excuting
    print("Bonjour")
def afternoon():
    time.sleep(5)       # the MainThread waits +10 secs b4 excuting
    print("Bon apres-midi ")
def evening():
    time.sleep(5)       # the MainThread waits +15 secs b4 excuting
    print("Bonsoir")

#Creating new threads using the threading.Thread()
#threading.Thread(target= func_name, args=()) => assigns a function with/without args to a new thread
#.start() => initiats the given thread, .join() => czs the mainthread to wait for the given thread execute first
morning_thread = threading.Thread(target= morning, args=()) #assigning morning() to a new thread
morning_thread.start()     #initiates thread
afternoon_thread = threading.Thread(target= afternoon) #assigning afternoon() to a new thread
afternoon_thread.start()   #initiates thread
evening_thread = threading.Thread(target= evening) #assigning evening() to a new thread
evening_thread.start()   #initiates thread
print()
#normally all 3 functions are to take 15 secs in total to execute but bcz we assigned new threads the time will be less
#the functions mmay not be executed sequentualy cz multiple threads now execute the code
print("There are "+str(threading.active_count())+" threads running")
print(threading.enumerate())
mainThread_timer = time.perf_counter()
print("The MainThread took ",str(mainThread_timer)," secs to execute")  #MainThread uses lesser time with new threads


#Daemon threads
#They are threads that close down when all non-daemon threads are done running
#non-deamon threads cannot normaly be killed until their task is complete
#they are are used during background checks, garbage collection, while waiting for input, long running processes
# threading.Thread(target= func_name, daemon=True)   //how to creste a daemon thread
# .setDaemon(True) =>changes a given thread into a daemon, .isDeamon() => checks if a thread is daemon or not


