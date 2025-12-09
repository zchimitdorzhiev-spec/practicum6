square = input()
x, y = square
if (ord(x) - 97 + int(y)) % 2 == 0:
    print('белый')
else:
    print('черный')