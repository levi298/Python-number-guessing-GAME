import random 


multiple_of_5 = list(range(5,101,5))

# print(multiple_of_5)

secret = random.choice(multiple_of_5)

print("so let's start : ")
print("guess the number for hint : paaNnch gunaaa")
print("guess now ")
 
while True:
    raw=input("your guess :").strip()

    try: 
        guess = int(raw)
    except ValueError:
        print("pls enter numbers only !")
        continue
    if guess not in multiple_of_5:
        print("nope dude look at hint")
        continue
    if guess < secret :
        print("too low")
    elif guess > secret :
        print("too high ")
    else:
        print("YOU HAVE IT THE NUMBER was : ",secret)
        break    
       