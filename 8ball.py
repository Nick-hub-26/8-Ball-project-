import random
import time

print("Welcome to Nicks Python 8-Ball\n")
question = input("Insert you question here: ")

answers = ["Yes - definitely", "It is decidedly so", "Without a doubt", "Relpy hazy, try again", "Ask again later", "Better not tell you now", "My sources say no", "Outlook not so good", "Very doubtful"]

answer = random.choice(answers)

time.sleep(0.5)
print("\nShaking 8-ball. Please wait...")
time.sleep(2)
print(f"\n8-Balls Answer is:")
time.sleep(1)
print(answer)
