# Array 대표문제 - Gravity

t = int(input())

for _ in range(t):  # 테스트 케이스
    # 변수 선언
    n, m = map(int, input().split())
    box = list(map(int, input().split()))
    ans = 0

    for i in range(n):
        temp = 0

        for j in range(i+1, n):
            if(box[i]>box[j]):
                temp += 1

        if(temp > ans):
            ans = temp

    print(ans)