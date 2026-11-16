# 1984. 중간 평균값 구하기

T = int(input())
for test_case in range(1, T+1):
    num = list(map(int, input().split()))
    total = 0
    m, n = num[0], num[0]

    for k in num:
        total += k
        if k>m:
            m = k
        if k<n:
            n = k
    ans = (total-n-m)/8
    print(f"#{test_case} {round(ans)}")