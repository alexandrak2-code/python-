import time
start = time.time()
a = " Hello computer mama papa computes "*10000000
kolichestvo = 0
Soboleznovania = []
word = ""

for i in range(len(a)):
    if a[i] != " ":
        word += a[i]
    elif word != "":
        Soboleznovania.append(word)
        kolichestvo += 1
        word = ""

'''print("Количество слов:", kolichestvo)
print("Слова:", Soboleznovania)

for w in Soboleznovania:
    print(w, "-", len(w), "букв")'''
maximum = 0
for i in Soboleznovania:
    if len(i) > maximum: 
        maximum = len(i)
for i in Soboleznovania:
    if len(i) == maximum:
        print(i)
end = time.time()
print (end-start)