import random


def get_name():
    name = input("Enter your character's name:  ")
    return name

def sum_of_four_six_sided_dice_with_lowest_dropped():
    dice = []
    sum = 0
    for i in range(4):
        num = random.randint(1,6)
        dice.append(num)
    for die in dice:
        if die!= min(dice):
            sum+=die
    return sum

def get_ability_modifier(ability_score):
    if ability_score==3:
        return -4
    if ability_score==4 or ability_score==5:
        return -3
    if ability_score==6 or ability_score==7:
        return -2
    if ability_score==8 or ability_score==9:
        return -1
    if ability_score==10 or ability_score==11:
        return 0
    if ability_score==12 or ability_score==13:
        return 1
    if ability_score==14 or ability_score==15:
        return 2
    if ability_score==16 or ability_score==17:
        return 3
    if ability_score==18:
        return 4

def menu():
    choice = input("Enter an action: Attack, Negotiate, Search, or Eat -  ")
    return choice

def get_treasure():
    num = random.randint(1,4)
    if num==1:
        return "You found gold!"
    if num==2:
        return "You found a jade figurine!"
    if num==3:
        return "You found gems!"
    if num==4:
        return "You found diamonds!"

name = get_name()

strength = sum_of_four_six_sided_dice_with_lowest_dropped()
dexterity = sum_of_four_six_sided_dice_with_lowest_dropped()
constitution = sum_of_four_six_sided_dice_with_lowest_dropped()
intelligence = sum_of_four_six_sided_dice_with_lowest_dropped()
charisma = sum_of_four_six_sided_dice_with_lowest_dropped()
wisdom = sum_of_four_six_sided_dice_with_lowest_dropped()
print("Strength:", strength)
print("Dexterity:", dexterity)
print("Constitution:", constitution)
print("Intelligence:", intelligence)
print("Wisdom:", wisdom)
print("Charisma:", charisma)

for turn in range(4):


    strength_modifier = get_ability_modifier(strength)
    dexterity_modifier = get_ability_modifier(dexterity)
    constitution_modifier = get_ability_modifier(constitution)
    intelligence_modifier = get_ability_modifier(intelligence)
    wisdom_modifier = get_ability_modifier(wisdom)
    charisma_modifier = get_ability_modifier(charisma)

    choice = menu()

    if choice == "Attack":
        if strength_modifier > dexterity_modifier:
            modifier = strength_modifier
        else:
            modifier = dexterity_modifier

        num = random.randint(1, 20)
        total = num + modifier
        print(f"Your attack total is: {total}")

        if total >= 12:
            print("You hit!")

            num_damage = random.randint(1, 6)

            damage = num_damage + modifier

            if damage < 0:
                damage = 0

            print(f"You got {damage} damage")

        else:
            print("You missed!")


    elif choice == "Negotiate":

        num = random.randint(1, 20)

        total = num + charisma_modifier
        print(f"Your negotiation total is: {total}")

        if total >= 15:

            print("You successfully negotiated a truce!")

        else:
            print("Your negotiation failed.")
    elif choice == "Search":
        if intelligence_modifier > wisdom_modifier:
            modifier = intelligence_modifier
        else:
            modifier = wisdom_modifier

        num = random.randint(1, 20)

        total = num + modifier
        print(f"Your search total is:{total}")

        if total >= 12:

            print("You found treasure!")

            treasure = get_treasure()

            print(f"You found:{treasure}")

        else:

            print("You found nothing.")


    elif choice == "Eat":
        print("The food was rancid!")

        num = random.randint(1, 20)

        total = num + constitution_modifier
        print("Your total is:", total)

        if total >= 10:

            print("You handled the food and didn't get sick!")

        else:
            print("You got sick and need to stay in bed!")
