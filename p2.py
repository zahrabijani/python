num = int(input("enter a number: "))
if num % 15 == 0:
    print("fizz buzz")
elif num % 3 == 0:
    print("fizza")
elif num % 5 == 0:
    print("buzz")
else:
    print(num)


survey ={}
name = input("enter your name: ")
book  =input("enter your favarite book: ")
survey [name]= book
another  =input("is there another person? yes/no: ")
if another == "no":
    break
print("survey results: ")
print(survey)


 
shopping_cart =["apple","egs","break","milk"]
purchased_items = []
while shopping_cart:
    items = shopping_cart.pop(0)
    purchased_items.append(items)
    print(items,"has been purchased")


users = ["admin","jphn","sara","mike"]
user_info = {}
username  =input("enter your username: ")
if username in users:
    age  =input("enter your age:  ")
    city = input("enter your city: ")
    user_info  = {"age":age , "city":city }
else:
    print("users noot found")
    print("user information")
    print("usee_info")

