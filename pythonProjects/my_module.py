#Module functions
def greeting():
    print("Hey! heyllo")
def goodbye():
    print("Au revoir, plutard")

#Module Classes can be used to create objects and methods
#They are similar to constructor functions in Javascript
class Cars:
    car_wheels = 4   #class variables are declared out of the constructor and are default
    def __init__(self, parameter_1, parameter_2):    #The __init__ is  a default constructor that builds an object
        self.name = parameter_1       # self. is a defualt statement used to define instance variables
        self.color = parameter_2       #instance variables are created within the constructor
    def funtion (self):   #self is always the deafult parameter when creating a method
        print()
        print("I love this car")
        print("Its a lovely "+self.name)

if __name__ == '__main__':       #helps a module run code as a stand alone
        print("This code was ran from this module")


#Moving balls class
class Balls:
    def __init__(self, canvas, x, y, diameter, dx, dy, color):
        self.canvas = canvas
        self.image = canvas.create_oval(x,y,diameter,diameter, fill=color)
        self.dx = dx
        self.dy = dy

    def move(self):
        coords = self.canvas.coords(self.image) #returns a list with the oval's 4 sets or coords
        #[top-x, top-y, bottom-x, bottom-y]

        if coords[2] >= (self.canvas.winfo_width()) or coords[0] < 0:  # accessing image bottom-x
            #Using the images bottom-x, we don't need to subtract its own width
            self.dx = -self.dx

        if coords[3] >= (self.canvas.winfo_height()) or coords[1] < 0:  # accessing image bottom-y
            # Using the images bottom-y, we don't need to subtract its own height
            self.dy = -self.dy

        self.canvas.move(self.image, self.dx, self.dy)





