K = int(input())
found = False
for i in range(K // 7 + 1):
    if (K - 7 * i) >= 0 and (K - 7 * i) % 5 == 0:
        found = True
        break

print("Да" if found else "Нет")