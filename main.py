#1
def tashqi_f():
    def ichki_f():
        print("Salom")
    ichki_f()
tashqi_f()

#2
a=int(input("Uchburchak 1-tomonini kiriting: "))
b=int(input("Uchburchak 2-tomonini kiriting: "))
c=int(input("Uchburchak 3-tomonini kiriting: "))
perimetr=lambda a,b,c: (a+b+c)/2
p=perimetr(a,b,c)
s=lambda a,b,c,p: (p*(p-a)*(p-b)*(p-c))**0.5
print(s(a,b,c,p))
#3
raqamlar = [3,6,3-6,-5]
musbatlar = list(filter(lambda n: n >= 0, raqamlar))
print(musbatlar)

#4
alfabet = ['a', 'b', 'c', 'd']
katta_alfabet = list(map(lambda harf: harf.upper(), alfabet))
print(katta_alfabet)

#5
ism_royxati = ["Jasmina","Zilola","Zebo"]
uzunlik_boyicha = sorted(ism_royxati, key=lambda ism: len(ism))
print(uzunlik_boyicha)