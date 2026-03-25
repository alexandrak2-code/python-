"""Дан словарь с оценками ученика по предметам.
Посчитать среднюю оценку.."""
Slovar= {"Math":5,"english":3,"I§S":7}
peremennaya=0
prmn=0
for i in Slovar:
    peremennaya+=Slovar[i]
    prmn+=1
peremennaya/=prmn
print (int(peremennaya))

