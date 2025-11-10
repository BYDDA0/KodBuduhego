
from random import randint

hp = 100
rooms = 10
rooms_content = ["лава", "пустая комната", "орк"]


while hp > 0 and rooms > 0:
    print("перед вами 3 двери, выберите в какую зайдете? (1/2/3)")
    answer = int(input())
    if 0 < answer <= 3:
        content = rooms_content[randint(0, len(rooms_content) - 1)]
        print("вам открылась комната - ", content)
        if content != "пустая комната":
            damage = randint(10, 31)
            hp -= damage
            print("Ваше здоровье уменьшилось на ", damage, "Осталось ", hp, "здоровья")
            rooms -= 1

if hp > 0:
    print("Вы прошли лабиринт")
else:
    print("Вы проиграли")