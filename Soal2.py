#Nama: Gilang septian cahya saputra
#Nim: 301250022


# Runtunan Algoritma
# MASALAH:
#   Menghitung x^n (x pangkat n) tanpa menggunakan operator **
#   tapi menggunakan perkalian berulang secara rekursif.
#
# IDE DASAR:
#   x^n = x * x * x * ... (sebanyak n kali)
#   Artinya: x^n = x * x^(n-1)
#
# RUNTUNAN LANGKAH:
#   1. Terima input  : bilangan x dan pangkat n
#   2. Cek basis kasus (base case):
#        - Jika n == 0, maka hasil = 1
#          (karena bilangan apapun pangkat 0 = 1)
#   3. Jika bukan base case (kasus rekursif):
#        - Kembalikan x * pangkat(x, n-1)
#        - Artinya: kalikan x dengan hasil pangkat satu tingkat lebih kecil
#   4. Proses terus berulang hingga n mencapai 0 (base case)
#   5. Hasil akhir dikembalikan bertahap ke pemanggil sebelumnya
#
# CONTOH TRACE pangkat(2, 3):
#   pangkat(2, 3) -> 2 * pangkat(2, 2)
#   pangkat(2, 2) -> 2 * pangkat(2, 1)
#   pangkat(2, 1) -> 2 * pangkat(2, 0)
#   pangkat(2, 0) -> 1                  <-- base case tercapai
#   Kembali naik:
#   pangkat(2, 1) -> 2 * 1 = 2
#   pangkat(2, 2) -> 2 * 2 = 4
#   pangkat(2, 3) -> 2 * 4 = 8         <-- hasil akhir

def pangkat (x, n):
    if n == 0:
        return 1
    else:
        return x * pangkat(x, n - 1)
    
Angka = int(input("Masukkan angka: "))
Pangkat = int(input("Masukkan pangkat: "))
Hasil = pangkat(Angka, Pangkat)
print(f"{Angka} pangkat {Pangkat} adalah: {Hasil}")