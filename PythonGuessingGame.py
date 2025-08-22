import random

print("😍Welcome to the number guessing game👾")
print("🤓Guessing the number between 1 to hundred🔢")

secret_number = random.randint(1,100)

for i in range(1,10):
    user_input = int(input('Enter your guessing number:'))
    if user_input < 1 or user_input > 100:
        print("😓Your guessing is wrong please number between 1 to 100 ")
    elif user_input > secret_number:
        print("😌Your number is higher")
    elif user_input < secret_number:
        print("🫣Your number is lower")
    else:
        print("😊Your guessing is correct")
        break
if user_input == secret_number:
    print(f"🤝Congrats your guessing is correct, you have number {secret_number} in {i} attements💫") 

else:
    print("😔Sorry, your all trail is exceeded, 😥Try again!")
    
        
