#Functions()
# define a function...
def function_1(paramter):
    name = input('What is your name?').capitalize() #this is a local variable and cannot exist out o the function's scopef
    print('Hey ' + name + ' I am a function')

function_1('argument')  #this is how we call the function

def add(num_1,num_2):
    return num_1 + num_2
print(add(90,60))

#Aguments
#deux types: Positional arguments and Key arguments
def function(parameter_1, parameter_2, parameter_3):
    print()

function('argument_1', 'argument_2', 'argument_3')  #calling with positional arguments
function(parameter_1="argument_1", parameter_3="argument_3", parameter_2="argument_2") #calling with key arguments

# *arg || which is a parameter that combines all arguments into a tuple and can be used for operations
def sum(*numbers):
    total = 0
#since numbers is a tuple, we will convert it to a list inorder to add a new value
    numbers = list(numbers)
    numbers.pop()  #removes the last element in the list
    numbers.append(150)
    for num in numbers:
        total += num
    return total
print(sum(50,90))
# **kwarg || which is a parameter that combines all keyword arguments into a dictionary
def info(**about):
    for key, value in about.items():
        print(key+": "+value)
info(Fist_name= 'Hendrix', Surname= 'Tebeck', Height= '1.79', Age= '16')

# .format() ||which is a more elegant way of writing strings
# str.format
print('i love {} and {}'.format("Beef","Pizza"))
print('i love {1} and {0}'.format("Pizza", "Beef")) #When using positional arguments, we can use indexes
print('i love{first} and {second}'.format(first="Beef", second="Pizza"))
# format braces{} can also be used to increase padding by using {:num_spaces}
print('{name:10} fell down'.format(name="James")) #adds padding to the left of the argument
print('{0:>10} fell down'.format("James")) #adds padding to the right of the argument
print('{:^10} fell down'.format("James")) #centralizes the argument


#number.format
number = 0.8927
print('The number is {}'.format(number))  #you notice we dont need to convert the number to string because we dont concatenate
#various .format() editting can also be done with numbers
#...{:3f}....format(number)  ||To round to 3 dps
#...{:,}....format(number)  ||To give the number required commas
#...{:b}....format(number)  ||To convert number to binary
#...{:o}....format(number)  ||To convert number to ocatl
#...{:x}....format(number)  ||To convert number to hexadecimal
#...{:E}....format(number)  ||To convert to scientific number
print()
#random Module methods
import random
int = random.randint(1, 10)  #to generate a random integer
float = random.random()  #to generate a random float btw 0 an 1

greetings = ["hello", "Hi", "Bye"]
salut = random.choice(greetings) #to generate a random value in a list

numbers = [1,2,3,4,5,6]
random.shuffle(numbers)  #to shuffle up the order


#Exceptions
#they are errors that occur due to due to wrong execution of the code, their names appear alongside the error
#these errors are handled using the try and except clauses
try:
    dividend = float(input("Enter a number"))
    divisor = float(input("Enter a divisor"))
    answer = dividend / divisor
except ZeroDivisionError:   # if a user tries to divide by 0
   print("You can't divide a number by 0")
except ValueError:  #if a user enters a string
    print("Enter only numbers")
except Exception as e:  #for all other errors we can't forsee just-in-case1, 10
    print(e) # e serves as a default response to the error
else:
    print(answer)
finally: #this clause will always execute its code with/without an exception
    print("This code doesn't run because the 'int' cannot be called under this module")
#you notice the code executes by saying 'int' isn't callable thhis is becaus it is defined under a module

