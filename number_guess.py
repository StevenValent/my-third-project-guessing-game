print("<============================>")
print("WELLCOME TO GUESSING NUMBER!!")
print("<============================>")
import random

number = random.randint (1, 50)

while True:
    user_input = (int(input("enter the guess: ")))
    if user_input == number:
        print("Congratulation!!, you guessed the number!")
        print("============= GAME OVER ================")
        break
    
    elif user_input < number:
        print ("Too low")
    else:
        print("Too High")
        