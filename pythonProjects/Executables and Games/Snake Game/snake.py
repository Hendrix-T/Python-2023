from tkinter import *
import random

#Define constansts
G_WIDTH = 1000   #declare game width
G_HEIGHT = 600    #declare game height
SPEED = 100    #declare default speed(how often canvas will update)
SPACE_SIZE = 50   #declare initial space (Total of 15 spaces in 700)
BODY_PARTS = 3   #declare default body parts of snake
SNAKE_COLOR = 'black'
APPLE_COLOR = '#FF0000'
BACKGROUND_COLOUR = '#5DE5F9'


#Declare classes and functions
class Snake():

    def __init__(self):
        self.body = BODY_PARTS
        self.coords = []   #2d list to store each squares coors
        self.squares = []   #list to store squares graphics

        #acquire coords
        for i in range(0, BODY_PARTS):
            self.coords.append([0,0])  #[0,0] cause thats where the snake starts

        #create squares
        for x, y in self.coords:    #loop through 2d list
            square = canvas.create_rectangle(x, y, x+SPACE_SIZE, y+SPACE_SIZE, fill=SNAKE_COLOR, tag='snake')
            self.squares.append(square)

class Apple():

    def __init__(self):

        #Coords for a random placement
        x = random.randint(0, (G_WIDTH/ SPACE_SIZE)-1) * SPACE_SIZE  # (15)-1 |-1 TO make value exclusive of borders
        y = random.randint(0, (G_HEIGHT / SPACE_SIZE)-1) * SPACE_SIZE

        self.coords = [x,y]

        #create apple object
        canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=APPLE_COLOR, tag='apple')

def collision(snake):
    x, y = snake.coords[0]  #get snake head's coords

    #Detect collision at borders
    if x < 0 or x >= G_WIDTH:
        return True
    elif y < 0 or y >= G_HEIGHT:
        return True

    #Detect collision with itself
    for body_part in snake.coords[1:]:  #loop through the coords
        if x == body_part[0] and y == body_part[1]:
            return True

def change_direction(next_direction):

    global direction

    if next_direction == 'left':
        if direction != 'right':   #No reverse movement
            direction = next_direction
    elif next_direction == 'right':
        if direction != 'left':   #No reverse movement
            direction = next_direction
    elif next_direction == 'up':
        if direction != 'down':   #No reverse movement
            direction = next_direction
    elif next_direction == 'down':
        if direction != 'up':   #No reverse movement
            direction = next_direction



def motion(snake, apple):
    global SPEED


    x , y = snake.coords[0]   #retrive coordinates for snake's head

    #declare movements
    if direction == 'up':
        y -= SPACE_SIZE
    elif direction == 'down':
        y += SPACE_SIZE
    elif direction == 'left':
        x -= SPACE_SIZE
    elif direction == 'right':
        x += SPACE_SIZE

    snake.coords.insert(0, [x, y]) #Add new coords to the start of the list

    #Create movement graphics

    #create and add new snake head
    snake_head = canvas.create_rectangle(x, y, x+SPACE_SIZE, y+SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, snake_head)  #add snake head at the start of the list

    if x == apple.coords[0] and y == apple.coords[1]:
        #If snake heads coords equal the apples coords(snake eats apple)
        global score

        score += 1
        label.config(text=f'Score: {score}')

        canvas.delete('apple')  # 'apple' => tag # delete old apple

        apple = Apple()  #create new

        # Create progressive difficulty when snake eats fruit
        if SPEED >= 11:
            SPEED -= 1
    else:
        #Delete old snake tail if snake head doesn't eat apple
        del snake.coords[-1]  # del list_name[index]

        canvas.delete(snake.squares[-1])  # canvas.delete(canvas_object_name)  | deletes the object from canvas

        del snake.squares[-1]  # del list_name[index]  | deletes the list item at the given index

        #Object has to be deleted from canvas b4 deleted from squares list

    if collision(snake):
        game_over()
    else:
        #If game is not over, keep running motion
        canvas.after(SPEED, motion, snake, apple)  # .after(millisecs, callback, args) || Reruns func after SPEED

def restart():
    global restart_btn
    global apple
    global snake
    global canvas


    del apple.coords[0:]
    del snake.squares[0:]
    del snake.coords[0:]

    restart_btn.destroy()
    canvas.destroy()

    canvas = Canvas(frame, width=G_WIDTH, height=G_HEIGHT, bg=BACKGROUND_COLOUR)
    canvas.pack()

    score = 0
    label.config(text=f"Score: {score}")

    snake = Snake()
    apple = Apple()

    motion(snake, apple)


def canvas_destroy(canvas):
    global restart_btn

     #Destroy the canvas leave behind the frame

    restart_btn = Button(frame, text='Restart', font=('consolas', 35),
                         bg='#000000', fg='white', relief=RAISED, command=restart)
    restart_btn.place(x = (frame.winfo_width()/2) - 100, y = (frame.winfo_height()/4 *3) - 50)

def game_over():

    canvas.delete(ALL)  #deletes everything in the whole canvas
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2,
                       text='GAME OVER', font=('Consolas', 60), fill='#E83420')

    #Destroy canvas to restart after
    frame.after(1000, canvas_destroy, canvas)  # .after(millisecs, func, args) ||runs the func after milliseconds

#Create window
window = Tk()
window.title('Snake Game')
window.config(bg='white')
window.resizable(False, False)  #render window not resizable


#Create score label
score = 0      #declare default score
direction = "right"      #declare innitial direction

label = Label(window, text="SCORE: {}".format(score), font=('consolas', 20), bg='white')
label.pack()

#Create canvas frame
frame = Frame(window, width=G_WIDTH, height=G_HEIGHT, bg='#5DE5F9')
frame.pack()

canvas = Canvas(frame, width=G_WIDTH, height=G_HEIGHT, bg=BACKGROUND_COLOUR)
canvas.pack()

window.update()   #Update window so canvas size records

#Centralize window
window_width = window.winfo_width()
window_height = window.winfo_height()

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")

#Bind movement keys
window.bind('<w>', lambda event: change_direction('up'))
window.bind('<W>', lambda event: change_direction('up'))
window.bind('<Up>', lambda event: change_direction('up'))

window.bind('<s>', lambda event: change_direction('down'))
window.bind('<S>', lambda event: change_direction('down'))
window.bind('<Down>', lambda event: change_direction('down'))

window.bind('<a>', lambda event: change_direction('left'))
window.bind('<A>', lambda event: change_direction('left'))
window.bind('<Left>', lambda event: change_direction('left'))

window.bind('<d>', lambda event: change_direction('right'))
window.bind('<D>', lambda event: change_direction('right'))
window.bind('<Right>', lambda event: change_direction('right'))

#Call classes and funcs
snake = Snake()
apple = Apple()

motion(snake, apple)


window.mainloop()


