health = int(input("введите уовень здоровья: "))

if health >= 91:
    print("вы здоровы")
elif 71 <= health <= 90:
    print("вам нужно выпить зелье. го? (Y/N)")
    answer = input()
    if answer.lower() == "y":
        health += 10
        print("здоровье увеличенно до ", health)
elif 31 <= health <= 70:
    print("вам нужно использовать аптеку. го? (Y/N)")
    if answer.lower() == "y":
        health += 30
        print("здоровье увеличено до ", health)
elif 0 <= health <= 30:
    print("вы без сознания")

