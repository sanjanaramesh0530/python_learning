class Car:
    def __init__(self,model,year, color,for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

car1 = Car("audi", 2020, "Red", True) 
car2 = Car("bmw", 2021, "Black", False)
car3 = Car("mercedes", 2022, "White", True)
car4 = Car("porche", 2023, "Blue", True) 
print(car1.model, car2.year, car3.color, car4.for_sale)
print("my favorite car is {} and its colour is {}".format(car1.model, car1.color))


#we can import the class block , if we like to organise , this wouldnt alter the output 
#we can define some other function aslso with car class and call it in the main block, this is the advantage of OOP
#we can also  create placeholder and call the function.
