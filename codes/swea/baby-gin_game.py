# Array 대표문제 - Baby-Gin game
"""
    카운팅 정렬 이라는 걸 배운 김에 개념을 활용해서 빈도수 기반 알고리즘을 작성함.
    근데 Baby-Gin 게임이 대체 뭐임 나 처음들어봐서 카드 중복 안된다는 것도 몰랐어
    그냥 두 조건 만족시키면 되는 걸로 이해하고 Boolean 썼는데...
    당연히 입력에 띄어쓰기로 구분이 되어있는 줄 알고 split() 썼는데 아니었더라
    입력 형태 잘 확인하자
"""

t = int(input())

for _ in range(t):
    # 변수 선언
    num = int(input())
    count = [0 for _ in range(10)]   # 10개 요소 0으로 초기화
    run = 0
    triplet = 0

    for i in range(6):  # 각 자리 숫자 갯수 카운팅
        count[num % 10] += 1
        num //= 10

    for i in range(10):
        if(count[i] >= 3):
            count[i] -= 3
            triplet += 1

        if(i+2 < 10 and count[i] >= 1 and count[i+1] >= 1 and count[i+2] >= 1):
            count[i] -= 1
            count[i+1] -= 1
            count[i+2] -= 1
            run += 1

    if triplet + run == 2:
        print("Baby Gin")
    else:
        print("Lose")

"""
26.11.08

for _ in range(t):  # 테스트 케이스
    # 변수 선언
    run = False
    triplet = False
    inp = []
    count = [0 for _ in range(10)]   # 10개 요소 0으로 초기화

    num = int(input())

    for i in range(6):  # 각 자릿수 추출
        inp.append(num%10)
        num //= 10


    for i in range(6):
        count[inp[i]] += 1
        if(count[inp[i]]>=3):
            triplet = True

    for i in range(9, 1, -1):
        if(count[i] and count[i-1] and count[i-2]):
            run = True

    if(triplet & run):
        print("Baby Gin")
    else:
        print("Lose")
"""

