import random

secret = random.randint(1, 100)
energy =100

print("===Number Hunt===")
print("find the secret number before your energy runs out!")

while energy >0:

    guess = int(input("enter guess"))
    if guess == secret:
        print("you found it!")
        print("Energy left:",energy)
        break
    difference = abs(secret - guess)
    energy-=difference

    if difference < 3:
        print("very close")
    elif difference < 10:
        print("close")
    else:
        print("far away")

    if energy <0:
        energy =0
    print("Energy left:", energy)
    
    if energy ==0:
        print("game over")
        print("secret number was:", secret)




