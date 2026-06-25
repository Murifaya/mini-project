
print("*" * 50)
print("*")
print("*", " " * 4, "welcome to my very first calculator")
print("*")
print("*" * 50) 
print("made by: Ryy :)")
print("cara penggunaan:")
print("1. pilih antara keempat operasi: tambah(+), kurang(-), kali(*), bagi(*)")
print("2. masukkan angka pertama dan kedua, kemudian hasil akan ditampilkan")
print("3. jika ingin keluar, input apa saja selain empat simbol tadi di kolom operasi atau tekan Ctrl+C di keyboard")

for i in range(1,3):
    print(" ")

while True:
    operasi = input("pilih operasi; (+), (-), (*), (/) : ")

    if operasi not in ["+", "-", "*", "/"]:
        break

    angka1 = int(input("masukkan angka pertama: "))
    angka2 = int(input("masukkan angka kedua: "))

    if operasi == "+":
        hasilplus = angka1 + angka2
        print(f"hasilnya adalah: {hasilplus}")  

    elif operasi == "-":
        hasilmin = angka1 - angka2
        print(f"hasilnya adalah: {hasilmin}")

    elif operasi == "*":
        hasilkali = angka1 * angka2
        print(f"hasilnya adalah: {hasilkali}")

    elif operasi == "/":
        hasilbagi = angka1 / angka2
        print(f"hasilnya adalah: {hasilbagi}")

   


    
        