# 1959. 두 개의 숫자열
"""
    최대한 변수 안쓰고 기존 주어진 걸로만 해결하려 했다가 꼬였다.
    for문 반복횟수에 유의할 것!
"""

T = int(input())

for test_case in range(1, T+1):
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))

    if len(A) > len(B):
        ARR = A
        arr = B
    else:
        ARR = B
        arr = A
    
    ans = 0
    for i in range(len(ARR)-len(arr)+1):
        temp = 0
        for x in range(len(arr)):
            temp += arr[x] * ARR[x+i]
        ans = max(ans, temp)
    print(f"#{test_case} {ans}")