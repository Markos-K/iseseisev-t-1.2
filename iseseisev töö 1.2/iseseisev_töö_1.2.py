from math import * #asendasin "import * from math"
print("Ruudu karakteristikud")
a=int(input("Sisesta ruudu külje pikkus => ")) #panin inputi ette int
S=pow(a, 2) # panin pow a**2 ette ja asendasin a**2 (a, 2)
print("Ruudu pindala", S) #panin ""
P=4*a
print("Ruudu ümbermõõt", P) #panin ""
di=a*math.sqr(2)
print("Ruudu diagonaal", round(di,2))
print()
print("Ristküliku karakteristikud"))
b=input("Sisesta ristküliku 1. külje pikkus => ")
c=input("Sisesta ristküliku 2. külje pikkus => ")
S=b*c
print("Ristküliku pindala", S) #parandasin ""
P=2(b+c)
print("Ristküliku ümbermõõt", P)
di=math.sqrt(b*2+c*2)
print("Ristküliku diagonaal", round(di)
print()
print("Ringi karakteristikud")
r=input(''Sisesta ringi raadiusi pikkus => ''))
d=2r
print("Ringi läbimõõt" d)
S=pi()*r*2
print("Ringi pindala", round(S))
C=2pi()*r
print("Ringjoone pikkus", round(C)