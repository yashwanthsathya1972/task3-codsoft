import random
#here characters are provided for generating password 
#only with this characters only we are going to prepare the password


characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

#here we are providing the length of the password
length = int(input("Enter password length: "))

password = ""

for i in range(length):
    password += random.choice(characters)

print("password is generating now")
print("Generated Password:", password)