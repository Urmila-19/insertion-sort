num = [3, 4, 1, 2, 5]
n = len(num)
for i in range(n):
    key = num[i]
    j = i - 1
    while j >= 0 and num[j] > key:
        num[j + 1] = num[j]
        j -= 1
    num[j + 1] = key
print("Insertion:", num)
