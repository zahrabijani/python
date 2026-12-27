text = input("enter a sentence: ")
words = text.split()
word_count ={}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

    print(word_count)


phonebook = {}
commands =["add ali 0912" , "add sara 0935" ,"get ali" , "remove sara" ,"get sara"]
for command in commands:
    parts = command.split()
    action = parts[0]
    name = parts[1]
    if action == "add":
        number = parts[2]
        if name not in phonebook:
            phonebook[name] = []
            phonebook.append(number)
        elif action == "get":
            if name in phonebook:
                print(phonebook[name])
            else:
                print("not found")
        elif action == "remove":
            if name in phonebook:
                print("final phonebook:")
                print(phonebook)        



numbers = {"a" : 10 , "b" : 20 , "c" : 30}
total = 0
for value in numbers.value():
    total += value
    print(total)


numbers = {"ali" : 17 , "sara" : 19 , "reza" : 15}
max_key = max(numbers , key = numbers.get)
print(max_key)


date ={"a" : 1 , "b" : None , "c" : 3 ,"d" : None}
for key in list(date.keys()):
    if date[key] == None:
        del date[key]

    print(date)



favorite_numbers = {"ali" : 7 , "sara" : 9 , "reza" : 5 ,"mina" : 3 , "zahra" : 8}
for name in number:
    favorite_numbers.items()
    print(name,number)    

