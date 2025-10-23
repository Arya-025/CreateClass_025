class karyawan :
    def __init__ (self, nama, jabatan, gaji :int) :
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji


    def tampilkan_info(self) :
        return f"nama : {self.nama}\njabatan = {self.jabatan}\ngaji = {self.gaji}"
    
    def naikkan_gaji(self, tambah:int) :
        self.gaji += tambah
    

try :

        nama =input("isikan nama : ")
        jabatan =input("isikan jabatan : ")
        gaji =int(input("isikan gaji : "))

    
        Karyawan1 = karyawan(nama=nama, gaji=gaji, jabatan=jabatan)

        print(Karyawan1.tampilkan_info())
        print("Gaji Awal")
        print(Karyawan1.gaji)
        print("Gaji Setelah Ditambah")
        Karyawan1.naikkan_gaji(200000)
        print(Karyawan1.gaji)

except ValueError :
        print("nilai gaji harus berupa angka")