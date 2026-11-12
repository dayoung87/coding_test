# 1979. 어디에 단어가 들어갈 수 있을까
"""
    가로 세로 나눠서 개수를 세어보자는 아이디어는 괜찮았으나, 디테일이 부족했다.
    함수 써서 중복 부분 최소화도 가능할 거 같긴 한데 조금 더 숙달되면 한번 해보는걸로
"""

T = int(input())

for test_case in range(1, T + 1):
    inp = list(map(int,input().split()))
    N = inp[0]
    K = inp[1]
    arr = [list(map(int,input().split())) for _ in range(N)]
    cnt = 0
    
    # 가로줄 확인
    for y in range(N):
        tmp = 0
        for x in range(N):
            if arr[y][x] == 1:
                tmp += 1
            else:
                if tmp == K:
                    cnt += 1
                tmp = 0
        if tmp == K:
            cnt += 1
            
     # 세로줄 확인
    for x in range(N):
        tmp = 0
        for y in range(N):
            if arr[y][x] == 1:
                tmp += 1
            else:
                if tmp == K:
                    cnt += 1
                tmp = 0
        if tmp == K:
            cnt += 1
            
    print(f"#{test_case} {cnt}")