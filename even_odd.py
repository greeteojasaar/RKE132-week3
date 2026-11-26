#Programm palub kasutajal sisestada arvu. Kasutaja sisestab arvu. 
#Programm määrab, kas arv on paaris või paaritu, ja annab vastava tagasiside.

#Modulus (%)

n = int(input("Sisesta täisarv: "))
# if n % 2 == 0:
#     print(f"{n} on paaris arv")
# else:
#     print(f"{n} on paaritu arv")    

#ternary operator
# print("paaris" if n % 2 == 0 else "paaritu")

match n % 2:
    case 0:
        print(f"{n} on paaris arv")
    case 1:
        print(f"{n} on paaritu arv")