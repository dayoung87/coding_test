# 1983. 조교의 성적 매기기
"""
    열심히 버블정렬 구현했는데 파이썬에는 리스트를 알아서 정렬해주는 내장함수가 있었다는 걸 까먹었다.
    보니까 값으로 인덱스를 구할 수도 있었음... 난 헛수고 했던거임
    등급 인덱스를 rank//(N//10)로 구했는데,
    이는 전체 학생을 N개의 그룹으로 나누고(분모) rank가 어느 그룹에 속하는 지 구하면 됨(분자)
    사실 아직 완벽히 이해는 못했지만 다시 풀어보면 괜찮을지도
"""




"""
T = int(input())

for test_case in range(1, T+1):
    N, K = map(int, input().split())
    grade = [0]*N

    for i in range(N):
        a, b, c = map(int, input().split())
        grade[i] = (a*0.35) + (b*0.45) + (c*0.20)

    score = grade[K-1]

    for i in range(N-1):
        for j in range(i+1, N):
            if grade[i] < grade[j]:
                temp = grade[i]
                grade[i] = grade[j]
                grade[j] = temp

    rank = grade.index[score]

    grades = ["A+", "A0", "A-", "B+", "B0", "B-", "C+", "C0", "C-", "D0"]

    ans = grades[rank // (n // 10)]

    print(f"#{test_case} {ans}")
"""