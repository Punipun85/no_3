from .transaksi import Transaksi

class RekeningBank:
    def __init__(self, pemilik, saldo_awal=0):
        self.pemilik = pemilik
        self.saldo = saldo_awal
        self.riwayat = []

    def setor(self, jumlah):
        if jumlah <= 0:
            print("Jumlah tidak valid.")
            return
        self.saldo += jumlah
        self.riwayat.append(Transaksi("SETOR", jumlah))

    def tarik(self, jumlah):
        if jumlah <= 0:
            print("Jumlah tidak valid.")
            return
        if jumlah > self.saldo:
            print("Saldo tidak cukup.")
            return
        self.saldo -= jumlah
        self.riwayat.append(Transaksi("TARIK", jumlah))

    def info(self):
        print("=" * 30)
        print(f"PEMILIK: {self.pemilik}")
        print(f"SALDO: Rp {self.saldo}")
        print("RIWAYAT TRANSAKSI:")
        for trx in self.riwayat:
            print(f"- {trx.tipe}: Rp{trx.jumlah}")
        print("=" * 30)
