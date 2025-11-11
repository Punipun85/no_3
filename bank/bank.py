class Bank:
    def __init__(self, namaBank):
        self.namaBank = namaBank
        self.daftarRekening = []

    def tambahRekening(self, rekening):
        self.daftarRekening.append(rekening)

    def cariRekening(self, nama):
        for r in self.daftarRekening:
            if r.pemilik.lower() == nama.lower():
                return r
        return None
