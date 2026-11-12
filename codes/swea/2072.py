# 2072 홀수만 더하기

T = int(input())

for test_case in range(T):
    num = list(map(int, input().split()))
    sum = 0

    for i in num:
        if(i%2==1):
            sum += i
    print(f"#{test_case+1} {sum}") 