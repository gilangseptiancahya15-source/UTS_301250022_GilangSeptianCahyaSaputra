#Nama: Gilang septian cahya saputra
#Nim: 301250022

# Runtunan Algoritma
# 1. Tentukan basis kasus (base case):
#    - Jika bilangan n < 10 (hanya 1 angka), kembalikan n itu sendiri.
# 2. Tentukan kasus rekursif (recursive case):
#    - Ambil angka terakhir : n % 10
#    - Sisa bilangan        : n // 10  (buang digit terakhir)
#    - Jumlahkan angka terakhir dengan hasil rekursif dari sisa bilangan
# 3. Contoh trace untuk n = 123:
#    jumlah_angka(123) = (123 % 10) + jumlah_angka(12)
#                     =  3          + (12 % 10) + jumlah_angka(1)
#                     =  3          +  2        + 1   <- base case
#                     =  6

def jumlah_angka (n):
    if n < 10:
        return n
    else:
        return (n % 10) + jumlah_angka(n // 10)
    
angka = int(input("Masukkan angka: "))
hasil = jumlah_angka(angka)
print("Jumlah angka:", hasil)