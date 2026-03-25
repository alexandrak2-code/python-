Polzovatel="55"
if Polzovatel.isdigit():
    print ("it is number")
else: 
    print ("it is letter")

Chelovek="a"
if Chelovek.lower() in "aeyuio":
    print ("This is glasnye")
else:
    print ("This is soglasniye")

Sushestvo="hi"
if (len(Sushestvo)) > 10:
    print("LONG")
else:
    print("SHORT")

Human=input("write big or small letter.  ")
kopia=Human
if Human.lower()!=kopia:
    print("This is big letter")
else:
    print("this is small letter")