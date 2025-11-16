#Karakteristik list
#Ordered/berurutan
#dapat di ubah
#Nilai bisa duplikat
#Index dimulai dari 0
list = ["a", "b", "c", "d"]

print(list)
print(list[1])
print(list[-1])

list.append("e")
print(list)

list.insert(2,"Test")
print(list)

#Delete berdasarkan index
list.pop(1)
print(list)

#Delete berdasarkan value
list.remove("a")
print(list)