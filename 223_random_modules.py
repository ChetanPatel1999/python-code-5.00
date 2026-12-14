#random modules used to provide randam number
# import random
from random import randint
# num=random.randint(1,20)
# print(num)
print("random number guess between 1 to 10 ---> ")
while True:
    num=int(input("guess your number : "))
    rnum= randint(1,10)
    if num==rnum:
        print("you are winner !")
        break

    print(f"computer num = {rnum} you guess wrong number try again... ")
