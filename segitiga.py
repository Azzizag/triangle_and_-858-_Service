def main(): #DZAKIEVGNII IMADUIZZA - 103012330023
    a = float(input("Masukkan nilai a: "))
    b = float(input("Masukkan nilai b: "))
    c = float(input("Masukkan nilai c: "))
    if a <= 0 or b <= 0 or c <= 0:
        print("Tidak ada segitiga")
    elif not segitiga(a, b, c):
        print("Tidak ada segitiga")
    elif samaSisi(a, b, c):
        print("Segitiga sama sisi")
    elif samaKaki(a, b, c):
        print("Segitiga sama kaki")
    elif sikuSiku(a, b, c):
        print("Segitiga siku-siku")
    else:
        print("Segitiga sembarang")

def sikuSiku(a, b, c):  #CELSYKA ZAHRA SABILA - 103012300144
    return a * a + b * b == c * c or a * a + c * c == b * b or b * b + c * c == a * a
def samaKaki(a, b, c):  #SAFIRA - 103012330038
    return a == b or b == c or a == c
def samaSisi(a, b, c):  #AZZIZ ABDUL GHOFUR - 103012300037
    return a == b == c
def segitiga(a,b,c):    #IRHAM KURNIA PUTRA 103012300483
    return a + b > c and a + c > b and b + c > a

main()


