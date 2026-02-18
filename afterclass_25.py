class circle():
    def __init__(self, radius):
        self.radius= radius

    def circumference(self):
        print("The circumference of the circle is: ",3.14 * 2* self.radius)
    
    def area(self):
        print("The area of the circle is: ",3.14* self.radius* self.radius)
    
circle1= circle(5)
circle1.circumference()
circle1.area()

circle2= circle(3)
circle2.circumference()
circle2.area()