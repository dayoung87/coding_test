# 1945. 간단한 소인수분해

T = int(input())

for test_case in range(1, T+1):
    N = int(input())
    num = [2, 3, 5, 7, 11]
    ans = [0]*5

    while(N != 1):
        for i in range(5):
            if N % num[i] == 0:
                N //= num[i]
                ans[i] += 1

    print(f"#{test_case}", end=" ")
    for k in ans:
        print(f"{k}", end=" ")
    print()