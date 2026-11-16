# 2005. 파스칼의 삼각형
"""
    아이디어는 좋았는데 구현 실력이 부족했다.
"""

T = int(input())
for test_case in range(1, T+1):
    print(f"#{test_case}")
    N = int(input())
    arr = [[0]*(N+1) in range(N)]
    arr[0][1] = 1
    print("1")

    for y in range(1, N):
        for x in range(1, N+1):
            arr[y][x] = arr[y-1][x-1] + arr[y-1][x]
            if arr[y][x] > 0 :
                print(f"{arr[y][x]}", end=" ")
        print()
