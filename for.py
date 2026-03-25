a=" Hello  world  he he  "+" "
summa=0
for i in range(len(a)):
    if a[i]!=" "and a[i+1]==" ":
        summa=1+summa
print(summa)