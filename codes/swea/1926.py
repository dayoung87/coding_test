# 1926. 간단한 369게임
"""
    정수를 문자로 바꿔서 판단한다는 로직은 금방 떠올렸는데 중요한 문자화를 못시켜서 시간이 좀 걸렸음
    toString() 이건 자바였던가... 그렇구나...

    중간에 3 6 9 판단하는 부분이 좀 안예뻐서 찾아보니까
    if num[k] in ['3', '6', '9']
    이렇게 쓸 수 있다네 나중엔 이렇게 정리하기
"""
N = int(input())
for i in range(1, N+1):
    cnt = 0
    num = str(i)
    for k in range(len(num)):
        if num[k] == '3' or num[k] == '6' or num[k] == '9':
            cnt += 1
    if cnt > 0:
        while(cnt):
            print("-", end="")
            cnt -= 1
        print("", end=" ")
    else:
        print(i, end = " ")