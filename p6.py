def car(brand , model , year = None):
    if year:
        print(brand , model , year)
    else:
        print(brand , model)

car("Benz" , "C200" , 2022)
car("BMW" , "x5") 



def book_info(title , author):
    return title + " , " + author 
print(book_info("pyton" , "eric matthes"))




while True:
    name  =input("zahra bijani")
    if name == "q":
        break
    print("welcome" , name)



class Animal:

    def __init__(self , name , breed):
        #
        self.name = name
        self.breed = breed

    def show(self):
        print(self.name , self.breed)

cat = Animal("mishi" , "persian") 




orders = ["pizza" , "burger" , "pasta"]
completed_orders = []

def process_orders():
    while orders:
        order = orders.pop(0)
        completed_orders.append(order)
        print("preparing".order)

process_orders()
print("completed orders:" , completed_orders)



def build_student(fist_name , last_name):
    student = {"first_name":fist_name , "last_name":last_name}
    student.update(kwargs)
    return student
print(build_student("ali" , "ahmadi" , university = "sharif" , major = "computer" , age = 22))




student = []
while True:
    first_name = input("enter first name:")
    if first_name == "q":
        break
    last_name = input("enter last name:")
    major = input("enter major:")
    age = int(input("enter age:"))

student = {
    "first_name":first_name , 
    "last_name":last_name , 
    "major":major , 
    "age":age
}
student.append(student)
print(student)
