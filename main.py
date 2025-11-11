from datetime import datetime
from bank.bank import Bank
from bank.rekening import RekeningBank

bank = Bank("Bank Mulia")
rek = RekeningBank("Budi", 100000)
bank.tambahRekening(rek)

def menu_bank():
    while True:
        print("\n=== SISTEM BANK ===")
        print("1. Info rekening")
        print("2. Setor saldo")
        print("3. Tarik saldo")
        print("4. Keluar")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            rek.info()

        elif pilih == "2":
            jumlah = int(input("Jumlah setor: "))

            if jumlah <= 0:
                print("Jumlah setor tidak boleh negatif atau nol.")
                continue

            rek.setor(jumlah)
            print(f"Setoran berhasil dicatat {datetime.now()}")

        elif pilih == "3":
            jumlah = int(input("Jumlah tarik: "))

            if jumlah <= 0:
                print("Jumlah tarik tidak boleh negatif atau nol.")
                continue

            rek.tarik(jumlah)
            print(f"Penarikan dicatat pada {datetime.now()}")

        elif pilih == "4":
            break

        else:
            print("Pilihan tidak valid.")

menu_bank()
