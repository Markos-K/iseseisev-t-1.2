from math import * #asendasin "import * from math"
print("Ruudu karakteristikud")
a=int(input("Sisesta ruudu külje pikkus => ")) #panin inputi ette int
S=pow(a, 2) # panin pow a**2 ette ja asendasin a**2 (a, 2)
print("Ruudu pindala", S) #panin ""
P=4*a
print("Ruudu ümbermõõt", P) #panin ""
di=a*sqrt(2) #eemaldasin math.
print("Ruudu diagonaal", round(di,2))
print()
print("Ristküliku karakteristikud") #eemaldasin lisa ) lõpust
b=int(input("Sisesta ristküliku 1. külje pikkus => ")) #panin int()
c=int(input("Sisesta ristküliku 2. külje pikkus => ")) #panin int()
S=(b*c) #panin b*c () sisse
print("Ristküliku pindala", S) #parandasin ""
P=2*(b+c) # panin 2 ja (b+c) vahele *
print("Ristküliku ümbermõõt", P)
di=sqrt(b*2+c*2) #eemaldasin math. 
print("Ristküliku diagonaal", round(di)) #lisasin lõppus )
print()
print("Ringi karakteristikud")
r=int(input("Sisesta ringi raadiusi pikkus => ")) #panin int( ja panin ""
d=2*r #lisasin * 2 ja r vahele
print("Ringi läbimõõt", d)
S=pi*(r**2) #võtsin pi() ja r*2 ning asendasin neid
print("Ringi pindala", round(S))
C=2*pi*r #võtsin 2pi() ja asendasin 2*pi*r
print("Ringjoone pikkus", round(C)) #lisasin lõppu )
