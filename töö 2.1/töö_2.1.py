#ül1
eesnimi=input("Siseta oma eesnimi")
if eesnimi.lower() == "juku":
    print("Lähme kinno Juku.")
    if eesnimi.isupper: "JUKU"
    print("Ära karju, Juku!")
else:
    print("Täna kinno ei minda")

vanus=input("Sisesta oma vanus")
if not vanus.isdigit():
    print("Palun sisesta kehtiv vanus täisarvuna")
    vanus = int(vanus)
    #alla 6 tasuta
    #6-14 lastepilet
    #15-65 täispilet
    #üle 65 sooduspilet
    #alla 0 või üle 100 viga anmetes
    if vanus < 0 or vanus > 100:
        print("Viga andmetes: vanus peab olema vahemikus 0-100")
    elif vanus < 6:
        print("Saad pileti tasuta!")
    elif vanus <= 14:
        print("Teil on täishind")
    elif vanus <= 65:
        print("Teil on sooduspilet")
    else:
        print("Kinno ei saa")

#ül2
