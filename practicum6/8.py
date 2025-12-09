num = int(input())
k = []
for i in range(201):
    if i < 10:
        k.append(i)
    elif i < 100:
        k.extend([i // 10, i % 10])
    else:
        k.extend([i // 100, (i // 10) % 10, i % 10])
print(k[num - 1])