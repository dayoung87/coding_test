# 2444. 별 찍기 - 7

N = int(input())

for i in range(1, N):  # 위
    temp = " "*(N - i) + "*"*(i*2 - 1)
    print(temp)

for i in range(N, 0, -1):  # 아래
    temp = " "*(N - i) + "*"*(i*2 - 1)
    print(temp)