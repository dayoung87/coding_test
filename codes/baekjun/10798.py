# 10798. 세로읽기
"""
    입력 크기(N): 15*5 <= 100 이므로 O(n^4) 가능
    => O(1)로 풀이함.
"""
wordList = ["." for _ in range(5)]

for i in range(5):
    word = input()
    wordList[i] = word + (".")*(15-len(word))

for x in range(15):
    for y in range(5):
        if (wordList[y][x] != "."):
            print(wordList[y][x], end="")
