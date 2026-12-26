import random
charectors = "-+abdgkjdfijgh348753465kmbfw7ryhb548/*/*/gnjgh7rbhjbfert874hjbdbf+9-/*-/-riuerwy76431````"
length= int(input("Enter length--->"))

password = ""

for i in range (length):

    password += random.choice(charectors)

print(password)
