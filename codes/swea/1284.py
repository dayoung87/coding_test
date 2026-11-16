# 1284. 수도 요금 경쟁
"""
    여러 변수 한번에 받을 때 꼭 리스트로 안받아도 됨!
    P, Q, R, S, W = map(int,input().split()) 으로 단순화 가능!
"""

T = int(input())
for test_case in range(1, T+1):
    inp = list(map(int,input().split()))
    P = inp[0]
    Q = inp[1]
    R = inp[2]
    S = inp[3]
    W = inp[4]

    A = W * P

    if W-R > 0:
        B = Q + ((W-R)*S)
    else:
        B = Q
    
    print(f"#{test_case} {min(A, B)}")