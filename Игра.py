import random
Words=["Chear","Mom","Cucumber","Table","apple","Japan","Pizza","Ears"]
Choosen_word=random.choice(Words)
Limit=3
while Limit>0:
    if Limit==2:
        
        print("quantity of letters in word:",len(Choosen_word))
    elif Limit==1:

        print("First letter in chosen word:",Choosen_word[0])
    Slovo=input("Write word:   ")
    if Choosen_word==Slovo:
        print ("you win")
        break
    else:
      
        print ("you lose")
    Limit-=1
print(Choosen_word)
