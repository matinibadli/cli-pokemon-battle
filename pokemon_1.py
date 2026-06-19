import random 

print("Welcome to the pokemon-battle game!") #giris melumatlari
print(" ")
print("Core rules:\n1)Player selects one creature at the start.\n2)Computer randomly selects one creature.\n3)Battle proceeds in turns until one creature loses all HP.\n4)Each turn, both sides perform one action.")
print(" ")
print("Now, please familiarize yourself with the characteristics of each creature and select one of them:")
print("1.Flameling- HP:100 Attack:22 Defense:10 Speed:18\n2.Aquara- HP:120 Attack:18 Defense:14 Speed:12\n3.Leafor- HP:90 Attack:26 Defence:8 Speed:20\n4.Rockhorn- HP:140 Attack:14 Defense:20 Speed:6")

creatures=["Flameling","Aquara","Leafor","Rockhorn"]

choice=int(input())  #girisde secmeler
comp_choice=random.randint(1,3)
print(f"You selected {creatures[choice-1]}\nComputer selected {creatures[comp_choice-1]}")
print(" ")
print("The battle began!!!")

 #teyinetme
health=[100,120,90,140]
attack=[22,18,26,14]
defense=[10,14,8,20]
speed=[18,12,20,6]

hp_pl=int(health[choice-1])
hp_comp=int(health[comp_choice-1])
attack_pl=int(attack[choice-1])
attack_comp=int(attack[comp_choice-1])
defense_pl=int(defense[choice-1])
defense_comp=int(defense[comp_choice-1])
speed_pl=int(speed[choice-1])
speed_comp=int(speed[comp_choice-1])


number_spa_pl=3
number_spa_comp=3



if speed_pl >= speed_comp:
    print(f"Choose action:({creatures[choice-1]} HP: {hp_pl}\t{creatures[comp_choice-1]} HP: {hp_comp})\n1.Attack\n2.Heal\n3.Special attack")
    number=int(input())
else:
    number=random.randint(4,6)

i=0
k=0


while hp_comp > 0 and hp_pl > 0:
    if number == 4:
        hp_pl=hp_pl-(attack_comp-defense_pl)
        if hp_pl < 0:
            hp_pl=0
        print(f"{creatures[comp_choice-1]} attacks {creatures[choice-1]}! Damage dealt: {attack_comp-defense_pl} ")
        print(f"{creatures[choice-1]} HP: {hp_pl}/{int(health[choice-1])}")
        k=k+1
    elif number == 1:
        hp_comp=hp_comp-(attack_pl-defense_comp)
        if hp_comp < 0:
            hp_comp=0
        print(f"{creatures[choice-1]} attacks {creatures[comp_choice-1]}! Damage dealt: {attack_pl-defense_comp} ")
        print(f"{creatures[comp_choice-1]} HP: {hp_comp}/{int(health[comp_choice-1])}")
        i=i+1
    elif number == 5:
        hp_comp=hp_comp+(int(health[comp_choice-1])*2)/10
        print(f"{creatures[comp_choice-1]} uses Heal!")
        print(f"HP restored: {(int(health[comp_choice-1])*2)/10}\nCurrent HP: {hp_comp}/{int(health[comp_choice-1])}")
        k=k+1
    elif number == 2:
        hp_pl=hp_pl+(int(health[choice-1])*2)/10
        print(f"{creatures[choice-1]} uses Heal!")
        print(f"HP restored: {(int(health[choice-1])*2)/10}\nCurrent HP: {hp_pl}/{int(health[choice-1])}")
        i=i+1
    elif number == 6 and number_spa_comp != 0:
        hp_pl=hp_pl-(attack_comp+attack_comp*5/10)
        if hp_pl < 0:
            hp_pl=0
        print(f"{creatures[comp_choice-1]} uses Special Attack! Damage dealt: {(attack_comp+attack_comp*5/10)} Remaining special attacks: {number_spa_comp}")
        print(f"{creatures[choice-1]} HP: {hp_pl}/{int(health[choice-1])}")
        number_spa_comp=number_spa_comp-1
        k=k+1
    elif number == 3:
        q=0
        if q == 0 and number_spa_pl != 0:
            hp_comp=hp_comp-(attack_pl+attack_pl*5/10)
            if hp_comp < 0:
                hp_comp=0
            number_spa_pl=number_spa_pl-1
            print(f"{creatures[choice-1]} uses Special Attack! Damage dealt: {(attack_pl+attack_pl*5/10)} Remaining special attacks: {number_spa_pl}")
            print(f"{creatures[comp_choice-1]} HP: {hp_comp}/{int(health[comp_choice-1])}")
            i=i+1
        else:
            print(f"No special attacks remaining.Choose another action")

    if i > k:
        if hp_comp < int(health[comp_choice-1])*3/10:
            number=5
        else:
            number=random.randint(4,6)
    else:
        print(f"Choose action:({creatures[choice-1]} HP: {hp_pl}\t{creatures[comp_choice-1]} HP: {hp_comp})\n1.Attack\n2.Heal\n3.Special attack")
        number=int(input())


if hp_pl <= 0:
    print(f"{creatures[choice-1]} has fainted by {creatures[comp_choice-1]}.\nYou lose!")
else:
    print(f"{creatures[comp_choice-1]} has fainted by {creatures[choice-1]}.\nYou win! Congrulations!!!")
    








