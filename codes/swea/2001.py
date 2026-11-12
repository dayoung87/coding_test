# 2001. 파리 퇴치
"""
    설마 4중 for문이 맞을 줄이야...
    2차원 배열 입력받는 법을 잊어서 조금 고생했다.
    나중에 다시 풀어보면 좋을 것 같다.
"""

T = int(input())

for test_case in range(1, T+1):
    N, M = map(int, input().split())
    max = 0
    arr = [list(map(int,input().split())) for _ in range(N)]

    for y in range(N-M+1):
        for x in range(N-M+1):
            sum = 0
            for i in range(M):
                for j in range(M):
                    sum += arr[y+j][x+i]
            if sum > max:
                max = sum
    print(f"#{test_case} {max}")