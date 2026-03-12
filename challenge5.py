password = input("enter password: ")
key = int(input("enter Key : "))

secret = ""

for i in password:
    secret += chr(ord(i) + key)

print("secret password:", secret)


secret = input("enter secret password: ")

normal = ""

for i in secret:
    normal += chr(ord(i) - key)

print("original password:", normal)