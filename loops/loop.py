# While loops: ketika looping tidak di ketahui berapa kali perulangannya
print("Ini While Loops")
i = 1

while i < 6:
    print(i)
    i += 1

print("\nIni For Loops")
# For: Ketika looping sudah di ketahui berapa kali perulangannya
bahasa = ["Indonesia", "Inggris", "Malaysia", "China"]
i = 0

for i in bahasa:
    print(i)

for i in range(1,5):
    print(i)
    
while i < len(bahasa):
    print(i)
    if bahasa[i] == "Malaysia":
        print(bahasa[i])
        i += 1