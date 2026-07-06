print("welcome to Russian Roullette")


import random
while True:
  peluru = random.randrange(1, 6)



  taruh = int(input("masukkan angka dari 1 - 6: "))

  if taruh == peluru:
    print("MAMPUS MENINGGAL")
    break
  
  else:
    print("kamu lolos")
  
  hasil = random.randrange(1, 6)
  musuh = print("musuhmu memilih", hasil)
  
  if hasil == peluru:
    print("MUSUH MATI, KAMU MENANG")
    break
  
  else:
    print("musuhmu lolos")