x = 0
y = 0

move = input("enter move of robot : ").upper()

for i in move:
    if i == "U":
        x += 1
    elif i == "D":
        x -= 1
    elif i == "R":
        y += 1
    elif i == "L":
        y -= 1

print("x:", x, "y:", y)