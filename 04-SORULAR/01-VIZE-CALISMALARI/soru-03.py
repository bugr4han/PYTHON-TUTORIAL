# 3. 1 ile 100 arasındaki, 2’ye ve 5’e tam bölünebilen sayıları tek satırda listeleyin.
print([x for x in range(1,101) if x % 5 == 0 and x % 2 == 0])