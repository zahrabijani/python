class Phone:
    def __init__(self , brand , model , battery):
        self.brand = brand
        self.model = model
        self.battery = battery
    def turn_on(self):
        print("phone is on") 
    def turn_off(self):
        print("phone is off")
    def show_specs(self):
        print("brand:" , self.brand)
        print("model:" , self.model) 
        print("battery:" , self.battery)

phone1 = Phone("Apple" , "iphone 15" , 5000) 
phone1.show_specs()
phone1.turn_on()
phone1.turn_off()




class Animal:
    def __init__(self , name , species , age): 
        self.name = name 
        self.species = species
        self.age = age
    def make_sound(self):
        print("meow")
    def introduce(self):
        print("name:" , self.name)
        print("species: , self.species")
        print("age: , self.age")

animal1 = Animal("mishi" , "cat" , 2)
animal1.introduce()
animal1.make_sound()




class Triangle:
    def __init__(self , a , b , c):
        self.a = a
        self.b = b
        self.c = c
    def perimeter(self):
        return self.a + self.b + self.c 
    def area(self):
        print(6)
t = Triangle(3 , 4 , 5)
t.perimeter()
t.area



class Bankaccount:
    def __init__(self , owner , blance ):
        self.owner = owner
        self.blance = blance
    def deposit(self , amount):
        self.blance += amount
    def withdraw(self , amount):
        if amount <= self.blance:
            self.blance == amount
        else:
            print("insufficient balance")
    def show_balance(self):
        print(self.blance)



class Resturant:
    def __init__(self , name , cuisine_type , capacity):
        self.name = name
        self.cuisine_tye = cuisine_type
        self.capacity = capacity
        self.current_customers = 0
    def describe_resturant(self):
        print(self.name , self.cuisine_tye)
    def open_restutant(self):
        print("Resturant is open") 
    def add_customers(self , n):
        self.current_customers += n
    def remove_customers(self , n):
        self.current_customers -= n   
r = Resturant("pizza" , "italian" , 50)
r.describe_resturant()
r.open_restutant()
r.add_customers(10)
r.remove_customers(3)
print(r.current_customers)





class Temperature:
    def __init__(self , celsius):
        self.celsius = celsius
    def to_fahrenheite(self):
        return self.celsius * 9/5 + 32
    def to_kelvin(self):
        return self.celsius + 273.15
    def show(self):
        print("celsius:" , self.celsius)
        print("fahrenheite:" , self.to_fahrenheite())
        print("kelvin:" , self.to_kelvin())
t = Temperature(25)
t.show()





class Shoppingcart:
    def __init__(self):
        self.items = []
    def add_item(self , name , price):
        self.items.append(name , price)
    def remove_item(self , name):
        self.items = [i for i in self.items if i[0] != name]
    def total(self):
        return sum(item[1] for item in self.items)
    def show_cart(self):
        for name,price in self.items:
            print(name , price)                   




class Student:
    def __init__(self , name , age):
        self.name = name
        self.age = age
        self.grades = []
    def add_grade(self , grade):
        self.grades.append(grade) 
    def average(self):
        return sum(self.grades) / len(self.grades)
    def introduce(self):
        print(self.name , self.age)
s = Student("zahra" , 17)
s.add_grade(18)
s.add_grade(20)
print(s.average())
s.introduce()




