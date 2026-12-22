import random
name = input("Enter your name: ")
secret_number = int(input("Enter your secret Number: "))
guess = 0
iteration = 1
while guess!=secret_number:
	guess = random.randint(1, 11)
	print(iteration, "guess number is: ", guess)
	iteration = iteration + 1
print("i think your guess number is : ",guess,"Mr",name)