chislo=input()#
Summa=0
if int(chislo)>0:
    Summa=chislo
while chislo!="0": 
    print ("Write any number")
    Old_numb=int(chislo)#
    chislo=input()#
    if Old_numb!=int(chislo):
        if int(chislo)>0:
            Summa=int(Summa)+int(chislo)

if Summa>100:
    print ("you lose")
if Summa==100:
    print ("you win")
else:
    print("you lose")
print (Summa)