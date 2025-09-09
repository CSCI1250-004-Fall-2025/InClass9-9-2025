import random
number = int(input("Give me a random number 1 - 10 inclusive! "))

niceWords = ["Hmm are you sure that is correct?", "Come on!"]
badWords = ["Can you not read????", "Are you stupid?????", "Go play in traffic" ]
counter = 0

#0 <  is invalid and 11 > is invalid

while(number > 10 or number < 1):
    if (counter < 3):
        print(random.choice(niceWords))
        counter += 1
    else:
        print(random.choice(badWords))
    print("Try again!")
    number = int(input("Give me a random number 1 - 10 inclusive! "))
