
def main(): # CELSYKA ZAHRA SABILA - 103012300144
    while True:
        pulsa = 100000
        x = input()
        if x == "*858#":
            tsel(pulsa)

def tsel(pulsa): # AZZIZ ABDUL GHOFUR - 103012300037
    showMenu()
    pilihan = int(input("Pilih menu: "))
    if pilihan == 1:
        tfPulsa(pulsa)


def tfPulsa(pulsa): # DZAKIEVGNII IMADUIZZA - 103012330023
    nomor = int(input("Silahkan masukkan nomor tujuan Transfer Pulsa: "))
    jumlah = int(input("Silahkan masukkan jumlah: "))
    print(f"Anda akan Transfer pulsa ke {nomor} sejumlah {jumlah}")
    print(" 1. Ya\n 9. Back\n 0. Home")
    pilihan = int(input("Pilih menu: "))
    if pilihan == 1: # IRHAM KURNIA PUTRA 103012300483
        if jumlah > pulsa:
            print("Transfer pulsa gagal. Pulsa anda tidak cukup")
        else:
            pulsa -= jumlah
            print("Transfer pulsa berhasil")
    elif pilihan == 9:
        tsel()
    elif pilihan == 0:
        tsel()


def showMenu(): # SAFIRA - 103012330038
    print("1. Transfer Pulsa")
    print("2. Masa Aktif")
    print("3. Minta Pulsa")
    print("4. Auto TP")
    print("5. Delete Auto TP")
    print("6. List Auto TP")
    print("7. Cek Kupon TP")
main()