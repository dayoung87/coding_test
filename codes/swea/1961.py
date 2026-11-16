# 1961. 숫자 배열 회전
"""
    문제 너무 불친절해요
    회전이라는 것도 이해하기 오래걸렸는데 저 충격과공포의 출력형식 뭐임??
    그래도 회전 자체는 이해하고 알아두면 좋을듯
"""

T = int(input())

for test_case in range(1, T+1):
    print(f"#{test_case}")
    N = int(input())
    arr = [list(map(int,input().split())) for _ in range(N)]
    
    arr_90 = [[0]*N for _ in range(N)]
    arr_180 = [[0]*N for _ in range(N)]
    arr_270 = [[0]*N for _ in range(N)]

    for x in range(N):
        temp = []
        for y in range(N):
            temp.append(arr[N-y-1][x])
        arr_90[x] = temp

    for x in range(N):
        temp = []
        for y in range(N):
            temp.append(arr_90[N-y-1][x])
        arr_180[x] = temp

    for x in range(N):
        temp = []
        for y in range(N):
            temp.append(arr_180[N-y-1][x])
        arr_270[x] = temp

    for y in range(N):
        print(
            ''.join(arr_90[y]),
            ''.join(arr_180[y]),
            ''.join(arr_270[y])
        )