text = input("enter the text: ")

for i in text:
    if i in "aeiou":
        i = "!"
        print(i, end="")
    else:
        print(i, end="")
