#While loops have an unlimited number of iterations as long as the condition is fufiled
# while Condition:
#   //code block

name = None
while not name:
    name = input('Enter your name')

print() #prints a new line
print('Hello ' + name)
#This code keeps printing the input as long as the user doesn't enter a name

import time    #This imports the time modlue which we can use as a method
#For loops have a specified number of iterations of the code block'
#for index in number_of_iterations:
#   //code block

for index in range(10, 0, -1):   #range(start, stp, stop)
    print(index)
    time.sleep(1)   # this makes each iteration delay for a second

print()

greeting = "Welcome " + name

for letter in greeting:
    time.sleep(1)
    print(letter, end="")
print()

concent = input('Do you want to draw a rectangle ?')
if concent == 'yes' or concent == 'sure':
    rows = int(input('Number of rows ?'))
    columns = int(input('Number of columns'))
    character = input('Enter the character of choice')

    for i in range(rows):
        for j in range(columns):
            print(character, end="")  # end="" makes sure the cursor remains on thesame line after iterating each column
        print()  # This ensures that the cursor skips to the next column after iterating all columns on that row
else:
    print('Okay, suit yourself')
print()

for i in range(10):
    Baggare = input("I am virus do you wan't to pick on me ?")
    print(Baggare)

    if Baggare == 'yes' or Baggare == 'sure':
        print('Okay')
        break

#Lists which are arrays
#list_var = [List_element_1, List_element_2, ...]
wants = ['PS5', 'An iPhone 11 screen protector', 'A new iPhone 11 case', 'Repair my old phone', 'Repair my headphones']

#List_name functions
#List_name.append(element)  |Adds a new element to the end of the list
#List_name.remove(element)  |Removes a element from the list
#List_name.pop()            |Removes the last element
#List_name.insert(index, element)  |Replaces a given element with another
#List_name.sort()           |Sorts the List elements in order
#List_name.clear()          |Deletes all the List_elements

#2D Lists
list_1 = ['food', 'drinks', 'games']
list_2 = ['hunger', 'thirst', 'boredom']

two_D_list = [list_1, list_2]

print()
print(two_D_list[1][2])   #Which selects element index 2 of list_1

#Tuples
#They are similar to Lists, have indexes and but their elements are unchangeable and are used to group data together
tuple_1 = ("Hendrix T.", "Male", 16)

for x in tuple_1:
    print(x) #this code loops throught the tuple
print()
if "Hendrix T." in tuple_1:  #Truthy value
    print("Hendrix a ete la")
print()

#Sets
#they are similar to lists, but have no indexes and no order and elements can be added
set_1 = {"Mom", "Dad", "Todd"}

#methods/functions like .add(), .remove(), .clear() can also be applied to sets

set_2 = {"Aunt", "Uncle", "Margo"}
#set_1.update(set_2) || the .update(other_set) adds the newset's values to the first set
# ||the .intersection(other_set) displays any element which the two sets have in common
#To combine two sets completely we could use the .union(other_set) method
set_3 = set_1.union(set_2)
for x in set_3:
    print(x) #You notice the order may change every run
print()

#Dictionaries which function objects
#Dictionary = {"key": 'value'}
dictionary_1 = {"Name": 'Hendrix',
                "Heigth": '1.75',
                "Sex": 'Male'}
#some methods that can be used with dictionaries include
# .update("key": 'value') |which adds a new key-value pair or changes a key's value
# .get("key") |which gets the key-value pair and can be diplayed
# .key() |which displays all keys in the dictionary
# .value() |which displays all values in the dictionary
# .items() |which displays all key-value pairs in the dictionary
# .pop(key) |which removes a key-value pair from the dictionary
# .clear() |which deletes all key-value pairs

for key,value in dictionary_1.items():
    print(key + ': ' + value)

#Index Operators []
#they can be used with strings, lists and tuples
# index operators can be used with [start, stop, step] or just [value_index]
#common methods used with index operators include
# var[index].islower which returns true if the value is lowercase
# var[index].isupper which returns true if the value is uppercase
# var[index].lower and var[index].upper which converts all characters to lowercase or uppercase respectively
# var[index].capitalize which turns every first letter in a string into uppercase
