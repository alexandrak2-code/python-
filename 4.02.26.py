Slovar={"Паша":[2,3,5,8,67],"Байден":[52,666,10],"Гогуль":[1,1,1,1],"Дональд":[2,4,4],"Тымуджин":[333,75,10]}
maximum=0
for i in Slovar:
    dop = sum(Slovar[i])
    Slovar[i] = dop
maximum = dop
for i in Slovar:
    if maximum<Slovar[i]:
        maximum=Slovar[i]
print (maximum)
for i in Slovar:
    if maximum==Slovar[i]:
        print (i)