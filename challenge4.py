number = int(input("enter the number of your score :"))
score = []

for i in range(number):
    scores = float(input("enter scores: "))
    score.append(scores)


number = number - 2

avrege = sum(score) - max(score) - min(score)
print("your score is avrege is :", avrege / number )


