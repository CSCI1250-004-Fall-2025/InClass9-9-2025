name = input("What is your name?")

age = int(input("What is your age?"))

#Some math thing that matt asked us to do. It doens't make senses.... 
#I questions him but ok. he give me my grade!
ageBirthdayHalfed = (age + 1) / 2

print(f"Hello {name} you are {age} years old!")

print("Next year you will be " + str(ageBirthdayHalfed) + " years old!")

#You may not understand this below, but it is a decisions strcuture AKA if|else
if(age > 15):
    print("You can ride on the boat!")
else:
    print("You can't ride on the boat. :(" )


