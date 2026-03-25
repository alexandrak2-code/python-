summa=0
while summa<100:
    print("write number")
    number=int(input())
    if number<=10 and number>=1:
        summa+=number
    else:
        print("change number")
if summa==100:
    print("you win!")
elif summa>100:
    print("you lose")




