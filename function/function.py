#Function without argument
def luas_segitiga():
    alas = 10
    tinggi = 5
    luas = alas * tinggi / 2
    return luas

#  a = luas_segitiga()

#Function with argument
def luas_persegi_panjang(panjang, lebar):
    luas_persegi_panjang = panjang * lebar
    return luas_persegi_panjang

a = luas_persegi_panjang(20,5)
b = luas_persegi_panjang(10,5)


total = a + b
print(total)