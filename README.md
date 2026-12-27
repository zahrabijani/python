aliens  =[]
for i in range(10):
    alien  ={"color":"green" , "points":5 ,"speed":"slow"}
    aliens.append(alien)
    for alien in aliens:
        alien["color"] = "yellow"
        alien["speed"] = "medium"
        alien["points"] = 10
        for alien in aliens:
            if alien["color"] == "yellow":
                alien["color"] = "red"
                alien["speed"] = "fast"
                alien["points"] = 15
color_count ={}
for alien in aliens:
    color = alien["color"]
    if color in color_count:
        color_count += 1
    else:
        color_count = 1
        print(color_count)               



pizza = " "
while True:
    iteams = input("enter the favarit pizza")
    pizza.append(iteams)
    if iteams == 'g':
        break

    print(pizza)
                


languages = ("ali":["pyton","java"],"sara":["pyton","c"],"mina":["java","pyton"])
all_languages = set()
for person in languages:
    for language in languages:
        all_languages.add(language)
        print("all_languages:")
        print(all_languages)
language_users ={}
for person in languages:
    for language in languages :
        if language not in language_users:
            print("language users:")
            print(language_users)

    
        
 
phonebook = []
commands = ["add ali 0912","add sara 0935","add ali 0913","get ali","get reza","get sara"]
for command in commands:
    parts = command.split()
    action = parts(0)
    name = parts(1)
    if action == "add":
        number = parts(2)
        if name not in phonebook:
print(phonebool)            
        
