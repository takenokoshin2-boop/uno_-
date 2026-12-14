import random
names = []
def uni(ninzuu):
    names = []

    for i in range(ninzuu):
        name = input(f"{i + 1}人目の名前を入力してください:")
        names.append(name)

    print(names)
    return names

ninzuu = int(input("やる人数を入力してください"))
while ninzuu == str or 2 > ninzuu or 7 <= ninzuu:
    print("それはできません")
    ninzuu = int(input("やる人数を入力してください"))

names = uni(ninzuu)

nokori = ninzuu

color_list = ['🟥','🟦','🟨','🟩']
suuji_list = ['1','2','3','4','5','6','7','8','9','+','s','r']

color = 0

ninzuu == str

suuji = 0

color_now = 0

suuji_now = 0

ps = 0

card = 0

deteru_card = []

players_list = []

purasu = 0

# for i in range(ninzuu):
#     card_list = []
#     for i in range(7):
#         card = random.choice(color_list)
#         card = card + str(random.randint(1, 9))
#         card_list.append(card)
#     players_list.append(card_list)
# card = random.choice(color_list)
# color_now = card
# suuji_now = str(random.randint(1, 9))
# card = card + suuji_now
# deteru_card.append(card)

turn = 0

for i in range(ninzuu):
    card_list = []
    for i in range(7):
        card = random.choice(color_list)
        card = card + random.choice(suuji_list)
        card_list.append(card)
    players_list.append(card_list)
card = random.choice(color_list)
color_now = card
suuji_now = random.choice(suuji_list)
card = card + suuji_now
deteru_card.append(card)

# while nokori > 1:
#     for i in range(ninzuu):
#         if ps == "1":
#             print("パスされました")
#             break
#         print(names[i])
#         print(players_list[i])
#         print(f"今のカードは,{deteru_card}")
#         print("パス=p")
#         while True:
#             if ps == 1:
#                 print("パスされました")
#                 break
#             command = (input("何番目のカードを出しますか？"))
#             if command == "p":
#                 card = random.choice(color_list)
#                 card = card + random.choice(suuji_list)
#                 players_list[i].append(card)

#                 print("パスしました")
#                 break
            

#             command = int(command)

#             if color_now == players_list[i][command - 1] [0] or suuji_now == players_list[i][command - 1] [1] : 
#                 if players_list[i][command - 1][1] == "s":
#                     print("次のひとはスキップされます")
#                     ps = 1

                

#                 print(players_list[i][command - 1])
#                 deteru_card = players_list[i][command - 1]
#                 color_now = deteru_card[0]
#                 suuji_now = deteru_card[1]
#                 players_list[i].pop(command - 1)
#                 # print(color_now)
#                 # # print(suuji_now)
#                 break

#             else:
#                 print("間違っています")
#                 print(players_list[i])
#                 print(f"今のカードは,{deteru_card}")
#         input()
#         if ps == "1":
#             ps = 0
        # 相手の手札が見えないようにターンが終わったときに仕切るボタン

turn = 0
turn_2 = 1

answer = 0
answer_2 = 0

while nokori > 1:
    print(names[turn])
    print(players_list[turn])
    print(f"今のカードは,{deteru_card}")
    print("パス=p")
    while True:
        command = (input("何番目のカードを出しますか？"))
        if command == "p":
            card = random.choice(color_list)
            card = card + random.choice(suuji_list)
            players_list[turn].append(card)

            print("パスしました")
            break
        

        command = int(command)

        if color_now == players_list[turn][command - 1] [0] or suuji_now == players_list[turn][command - 1] [1] :
            # 引けるやつは引けないようにするプログラム 
            if players_list[turn][command - 1][1] == "s":
                print("次のひとはスキップされます")
                ps += 1

            if players_list[turn][command - 1][1] == "r":
                print("逆回りになります")
                turn_2 = turn_2 * -1

            if players_list[turn][command - 1][1] == "+":
                print("次の人が同じカードではない限りカードが2枚プラスされます")
                purasu += 1
                print(players_list[turn][command - 1])
                deteru_card = players_list[turn][command - 1]
                color_now = deteru_card[0]
                suuji_now = deteru_card[1]
                players_list[turn].pop(command - 1)
                # print(color_now)
                # # print(suuji_now)
                input # htmlで作る際はこの仕切りはなくてもいい物です
                while answer_2 == 0:
                    print("ないのであれば n")
                    print(players_list[turn])
                    print(f"これに追加{deteru_card}")
                    answer = (input("追加で出すカードはありますか？"))
                    if players_list[turn][answer - 1] [1] == suuji_now:
                        purasu += 1
                        print(players_list[turn][answer - 1])
                        deteru_card = players_list[turn][answer - 1]
                        color_now = deteru_card[0]
                        suuji_now = deteru_card[1]
                        players_list[turn].pop(answer - 1)
                    elif answer == "n":
                        break
                    else:
                        print("もうないカードまたは間違っているカードを選択している場合があります")
                        input()

                break
            elif 0 < purasu:
                for i in range(purasu * 2):
                    card = random.choice(color_list)
                    card = card + random.choice(suuji_list)
                    players_list[turn].append(card)
                    print(players_list[turn][command - 1])
                    deteru_card = players_list[turn][command - 1]
                    color_now = deteru_card[0]
                    suuji_now = deteru_card[1]
                    players_list[turn].pop(command - 1)
                    # print(color_now)
                    # # print(suuji_now)
                    break
            else:
                print(players_list[turn][command - 1])
                deteru_card = players_list[turn][command - 1]
                color_now = deteru_card[0]
                suuji_now = deteru_card[1]
                players_list[turn].pop(command - 1)
                # print(color_now)
                # # print(suuji_now)
                input # htmlで作る際はこの仕切りはなくてもいい物です
                while answer_2 == 0:
                    print("ないのであれば n")
                    print(players_list[turn])
                    print(f"これに追加{deteru_card}")
                    answer = (input("追加で出すカードはありますか？"))
                    if answer == "n":
                        break
                    answer = int(answer)
                    if answer == "":
                        print("何も入っていません")

                    #作り途中！！！！！

                    if players_list[turn][answer - 1] [1] == suuji_now:
                        if players_list [turn][answer - 1][1] == "s":
                            ps += 1
                        if players_list [turn][answer - 1][1] == "r":
                            turn_2 = turn_2 * -1
                        print(players_list[turn][answer - 1])
                        deteru_card = players_list[turn][answer - 1]
                        color_now = deteru_card[0]
                        suuji_now = deteru_card[1]
                        players_list[turn].pop(answer - 1)
                    else:
                        print("もうないカードまたは間違っているカードを選択している場合があります")
                        input()
                
                break

        else:
            print("間違っています")
            print(players_list[turn])
            print(f"今のカードは,{deteru_card}")
    
    turn = (turn + turn_2) % ninzuu
    if ps <= 1:
        for i in range(ps):
            print(f"{ps}スキップしました")
            turn = (turn + turn_2) % ninzuu
        ps = 0
    print(f"次の相手は{names[turn]}")
    input()# 相手の手札が見えないようにターンが終わったときに仕切るボタン