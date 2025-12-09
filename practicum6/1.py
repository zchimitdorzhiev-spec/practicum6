size = input()
x, y = map(int, size.split('x'))
if x or y < 6.5:
    print('нет')
else:
    print('да')