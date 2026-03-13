class Car:
    # constructor
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    #method
    def drive(self):
        print(self.brand,f"is my dream Car and {self.color} is the color") 

# create object1
car1=Car("Lexus","White")
car1.drive()
# object2
car2=Car("Bugatti","Maroon")
car2.drive()
# object3
car3=Car("Maybach","Beige")
car3.drive()
# object4
car4=Car("BMW","BMW")
car4.drive()
# object5
car5=Car("Rolls","Cream")
car5.drive()

# Create a class called fruits
# it should have 3 attributes ,type,color,price
# a method called display() then instance of the class(object)
        
# class2
class Fruits:
    # constructor
    def __init__(type,color,price):
        type.color=color
        type.price=price
    #method
    def display(type):
        print(type.color,f"is my favorite fruit and {type.price} is the least I use to purchase.")

# create object1
fruit1=Fruits("Orange","Ksh.500")
fruit1.display()
# object2
fruit2=Fruits("Green Apple","Ksh.350")
fruit2.display()
# object3
fruit3=Fruits("Yellow-ish Mango","Ksh.700")
fruit3.display()
# object4
fruit4=Fruits("Yellow Lemon","Ksh.1000")
fruit4.display()
# object5
fruit5=Fruits("Yellow Passion","Ksh.600")
fruit5.display()
# object6
fruit6=Fruits("Yellow pawpaw","Ksh.450")
fruit6.display()

# class3
