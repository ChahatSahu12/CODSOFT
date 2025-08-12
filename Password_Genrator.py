#Module Import.......
import random
import string

#Create Functions........
def Gen_Password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    print("Your Password is:", password)

#Enter the Length For Genration......
length = int(input("Enter password length: "))

#Run the Function.....
Gen_Password(length)