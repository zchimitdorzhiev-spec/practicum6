q_quartals = input()
N, M = map(int, q_quartals.split('x'))
K = int(input())
if K % N == 0 or K % M == 0:
    print('успешно')
else:
    print('неосуществимо')