summa = int(input("Введите стоимость часов: "))
silver = 96
gold = silver/16
silvercost = silver*48
goldcostall = summa - silvercost
goldcost = goldcostall//gold
print(round(goldcost))