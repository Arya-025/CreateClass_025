class persegiPanjang :

    def __init__(self, p, l) :
        self.p = p
        self.l = l

    def luasPersegiPanjang(self) :
        return self.p * self.l 

    def kelilingpersegiPanjang(self) :
        return 2 * (self.p + self.l)

    def _str_(self) :
        return f"Persegi panjang di buat dengan panjang = {self.p} dan lebar = {self.l}"

try :

    panjang = int(input("isikan panjang :"))
    lebar = int(input("isikan lebar :"))

    pp = persegiPanjang(panjang, lebar)

    luas = pp.luasPersegiPanjang()
    print(f"luas persegi panjang = {luas}")

    keliling = pp.kelilingpersegiPanjang()
    print(f"keliling persegi panjang = {keliling}")

except ValueError :
    print("input harus berupa angka")