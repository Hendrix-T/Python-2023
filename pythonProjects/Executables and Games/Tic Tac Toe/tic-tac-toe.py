from tkinter import *
import random

#Define functions
def restart():
    global players  #Acces global var

    player = random.choice(players)

    #New player's turn
    label.config(text=player + "'s Turn")

    #reset playing buttons
    for row in range(3):
        for col in range(3):
            buttons[row][col].config(text="", bg='white')

    frame.config(relief=0)

def empty_spaces():
    spaces = 9

    #check for any empty buttons
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] != '':
                spaces -= 1

    if spaces == 0:
        #If no empty spaces, (everyone has played)
        return False
    else:
        #If empty spaces, (game still gping on)
        return True

def check_winner():
    #check for wins

    for row in range(3):
        #check for horizontal win
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
            #(if row values on a horizontal line all match and !="")

            #Add win colouring
            buttons[row][0].config(bg='#8BEB07')
            buttons[row][1].config(bg='#8BEB07')
            buttons[row][2].config(bg='#8BEB07')

            frame.config(relief=SUNKEN)

            # style retart button
            restart_btn.config(fg='#8BEB07')
            return True

    for column in range(3):
        #check for vertical win
        if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
            #(if row values on a horizontal line all match and !="")

            #Add win clouring
            buttons[0][column].config(bg='#8BEB07')
            buttons[1][column].config(bg='#8BEB07')
            buttons[2][column].config(bg='#8BEB07')

            frame.config(relief=SUNKEN)

            # style retart button
            restart_btn.config(fg='#8BEB07')
            return True

    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        #check for diagonal win

        # Add win clouring
        buttons[0][0].config(bg='#8BEB07')
        buttons[1][1].config(bg='#8BEB07')
        buttons[2][2].config(bg='#8BEB07')

        frame.config(relief=SUNKEN)


        # style retart button
        restart_btn.config(fg='#8BEB07')
        return True

    elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        #check for diagonal win

        # Add win clouring
        buttons[0][2].config(bg='#8BEB07')
        buttons[1][1].config(bg='#8BEB07')
        buttons[2][0].config(bg='#8BEB07')

        frame.config(relief=SUNKEN)

        # style retart button
        restart_btn.config(fg='#8BEB07')
        return True
    elif empty_spaces() is False:
        #check for no win and no empty space

        #Add tie colouring
        for row in range(3):
            for col in range(3):
                buttons[row][col].config(bg='#EAF002')

        frame.config(relief=SUNKEN)

        #style retart button
        restart_btn.config(fg='#EAF002')
        return 'Tie'
    else:
        #Game goes on
        return False

def next_turn(row, column):
    global player

    if buttons[row][column]['text'] == "" and check_winner() is False:
        #If current btn value is empty and there is no winner(check winner returns false)
        # ['text'] because we can't call the list without all its itmes

        if player == players[0]:  # do not reverse the = order
            #If player == first player
            buttons[row][column]['text'] = player  #replace btn value with player value(notice 1 =)
            print(buttons[row][column]['text'])

            if check_winner() is False:
                #If no one has won
                player = players[1]   #set current player to player 2
                label.config(text=player + "'s Turn")

            elif check_winner() is True:
                #if player 1 wins
                label.config(text=player[0] + "Wins")

            elif check_winner() == 'Tie':
                #If a tie
                label.config(text="Tie!")


        else:
            #If player == second player
            buttons[row][column]['text'] = player  #replace btn value woth player value(notice 1 =)
            print(buttons)

            if check_winner() is False:
                #If no one has won
                player = players[0]   #set current player to player 1
                label.config(text=player + "'s Turn")

            elif check_winner() is True:
                #if player 2 wins
                label.config(text=players  [1] + " Wins")

            elif check_winner() == 'Tie':
                #If a tie
                label.config(text="Tie!")

#create window
window = Tk()
window.title('TIC-Tac-Toe')
window.geometry('500x645')
window.config(bg='black')


#Define important vars
players = ['X', 'O']    #List containing each player
player = random.choice(players)  #select a random player for first play
buttons = [[0, 0, 0],    #button 2d list looped to create all buttons (look into 2d lists to better understand)
           [0, 0, 0],
           [0, 0, 0]]

label = Label(window, text= player + "'s Turn", font=('consolas', 40), bg=('white'),relief=SUNKEN)
label.pack(side=TOP)

frame = Frame(window)
frame.pack()

#Playing Buttons
for row in range(3):
    for col in range(3):
        buttons[row][col] = Button(frame, text='', font=('consolas', 40), width=5, height=2,
                                bg='white',command=lambda row = row, column = col: next_turn(row, column))
                                #lambda func can be used to set args and key args to a call back when defining a widget
        buttons[row][col].grid(row=row, column=col)

#Reset button
restart_btn = Button(window, text='Restart', font=('consolad', 20), fg='white',
                     bg='#21211D', command=restart)
restart_btn.pack()

window.mainloop()