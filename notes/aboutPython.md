_Python 기본 문법 정리_

## 입력
### 띄어쓰기 기준 나누기
```py 
a, b = map(int, input().split())
```

split() 함수 사용

### list로 받기
``` py
inputs = list(map(int, input().split()))
```

list() 함수 사용

### 2중 list로 받기
``` py
arr = [list(map(int,input().split())) for _ in range(N)]
```

## 연산자
### in
특정 값이 포함되어 있는지 확인.

Boolean 값 리턴.

``` py
# 문자열에서 사용
word = "abcde"

print("c" in word)  # True
print("z" in word)  # False
print("cd" in word) # True
```
``` py
# 리스트에서 사용
wordList = ["a", "bc", "d"]

print("bc" in wordList)  # True
print("z" in wordList)  # False
```


## 수학
### 절대값
``` py
abs()
```

### 버림
```py
import math

math.floor()
```

### 올림
```py
import math

math.ceil()
```

### 반올림
```py
round()
```

### 진법 변환
```py
bin()   # 10진수 -> 2진수
oct()   # 10진수 -> 8진수
hex()   # 10진수 -> 16진수
```
``` py
format(42, 'b') # 10진수 -> 2진수
format(42, 'o')   # 10진수 -> 8진수
format(42, 'x')   # 10진수 -> 16진수
```

접두어 제외하여 출력

```py
int(k, n)   # n진수 -> 10진수
```

## 문자
### 아스키코드 구하기
``` py
ord()   # 문자 -> 아스키코드
chr()   # 아스키코드 -> 문자
```

### 숫자를 문자로 변환
```py
str(n)
```

### 특정 문자열 찾아 교체하기
원본 문자열은 변경되지 않음.
```py
word = "hello world"
result = word.replace("world", "python")
print(result)   # hello python
```
```py
# 교체 횟수 지정
word = "aaaa"
print(word.replace("a", "*", 2))    # **aa
```

## 자료 구조
### 집합
```py
num = set() # 빈 집합 생성
num = set([1, 2, 2, 3]) # 리스트 -> 집합 변환
```

``` py
num.add(3)  # 원소 하나 추가
num.update([1, 2, 3])   # 원소 N개 추가 
```

```py
num.remove(3)   # 원소 하나 삭제 (존재하지 않을 경우 KeyError)
num.discard(3)  # 원소 하나 삭제 (존재하지 않아도 오류 발생 안함)

num.clear() # 모든 원소 삭제
```

### 리스트
```py
arr = [0 for _ in range(10)]  # 리스트 기본값 초기화
arr = [[0]*N for _ in range(N)]   # 2중 리스트 기본값 초기화
```

```py
arr.append(4)   # 마지막에 원소 하나 추가
arr.extend(1, 2, 3) # 마지막에 원소 N개 추가
arr.insert(1, 10)   # 인덱스 1번에 10 추가
```

```py
arr.remove(2)   # 특정 값 삭제 (중복시 가장 앞에 있는 원소)
arr.pop(1)  # 인덱스 1번 값 삭제 (생략 가능)
arr.clear() # 전체 삭제
```

```py
arr.index(10)   # 값이 10인 인덱스 반환 (존재하지 않으면 ValueError)
arr.count(2)    # 값이 2인 요소 개수 반환
```

```py
# 원본 리스트 변경
arr.sort()  # 오름차순 정렬
arr.sort(reverse=True)  # 내림차순 정렬

# 새로운 리스트 생성
sorted(arr) # 오름차순 정렬
sorted(arr, reverse=True)   # 내림차순 정렬
```