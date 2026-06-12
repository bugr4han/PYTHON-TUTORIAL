# 7. İki farklı liste oluşturun ve bu listelerin kesişimini (ortak elemanlarını) bulan bir program yazın.

list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]

kesisim = []
for x in list1:
    for y in list2:
        if x == y:
            kesisim.append(x)
print(kesisim)
# ---------------------------------------------
set1 = set(list1)
set2 = set(list2)
kesisim2 = list(set1.intersection(set2))
print(kesisim2)
# ---------------------------------------------