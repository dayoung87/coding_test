# 1204. [S/W 문제해결 기본] 1일차 - 최빈수 구하기
"""
    for _ in range(list) 형태는 불가능하다.
    아이템을 꺼내는 방식이거나, len() 함수로 길이를 구해서 반복하거나.
"""


T = int(input())

for _ in range(T):
    test_case = int(input())
    score = list(map(int,input().split()))
    grade = [0 for _ in range(100)]
    sel = 0

    for i in score:
        grade[i] += 1

    for i in range(len(grade)):
        if(grade[i] <= grade[sel]):
            sel = i

    print(f"{test_case} {sel}")