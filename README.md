ㅇ# 조현우 202630233


## 최근날짜가 맨 위에 올라오게
[260910 2주차](#9월-10일-2주차-강의-내용) | [261112 11주차](#11월-12일-강의필기-및-정리) | [261119 12주차](#11월-19일-강의-필기-및-정리) | [261126 13주차](#11월-26일-강의-정리필기는-틀린부분이-다소-있어서-넣지-않았지만-아-폴더와-같은-폴더의-파일인-261126-1과-261126-2와-261126-3에서-확인할-수-있다) [261203 14주차](#12월-3일-강의-정리필기는-틀린부분이-있어서-넣지-않았음-하지만-이-폴더-안에-sort.py-파일에-적어두었음-수업-내용을-놓쳐서-교재로-대체함)

## 12월 3일 강의 정리(필기는 틀린부분이 있어서 넣지 않았음. 하지만 이 폴더 안에 sort.py 파일에 적어두었음, 수업 내용을 놓쳐서 교재로 대체함.)

## 정렬의 기본
정렬(Sort): 데이터를 일정한 순서대로 나열하는 것. 데이터를 찾거나 사용할 때 편리하다.

1.오름차순(Ascending Sort): 작은 값부터 큰 값 순으로 정렬.
2.내림차순(Descending Sort): 큰 값부터 작은 값 순으로 정렬.

정렬 알고리즘의 종류
선택 정렬, 삽입 정렬, 버블 정렬, 퀵 정렬.
알고리즘마다 속도, 구현 난이도, 메모리 사용량이 다르다.

## 선택 정렬(Selection Sort)
남은 데이터 중 가장 작은 값을 찾아 앞에 배치하는 것을 반복하는 정렬 방식이다.

### 최솟값의 위치 찾기
```python
def findMinIdx(ary):
    minIdx = 0
    for i in range(1, len(ary)):
        if ary[minIdx] > ary[i]:
            minIdx = i
    return minIdx

testAry = [55, 88, 33, 77]
minPos = findMinIdx(testAry)
print('최솟값 -->', testAry[minPos])
```
1.minIdx에 첫 번째 데이터의 위치인 0을 넣는다.
2.i는 1부터 배열의 마지막 위치까지 반복한다.
3.현재 최솟값보다 i번째 값이 작으면 minIdx를 i로 변경한다.
4.비교가 끝나면 최솟값 자체가 아닌 최솟값의 위치를 반환한다.

예시: 55와 88 비교(유지) → 55와 33 비교(위치 2로 변경) → 33과 77 비교(유지).
반환값은 2이고 출력값은 33이다.

SELF STUDY 11-1: 최댓값의 위치를 찾도록 수정하기.

### 배열의 크기
```python
ary = [None for _ in range(3)]
ary[0] = 100
ary[1] = 200
ary[2] = 300
```
미리 3개의 공간을 만들어 값을 넣는 방식이다.

```python
ary = []
ary.append(100)
ary.append(200)
ary.append(300)
```
빈 배열에 append()로 값을 추가하면 크기가 자동으로 늘어난다. 교재에서는 파이썬의 리스트를 배열이라고 부른다. 연결 리스트와는 다른 것이다.

### 선택 정렬 구현
```python
def findMinIdx(ary):
    minIdx = 0
    for i in range(1, len(ary)):
        if ary[minIdx] > ary[i]:
            minIdx = i
    return minIdx

before = [188, 162, 168, 120, 50, 150, 177, 105]
after = []
print('정렬 전 -->', before)
for _ in range(len(before)):
    minPos = findMinIdx(before)
    after.append(before[minPos])
    del(before[minPos])
print('정렬 후 -->', after)
```
1.before는 정렬 전 배열, after는 정렬된 값을 넣을 배열이다.
2.findMinIdx()로 before의 최솟값 위치를 찾는다.
3.after의 맨 뒤에 최솟값을 추가한다.
4.before에서 해당 값을 삭제한다. 삭제하면 뒤의 값들이 앞으로 당겨진다.
5.처음 배열의 크기만큼 반복한다. range는 반복 시작 전에 만들어지므로 before의 길이가 줄어도 처음 정한 횟수만큼 반복한다.

정렬 후: [50, 105, 120, 150, 162, 168, 177, 188]
before는 빈 배열이 된다.

### 두 변수 값 교환
A가 100, B가 200일 때 A = B를 먼저 하면 기존 A값이 사라지므로 임시 변수에 저장한다.
```python
temp = A
A = B
B = temp
```
파이썬에서는 다음과 같이 한 줄로 교환할 수도 있다.
```python
A, B = B, A
```

### 개선된 선택 정렬
배열을 2개 만들지 않고 하나의 배열에서 최솟값과 현재 위치의 값을 교환한다.
사이클: 바깥 반복문이 한 번 실행되는 과정. 데이터가 n개라면 n-1번 진행한다. 마지막 값은 자동으로 정렬되기 때문이다.

예시(키 순서): 나, 엄마, 해피, 누나
1.사이클1(i=0): 전체에서 가장 작은 해피를 찾아 나와 교환한다. → 해피, 엄마, 나, 누나
2.사이클2(i=1): 해피를 제외하고 가장 작은 나를 찾아 엄마와 교환한다. → 해피, 나, 엄마, 누나
3.사이클3(i=2): 남은 엄마와 누나를 비교해 교환한다. → 해피, 나, 누나, 엄마

```python
def selectionSort(ary):
    n = len(ary)
    for i in range(0, n-1):
        minIdx = i
        for k in range(i+1, n):
            if ary[minIdx] > ary[k]:
                minIdx = k
        tmp = ary[i]
        ary[i] = ary[minIdx]
        ary[minIdx] = tmp
    return ary

dataAry = [188, 162, 168, 120, 50, 150, 177, 105]
print('정렬 전 -->', dataAry)
dataAry = selectionSort(dataAry)
print('정렬 후 -->', dataAry)
```
1.n은 배열의 길이, i는 이번 사이클에서 정렬할 위치이다.
2.range(0, n-1)은 0부터 n-2까지 반복한다. n이 4라면 i는 0, 1, 2이다.
3.minIdx = i로 남은 데이터 중 맨 앞의 위치를 최솟값 위치로 지정한다.
4.k는 i+1부터 n-1까지 이동하며 최솟값을 찾는다.
5.안쪽 반복문이 끝난 후 ary[i]와 ary[minIdx]를 교환한다. 비교할 때마다 교환하는 것이 아니다.
6.모든 사이클이 끝나면 정렬된 배열을 반환한다.

### 선택 정렬 성능
데이터가 4개일 때 i=0이면 3번, i=1이면 2번, i=2이면 1번 비교한다. 총 6번이다.
데이터가 n개라면 비교 횟수는 (n-1)+(n-2)+...+1이다.
1부터 n까지의 합은 n(n+1)/2이고, 여기에 n-1을 대입하면 n(n-1)/2가 된다.
빅오 표기법에서는 최고차항만 남기고 계수를 제외하므로 O(n²)이다.
데이터가 많아질수록 비교 횟수가 제곱에 비례하여 증가한다. 이미 정렬되어 있어도 교재의 코드는 비교 횟수가 같다.

## 삽입 정렬(Insertion Sort)
이미 정렬된 데이터 중에서 새로운 데이터가 들어갈 위치를 찾아 삽입하는 정렬 방식이다.
예시: 아빠를 먼저 넣고, 할머니를 아빠 앞에 넣고, 엄마를 할머니와 아빠 사이에 넣는 방식이다.

### 삽입 위치 찾기
1.빈 배열이면 0번 위치에 삽입한다.
2.삽입할 값보다 큰 값이 있으면 처음 만나는 큰 값의 바로 앞에 삽입한다.
3.큰 값이 없으면 배열의 맨 뒤에 삽입한다.

```python
def findInsertIdx(ary, data):
    findIdx = -1
    for i in range(0, len(ary)):
        if ary[i] > data:
            findIdx = i
            break
    if findIdx == -1:
        return len(ary)
    else:
        return findIdx

print(findInsertIdx([], 55))
print(findInsertIdx([33, 77, 88], 55))
print(findInsertIdx([33, 55, 77, 88], 100))
```
ary는 이미 정렬된 배열이고 data는 삽입할 값이다.
findIdx의 -1은 아직 위치를 찾지 못했다는 표시이다.
처음으로 data보다 큰 값을 만나면 위치를 저장하고 break로 반복문을 종료한다.
끝까지 못 찾으면 len(ary)를 반환한다. 빈 배열의 길이는 0이므로 첫 번째 위치가 된다.
출력 결과는 차례대로 0, 1, 4이다.

### insert()
insert(위치, 값): 지정한 위치에 값을 삽입한다. 기존 값은 뒤로 밀린다.
```python
testAry = [33, 77, 88]
testAry.insert(1, 55)
```
결과: [33, 55, 77, 88]
빈 배열에 insert(0, 55)를 하면 [55]가 되고, 위 결과에 insert(4, 100)을 하면 맨 뒤에 100이 추가된다.

### 삽입 정렬 구현
```python
def findInsertIdx(ary, data):
    findIdx = -1
    for i in range(0, len(ary)):
        if ary[i] > data:
            findIdx = i
            break
    if findIdx == -1:
        return len(ary)
    else:
        return findIdx

before = [188, 162, 168, 120, 50, 150, 177, 105]
after = []
print('정렬 전 -->', before)
for i in range(len(before)):
    data = before[i]
    insPos = findInsertIdx(after, data)
    after.insert(insPos, data)
print('정렬 후 -->', after)
```
1.before의 값을 앞에서부터 하나씩 data에 넣는다.
2.after에서 data가 들어갈 위치를 찾아 insPos에 넣는다.
3.after의 해당 위치에 data를 삽입한다.
선택 정렬의 기본 코드와 달리 before에서 값을 삭제하지 않는다.
정렬 후: [50, 105, 120, 150, 162, 168, 177, 188]
SELF STUDY 11-2: 0~200 사이의 숫자 10개를 랜덤하게 생성하고 내림차순으로 정렬하기.

### 효율적인 삽입 정렬
배열 하나를 사용하며 정렬 범위를 앞에서부터 하나씩 늘린다. 사이클마다 뒤에서 앞으로 인접한 두 값을 비교한다.
예시: 나, 엄마, 해피, 누나
1.사이클1: 나와 엄마 비교(유지).
2.사이클2: 엄마와 해피 교환 → 나와 해피 교환. 결과는 해피, 나, 엄마, 누나.
3.사이클3: 엄마와 누나 교환 → 나와 누나 비교(유지) → 해피와 나 비교(유지).
최종 결과: 해피, 나, 누나, 엄마.

```python
def insertionSort(ary):
    n = len(ary)
    for end in range(1, n):
        for cur in range(end, 0, -1):
            if ary[cur-1] > ary[cur]:
                ary[cur-1], ary[cur] = ary[cur], ary[cur-1]
    return ary

dataAry = [188, 162, 168, 120, 50, 150, 177, 105]
print('정렬 전 -->', dataAry)
dataAry = insertionSort(dataAry)
print('정렬 후 -->', dataAry)
```
1.end는 이번 사이클의 마지막 위치이다. 첫 번째 값은 이미 정렬된 것으로 보므로 1부터 시작한다.
2.cur는 end부터 1까지 1씩 감소한다. 0은 포함하지 않는다.
3.cur-1은 현재 위치 바로 앞이다. 앞의 값이 현재 값보다 크면 두 값을 교환한다.
4.end가 증가할 때마다 정렬할 범위가 넓어진다.
교재의 이 코드는 교환이 필요 없어도 안쪽 반복문을 계속 실행한다. 비교 횟수는 n(n-1)/2이며 O(n²)이다.

## 기본 정렬 알고리즘의 응용
### 평균값과 중앙값
평균값: 모든 값의 합을 데이터 개수로 나눈 값.
중앙값: 데이터를 정렬한 후 가운데에 위치한 값. 비정상적으로 크거나 작은 값의 영향을 평균보다 적게 받는다.
예시: [7, 5, 11, 6, 9, 80000, 10, 6, 15, 12]
정렬 후: [5, 6, 6, 7, 9, 10, 11, 12, 15, 80000]
```python
moneyAry = [7, 5, 11, 6, 9, 80000, 10, 6, 15, 12]
moneyAry = selectionSort(moneyAry)
print('용돈 중앙값 -->', moneyAry[len(moneyAry)//2])
```
앞에서 정의한 selectionSort()를 사용한다.
//는 정수 나눗셈으로, 양수에서는 소수점 아래를 버린 몫을 구한다.
10//2는 5이고 인덱스 5의 값은 10이다.
참고(교재와 일반적인 정의의 차이): 교재 코드는 짝수 개일 때 가운데 두 값 중 뒤의 값을 선택한다. 일반적인 중앙값은 가운데 두 값의 평균이므로 이 예시에서는 9.5이다. 교재 본문에 나온 9만원과 코드 결과 10은 서로 다르다.

### 파일 이름 정렬
```python
import os

fnameAry = []
folderName = 'C:/Windows/System32'
for dirName, subDirList, fnames in os.walk(folderName):
    for fname in fnames:
        fnameAry.append(fname)
print(len(fnameAry))
```
os.walk()는 지정한 폴더와 하위 폴더를 탐색한다.
dirName은 현재 폴더 경로, subDirList는 하위 폴더 이름 목록, fnames는 파일 이름 목록이다.
파일 이름을 fnameAry에 하나씩 추가하고 len()으로 개수를 확인한다. 교재의 결과는 9593개이며 컴퓨터마다 다르다.

```python
import os

def makeFileList(folderName):
    fnameAry = []
    for dirName, subDirList, fnames in os.walk(folderName):
        for fname in fnames:
            fnameAry.append(fname)
    return fnameAry

def insertionSort(ary):
    n = len(ary)
    for end in range(1, n):
        for cur in range(end, 0, -1):
            if ary[cur-1] < ary[cur]:
                ary[cur-1], ary[cur] = ary[cur], ary[cur-1]
    return ary

fileAry = []
fileAry = makeFileList('C:/Program Files/Common Files')
fileAry = insertionSort(fileAry)
print('파일명 역순 정렬 -->', fileAry)
```
오름차순 삽입 정렬과 비교하면 if문의 부등호 방향만 반대이다. 큰 문자열을 앞으로 보내 내림차순으로 정렬한다.
교재는 파일명과 확장명 정렬을 언급하지만 사진 속 코드는 파일 이름 전체를 비교한다. 확장명만 따로 정렬하는 코드는 확인되지 않는다.

## 고급 정렬
데이터가 적으면 정렬 방식에 따른 차이가 작지만, 데이터가 많으면 정렬에 걸리는 시간을 고려해야 한다.

### 버블 정렬(Bubble Sort)
앞에서부터 인접한 두 값을 비교하여 큰 값을 뒤로 보내는 정렬 방식이다.
한 사이클이 끝날 때마다 남은 데이터 중 가장 큰 값이 맨 뒤에 자리 잡는다. 따라서 다음 사이클에서는 이미 정렬된 뒤쪽 값을 제외한다.
데이터가 n개라면 기본 방식은 n-1번의 사이클을 진행한다.

예시: 나, 엄마, 해피, 누나
1.사이클1: 나와 엄마 비교(유지), 엄마와 해피 교환, 엄마와 누나 교환. → 나, 해피, 누나, 엄마
2.사이클2: 나와 해피 교환, 나와 누나 비교(유지). → 해피, 나, 누나, 엄마
3.사이클3: 해피와 나 비교(유지). 정렬 완료.

p.430의 코드 부분은 사진에서 잘려 있어 아래 코드는 확인된 그림의 원리를 바탕으로 보완한 예시이다.
```python
def bubbleSort(ary):
    n = len(ary)
    for end in range(n-1, 0, -1):
        for cur in range(0, end):
            if ary[cur] > ary[cur+1]:
                ary[cur], ary[cur+1] = ary[cur+1], ary[cur]
    return ary
```
end는 이번 사이클의 마지막 위치이다. cur는 0부터 end-1까지 증가한다. cur+1은 바로 뒤의 위치이다.
앞의 값이 뒤의 값보다 크면 교환한다. end가 감소할 때마다 비교 범위가 줄어든다.
기본 버블 정렬의 비교 횟수는 n(n-1)/2이고 O(n²)이다.

### 버블 정렬의 특이점
한 사이클 동안 자리 바꿈이 한 번도 발생하지 않았다면 이미 정렬된 상태이므로 남은 사이클을 진행할 필요가 없다.
교재 예시에서는 8개 데이터 중 아빠만 중간에 있고 나머지는 정렬되어 있다. 사이클1에서 4번 교환하여 아빠가 맨 뒤로 이동하고, 사이클2에서 교환이 없으므로 종료할 수 있다.

p.432의 본문과 코드는 사진에 나오지 않아 아래 코드는 p.431의 설명을 바탕으로 보완한 예시이다.
```python
def bubbleSort(ary):
    n = len(ary)
    for end in range(n-1, 0, -1):
        changed = False
        for cur in range(0, end):
            if ary[cur] > ary[cur+1]:
                ary[cur], ary[cur+1] = ary[cur+1], ary[cur]
                changed = True
        if not changed:
            break
    return ary
```
changed는 이번 사이클에서 교환이 있었는지 기록한다. 사이클마다 False로 초기화하고 교환하면 True로 변경한다. 끝까지 False라면 반복을 종료한다.
보충: 이미 정렬된 경우 n-1번 비교하고 끝나므로 O(n), 최악의 경우 O(n²)이다.
SELF STUDY 12-1: 랜덤 숫자 20개를 생성해 내림차순으로 정렬하고 정렬에 사용된 횟수를 출력하기(사진의 실행 예시는 오름차순으로 보임).

### 퀵 정렬(Quick Sort)
기준값(pivot)을 하나 선택한 후 기준보다 작은 그룹과 큰 그룹으로 나누고, 각 그룹에서 같은 과정을 재귀 호출로 반복하는 정렬 방식이다.
기준값은 어떤 위치의 데이터로 정해도 되지만 교재에서는 중간에 위치한 데이터를 기준으로 선택한다.
데이터가 없거나 하나뿐인 그룹은 더 이상 정렬할 필요가 없다.

1.전체 데이터에서 할머니를 기준으로 선택한다.
왼쪽 그룹: 누나, 동생, 나, 해피 / 오른쪽 그룹: 아빠, 엄마, 할아버지.
2.왼쪽 그룹에서 동생을 기준으로 나눈다. 왼쪽은 해피, 오른쪽은 나와 누나이다. 오른쪽 그룹에서 나를 기준으로 다시 나누면 누나만 오른쪽에 남는다.
왼쪽 그룹 정렬 결과: 해피, 동생, 나, 누나.
3.오른쪽 그룹에서 엄마를 기준으로 나눈다. 왼쪽은 비고 오른쪽에는 아빠와 할아버지가 남는다. 아빠를 기준으로 다시 나누면 할아버지가 왼쪽에 남는다.
오른쪽 그룹 정렬 결과: 엄마, 할아버지, 아빠.
4.정렬된 왼쪽 그룹 + 기준값 + 정렬된 오른쪽 그룹을 합친다.
최종 결과: 해피, 동생, 나, 누나, 할머니, 엄마, 할아버지, 아빠.

퀵 정렬의 전체 구현 코드는 p.437 이후에 나오므로 이번 사진 범위에는 포함하지 않았다.

## 정렬 방식 차이(복습용)
선택 정렬: 남은 데이터 전체에서 최솟값을 찾은 뒤 앞의 값과 교환한다. 앞쪽부터 정렬이 확정된다.
삽입 정렬: 이미 정렬된 앞쪽 범위에 다음 값을 알맞게 삽입한다. 정렬 범위가 점점 넓어진다.
버블 정렬: 앞에서부터 인접한 값을 비교하여 큰 값을 뒤로 보낸다. 뒤쪽부터 정렬이 확정된다.
퀵 정렬: 기준값을 중심으로 그룹을 나누고 각 그룹을 재귀적으로 정렬한다.


## 11월 26일 강의 정리(필기는 틀린부분이 다소 있어서 넣지 않았지만, 이 폴더와 같은 폴더의 파일인 261126-1과 261126-2와 261126-3에서 확인할 수 있다.)
교재 p.362~381<br>

## 재귀 호출의 기본(p.362~367)
재귀 호출(Recursion)은 함수가 자기 자신을 다시 호출하는 것이다.<br>
예:마주 보는 거울, 안에 같은 모양의 인형이 들어있는 마트료시카.<br>
교수님께서는 마트료시카는 예시가 되기엔 거리가 멀다고 하셨다.(비슷하지 않음)<br>
상자 안에 상자가 여러 개 있을 때 마지막 상자까지 열고 반지를 넣은 다음, 열었던 순서와 반대로 상자를 닫는 과정과 비슷하다.<br>

### 재귀 호출의 작동
```python
def openBox():
    print('종이 상자를 엽니다')
    openBox()

openBox()
```
1.openBox()를 호출하면 상자를 연다는 문장을 출력한다.<br>
2.함수 안에서 openBox()를 다시 호출한다.<br>
3.종료 조건이 없으므로 계속 호출하다가 파이썬의 재귀 호출 한도를 넘으면 RecursionError가 발생한다.<br>
재귀 호출에는 호출을 멈추는 조건이 필요하다.<br>

### 반환 조건 추가
```python
def openBox():
    global count
    print('종이 상자를 엽니다.')
    count -= 1
    if count == 0:
        print('반지를 넣고 반환합니다.')
        return
    openBox()
    print('종이 상자를 닫습니다.')

count = 10
openBox()
```
1.count는 남은 상자의 개수이고 global은 함수 밖의 count를 사용하기 위한 것이다.<br>
2.상자를 열 때마다 count를 1 감소시킨다.<br>
3.count가 0이면 반지를 넣고 return으로 현재 함수의 실행을 끝낸다.<br>
4.이전에 호출했던 함수로 돌아가 openBox() 다음에 있는 상자 닫기 문장을 실행한다.<br>
5.처음 호출했던 곳까지 역순으로 돌아간다.<br>
예:count가 3이면 3→2→1→0으로 감소한다. 세 번째 호출에서 return하고 두 번째, 첫 번째 호출의 남은 코드를 실행한다.<br>
이 코드에서는 마지막 호출이 바로 return하므로 상자 열기는 10번, 닫기 출력은 9번이다.<br>
재귀 호출마다 실행 중인 함수의 정보가 따로 저장되며, 호출한 함수가 끝날 때까지 이전 함수는 기다린다.<br>

## 재귀 호출 작동 방식의 이해(p.368~373)
### 숫자 합계 내기
반복문과 재귀 함수 모두 1부터 10까지의 합을 구할 수 있다.<br>
반복문을 이용한 구현<br>
```python
sumValue = 0
for n in range(10, 0, -1):
    sumValue += n
print('10+9+...+1 =', sumValue)
```
range(10, 0, -1)은 10부터 1까지 1씩 감소한다. 0은 포함되지 않는다.<br>
sumValue에 n을 계속 더하면 55가 된다.<br>

재귀 함수를 이용한 구현<br>
```python
def addNumber(num):
    if num <= 1:
        return 1
    return num + addNumber(num-1)

print(addNumber(10))
```
1.10까지의 합은 10+9까지의 합으로 나눌 수 있다.<br>
2.num이 1보다 크면 num-1을 전달해 자기 자신을 호출한다.<br>
3.num이 1이 되면 1을 반환한다.<br>
4.반환된 값에 각 호출에서 가지고 있던 num을 더해 이전 함수로 반환한다.<br>
호출 순서:10→9→8→7→6→5→4→3→2→1<br>
반환되는 값:1→3→6→10→15→21→28→36→45→55<br>
예:addNumber(5)는 5+addNumber(4)를 계산하기 위해 addNumber(4)의 반환을 기다린다. 마지막에 5+10=15를 반환한다.<br>
이 예제는 양의 정수를 대상으로 한다.<br>
SELF STUDY 10-1:두 숫자를 입력받아 두 숫자 사이의 합계를 구한다. 입력 순서가 바뀌어도 결과가 같아야 한다.<br>

### 팩토리얼 구하기
팩토리얼(Factorial)은 특정 양의 정수부터 1까지 곱하는 것이다.<br>
예:5! = 5×4×3×2×1 = 120, 10! = 3628800<br>
반복문을 이용한 구현<br>
```python
factValue = 1
for n in range(10, 0, -1):
    factValue *= n
print('10*9*...*1 =', factValue)
```
곱셈이므로 초기값을 1로 설정한다. 0으로 설정하면 계속 0이 된다.<br>

재귀 함수를 이용한 구현<br>
```python
def factorial(num):
    if num <= 1:
        return 1
    return num * factorial(num-1)

print('\n10! =', factorial(10))
```
숫자 합계와 작동 방식은 같지만 더하는 대신 곱한다.<br>

### 팩토리얼 호출 및 반환 과정 출력
```python
def factorial(num):
    if num <= 1:
        print('1 반환')
        return 1
    print('%d * %d! 호출' % (num, num-1))
    retVal = factorial(num-1)
    print('%d * %d!(=%d) 반환' % (num, num-1, retVal))
    return num * retVal

print('\n5! =', factorial(5))
```
1.num에 5를 전달하고 5부터 2까지 호출 문장을 출력하면서 재귀 호출한다.<br>
2.num이 1이 되면 1을 반환한다.<br>
3.retVal은 다음에 호출한 함수가 반환한 값을 저장하는 변수이다.<br>
4.num이 2인 함수부터 차례대로 곱셈하고 반환한다.<br>
num=2, retVal=1 → 2 반환<br>
num=3, retVal=2 → 6 반환<br>
num=4, retVal=6 → 24 반환<br>
num=5, retVal=24 → 120 반환<br>
5.처음 호출한 factorial(5)가 120을 반환하면 print에서 출력한다.<br>
%d는 정수가 들어갈 위치이고 뒤의 % (num, num-1, retVal)은 순서대로 값을 넣는다.<br>

## 재귀 호출의 연습(p.374~378)
### 우주선 발사 카운트다운
```python
def countDown(n):
    if n == 0:
        print('발사!!')
    else:
        print(n)
        countDown(n-1)

countDown(5)
```
1.n이 0이 아니면 n을 출력하고 n-1로 다시 호출한다.<br>
2.n이 0이면 발사!!를 출력하고 함수가 끝난다.<br>
출력 순서:5→4→3→2→1→발사!!<br>
재귀 호출 전에 print를 실행하므로 숫자가 감소하는 순서대로 출력된다.<br>

### 별 모양 출력하기
```python
def printStar(n):
    if n > 0:
        printStar(n-1)
        print('★' * n)

printStar(5)
```
1.n이 0보다 크면 n-1로 재귀 호출한다.<br>
2.n이 0이면 if문을 실행하지 않고 함수가 끝난다.<br>
3.이전 함수로 돌아가 별을 n개 출력한다.<br>
출력 결과:<br>
★<br>
★★<br>
★★★<br>
★★★★<br>
★★★★★<br>
문자열에 숫자를 곱하면 그 숫자만큼 문자열이 반복된다.<br>
카운트다운과 달리 재귀 호출 후에 print를 실행하므로 반환되는 순서(1→5)대로 출력된다.<br>

### 구구단 출력하기
```python
def gugu(dan, num):
    print('%d x %d = %d' % (dan, num, dan*num))
    if num < 9:
        gugu(dan, num+1)

for dan in range(2, 10):
    print('## %d단 ##' % dan)
    gugu(dan, 1)
```
1.dan은 구구단의 단, num은 곱할 숫자이다.<br>
2.for문으로 2단부터 9단까지 반복한다.<br>
3.각 단마다 num을 1로 전달한다.<br>
4.dan과 num을 곱한 값을 출력하고 num이 9보다 작으면 num+1로 재귀 호출한다.<br>
5.num이 9가 되면 출력 후 더 이상 호출하지 않고 종료한다.<br>
SELF STUDY 10-2:각 단이 세로로 나란히 나오도록 출력하는 코드로 수정한다.<br>

### N제곱 계산하기
```python
tab = ''
def pow(x, n):
    global tab
    tab += '    '
    if n == 0:
        return 1
    print(tab + '%d*%d^(%d-%d)' % (x, x, n, 1))
    return x * pow(x, n-1)

print('2^4')
print('답 -->', pow(2, 4))
```
1.x는 밑, n은 지수이다.<br>
2.tab은 출력할 때 들여쓰기할 공백을 저장한다. 호출할 때마다 공백 4칸을 추가한다.<br>
3.n이 0이면 1을 반환한다.<br>
4.n이 0이 아니면 n-1로 재귀 호출하고 반환된 값에 x를 곱한다.<br>
호출 순서:2의 4제곱→3제곱→2제곱→1제곱→0제곱<br>
반환되는 값:1→2→4→8→16<br>
여기서 ^는 출력용 문자이다. 파이썬에서 실제 거듭제곱 연산자는 **이다. 이 코드는 0 이상의 정수 지수를 대상으로 한다.<br>

### 배열의 합 계산하기
```python
import random

def arySum(arr, n):
    if n <= 0:
        return arr[0]
    return arySum(arr, n-1) + arr[n]

ary = [random.randint(0, 255) for _ in range(random.randint(10, 20))]
print(ary)
print('배열 합계 -->', arySum(ary, len(ary)-1))
```
1.random.randint(10, 20)으로 배열의 크기를 10~20개 중 무작위로 정한다.<br>
2.random.randint(0, 255)로 각 칸에 0~255 사이의 정수를 저장한다.<br>
3.arr은 배열, n은 현재 계산할 인덱스이다. 마지막 인덱스는 len(ary)-1이다.<br>
4.n이 0이면 첫 번째 값 arr[0]을 반환한다.<br>
5.n이 0보다 크면 n-1로 재귀 호출하고 반환된 값에 arr[n]을 더한다.<br>
예:배열이 [5, 3, 7, 2, 1]이라면 인덱스 4→3→2→1→0 순으로 호출한다.<br>
반환되는 값:5→8→15→17→18<br>
실제 실행 결과는 랜덤으로 생성한 값에 따라 달라진다. 이 코드는 비어 있지 않은 배열을 대상으로 한다.<br>

### 피보나치 수
피보나치 수(Fibonacci Numbers)는 첫 값이 0, 두 번째 값이 1이고 이후부터 앞의 두 값을 더해서 만드는 수열이다.<br>
예:0, 1, 1, 2, 3, 5, 8, 13, 21, 34<br>
```python
def fibo(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibo(n-1) + fibo(n-2)

print('피보나치 수 --> 0 1', end=' ')
for i in range(2, 20):
    print(fibo(i), end=' ')
```
1.n은 피보나치 수의 위치(0부터 시작)이다.<br>
2.n이 0이면 0, 1이면 1을 반환한다.<br>
3.그 외에는 앞의 두 위치를 각각 재귀 호출하여 반환값을 더한다.<br>
4.for문으로 2번 위치부터 19번 위치까지 출력한다.<br>
예:fibo(4)는 fibo(3)+fibo(2)이고, 각각 2와 1을 반환하므로 결과는 3이다.<br>
앞선 예제와 달리 한 함수에서 재귀 호출을 두 번 하므로 같은 값이 여러 번 계산될 수 있다.<br>

## 재귀 호출의 응용(p.379~381)
### 회문 판단하기
회문(Palindrome)은 앞에서 읽어도 뒤에서 읽어도 같은 단어나 문장이다.<br>
예:level, kayak, radar, 기러기, 일요일, 주유소의 소유주<br>
교재에서는 대소문자를 구분하지 않고 공백이나 특수문자를 제외한다고 설명한다.<br>
1.문자열의 첫 글자와 마지막 글자를 비교한다.<br>
2.두 글자가 다르면 회문이 아니다.<br>
3.두 글자가 같으면 양쪽 글자를 제외하고 남은 문자열을 다시 비교한다.<br>
4.남은 글자가 1개 이하라면 회문이다.<br>
예:reaver → eave → av에서 a와 v가 다르므로 회문이 아니다.<br>
예:kayak → aya → y에서 글자가 1개 남으므로 회문이다.<br>
```python
def palindrome(pStr):
    if len(pStr) <= 1:
        return True
    if pStr[0] != pStr[-1]:
        return False
    return palindrome(pStr[1:len(pStr)-1])

strAry = ['reaver', 'kayak', 'Borrow or rob', '주유소의 소유주', '야 너 이번 주 주번이 너야', '살금 살금']

for testStr in strAry:
    print(testStr, end='--> ')
    testStr = testStr.lower().replace(' ', '')
    if palindrome(testStr):
        print('O')
    else:
        print('X')
```
1.pStr은 회문인지 확인할 문자열이다.<br>
2.len(pStr)은 문자열의 길이이다.<br>
3.pStr[0]은 첫 글자, pStr[-1]은 마지막 글자이다.<br>
4.pStr[1:len(pStr)-1]은 첫 글자와 마지막 글자를 제외한 문자열이다. 슬라이싱의 끝 인덱스는 포함하지 않는다.<br>
5.lower()로 소문자로 바꾸고 replace(' ', '')로 공백을 제거한다.<br>
6.함수가 True를 반환하면 O, False를 반환하면 X를 출력한다.<br>
참고:교재의 실제 코드는 일반 공백만 제거하며 특수문자까지 제거하지는 않는다.<br>

### 프랙탈 그리기
프랙탈(Fractal)은 작은 부분이 전체와 비슷한 기하학적 형태이다.<br>
자기 유사성(Self Similarity):부분을 확대하면 전체와 같거나 비슷한 모양이 나타나는 성질이다.<br>
예:나뭇가지, 번개, 강줄기, 나뭇잎, 산호초, 눈 결정.<br>
같은 모양을 더 작은 크기로 반복하는 특성이 있어 재귀 호출을 활용할 수 있다.<br>



---

## 11월 19일 강의 필기 및 정리
그래프는 여러 노드가 서로 연결된 자료구조 이다.<br>
트리도 그래프의 일종이다.<br>
하위 노드방향으로만 이어지는 트리와 달리 그래프는 여러 노드가 연결되어있을 수 있다.<br>

트리에서 노드에 해당하는 용어가 그래프의 정점이다.<br>
정점을 연결하는 선은 간선(edge)이다<br>
그래프는 정점과 간선의 집합이다.<br>
그래프에서 정점은 V(Vertex), 간선은 E(Edge), 그래프는 G(graph)로 표현한다.<br>
## 방향 그래프
그래프의 간선에 방향이 있어 방향 그래프이다.<br>
화살표로 간선을 표시한다.<br>
무방향 그래프와 정점 집합에서 차이가 없다.(간선이 화살표인것만 다르다)<br>
```
V(G1) = {A, B, C, D}
V(G2) = {A, B, C, D}
```
하지만 간선집합에서 차이가 있다. 방향그래프의 간선은 연결하는 두 점을 <>꺾쇠괄호로 묶어 표현한다.<br>
예: 정점A와 B의 간선을 <A, B>로 나타낸다.<br>
바향 간선에서 <A, B>와 \<B, A\>는 서로 다르므로 둘 다 표기한다.<br>
```
E(G3) = {<A, B>, <A, C>, <D, A>, <D, C>}
E(G4) = {<A, B>, <C, B>, <C, D>}
```
## 무방향 그래프
정점 집합은 V(G)로, 간선집합은E(G)로 표기한다.<br>
```
V(G1) = {A, B, C, D}
V(G2) = {A, B, C, D}
```
모양은 다르지만 정점 집합은 동일하다.<br>

무방향 그래프에선 간선은 연결하는 두 정점을 ()괄호로 표현한다.<br>
예:정점 A와 정점B의 간선을(A, B) 이렇게 적는다.<br>

무방향 그래프라 방향이 없어서 중복되는 간선은 생략한다.<br>
```
E(G1) = {(A, B), (A, C), (A, D), (B, C), (C,D)}
E(G2) = {(A, B), (B, D), (D, C)}
```

정점집합이 같더라도 어떻게 간선으로 연결하는지에 따라 간선집합의 표현이 달라질 수 있다.<br>
## 가중치 그래프
앞선 방향, 무방향 그래프에서는 가중치가 모두 1로 동일해 표시하지 않았다.<br>
간선에 가중치가 부여되면 더 적은 수(비용)의 간선을 선택해서 갈수 있다는 차이가 있다.<br>

## 그래프 순회
그래프의 모든 정점을 한번씩 방문하는것을 그래프 순회라고 함<br>
## 깊이 우선 탐색
방문하지 않은 한 쪽방향으로 계속 파고든 다음, 길이 없으면 왔던길을 다시 되돌아 나온다.<br>
깊이 우선 선택에선, 간선이 연결되었다고 해서 무조건 그 연결된 간선으로 검색하는 것은 아니다.<br>

## 그래프의 인접 행렬 표현

인접행렬은 정방형으로 구성된 행렬로 정점이 4개인 그래프는 4*4 인접 행렬로 표현한다.<br>
인접행렬 표의 왼쪽에는 출발점, 위쪽에는 도착점이다.<br>
연결되었다면1, 연결되지 않았다면 0으로 표시한다.<br>
자기 자신은 연결할 수 없으므로 0이된다.<br>
## 무방향 그래프 인접 행렬 표현
무방향 그래프에서는 도착점, 출발점이 겹치더라도 표현한다.<br>
예: (헷깔리지 않기위해 겹치더라도 모두 적었다.)<br>
G1 = {(A, B), (A, C), (A, D), (B, A), (B, C), (C, B), (C, A), (C, D), (D, A), (D, C)}<br>
이걸 표로 인접행렬 표현 표로 나타내면, <br>
\ | A | B | C | D <br>
A | 0 | 1 | 1 | 1 <br>
B | 1 | 0 | 1 | 0 <br>
C | 1 | 1 | 0 | 1 <br>
D | 1 | 0 | 1 | 0 <br>
이렇다.
무방향 그래프는 출발점과 도착점을 바꾸어도 결과가 같기 때문에<br>
(예: 출발점 B를 기준으로 해도 B-C, B-A간선이 연결되고, 도착점 B를 기준으로 해도 B-A, B-C로 두 간선은 동일하다.)<br>
그래서 무방향 그래프 인점행렬은 대각선(0이 적힌, 자기자신이라 만나지 않는 간선들을 이은 선)을 기준으로 서로 대칭된다는 특성이 있다.<br>

## 방향 그래프 인접 행렬 표현
E(G3) = {<A, B>, <A, C>, <D, A>, <D, C>}
\ | A | B | C | D <br>
A | 0 | 1 | 1 | 0 <br>
B | 0 | 0 | 0 | 0 <br>
C | 0 | 0 | 0 | 0 <br>
D | 1 | 0 | 1 | 0 <br>
무방향 그래프와 달리 대칭되지 않는다. 도착점과 출발점을 바꾸어도 결과가 같지 않기 떄문이다.<br>
이것으로 <A, B>와 <B, A>는 다르다는것을 알 수 있다.

## 그래프의 정점 생성
아래 코드에서 self.SIZE는 생성될 그래프 크기고, self.graph는 0으로 초기화된 2차원 배열이다. self.SIZE가 3이면 3x3크기의 0으로 초기화된 2차원 배열형태의 인접 행렬이 생성된다. Graph에 4를 넣었으니 G1은 4X4크기의 초기화된 그래프가 된다..
```python
class graph:
    def __init__(self, size):
        self.SIZE = size
        self.graph = [[0 for _ in range(size)] for _ in range(size)]
G1 = Graph(4)
```
 
## 그래프의 정점 연결
```python
G1 = graph(4)
G1.graph[0][1] = 1
G1.graph[0][2] = 1
G1.graph[0][3] = 1
G1.graph[1][0] = 1
G1.graph[1][2] = 1
G1.graph[2][0] = 1
G1.graph[2][1] = 1
G1.graph[2][2] = 1
G1.graph[3][0] = 1
G1.graph[3][2] = 1
```
이것은 아래와 같다.
\ | A | B | C | D <br>
A | 0 | 1 | 1 | 1 <br>
B | 1 | 0 | 1 | 0 <br>
C | 1 | 1 | 0 | 1 <br>
D | 1 | 0 | 1 | 0 <br>
## 그래프 개선
출력과 주석빼고는 한글로 하지말기(변수명, 함수명, 클래스명 등)<br>

## 깊이 우선 탐색의 구현
깊이 우선 탐색을 구현하려면 스택을 사용해야 한다.(왔던길로 되돌아가야 하기 떄문에)<br>
방문한 정점을 푸시해놓고, 방문할 곳이 막다른 곳이라면 스택에서 팝하는 방식을 사용한다.<br>
그렇게 해서 기존에 방문했는지에 대한 여부도 저장할 수있다.<br>
간략화 하기위해 별도의 top을 사용하지 않는다.대신, append()로 푸시, pop()으로 팝하고, len()으로 스택 길이를 확인하여 0이면 스택이 빈 것으로 처리한다.<br>
visitedAry 배열에 방문 정점을 저장해서 visitedAry 배열에 해당 정점이 있다면 방문한 적이 있는것으로 처리한다.<br>
방문한 적이 있는 노드라면 다시 방문하지 않는다.[참고](#깊이-우선-탐색)<br>
그리고 방문 기록 visitedAry배열을 출력할 때는 알파벳으로 출력하도록 변경할 것이다. 다음 예에서 ord('A')는 문자 A를 해당숫자(65)로 변경한다. 65+0=65이며 다시 chr(65)는 65에 해당하는 문자 A를 출력한다.
```python
for i in visitedAry :
    print(chr(ord('A')+i), end = ' ')
```
### 첫번째 정점 방문
현재 정점인 current변수에 정점 A(번호 0)을 대입한다. 그런 다음 정점 A를 스택에 푸시하고 방문기록에 추가한다.
```python
current = 0
stack.append(current)
visitedAry.append(current)
visited
```
### 정점 C 방문
### 정점 B 방문
### 되돌아오는 이동
### 정점 D 방문
### 되돌아오는 이동
### 되돌아오는 이동
## 11월 21일 강의 필기 및 정리
교재 329~333쪽, 337~349쪽 사진을 바탕으로 정리했다.<br>

## 깊이 우선 탐색의 구현
깊이 우선 탐색(DFS)은 방문하지 않은 정점으로 계속 이동하다가 더 갈 곳이 없으면 이전 정점으로 돌아가 다른 길을 찾는 방법이다.<br>
간선이 연결되어 있어도 이미 방문한 정점이면 다시 방문하지 않는다.<br>

### 준비할 것
1.스택(stack): 방문 경로를 기억하고 되돌아갈 때 사용한다.<br>
2.방문 기록(visitedAry): 이미 방문한 정점을 저장한다.<br>
3.current: 현재 정점 번호다.<br>
4.next: 다음에 방문할 정점 번호다. 없으면 None이다.<br>
5.인접 행렬: 현재 정점과 다른 정점이 연결됐는지 확인한다. 1이면 연결, 0이면 연결되지 않음이다.<br>

스택은 마지막에 넣은 것을 먼저 꺼내는 LIFO 구조라서 되돌아갈 때 편리하다.<br>
별도의 top을 사용하지 않고 append()로 넣고, pop()으로 꺼내며, len()으로 스택이 비었는지 확인한다.<br>

```python
stack = []
stack.append(1)        # 스택에 1 추가
value = stack.pop()   # 마지막 값 꺼내기
if len(stack) == 0:
    print('스택이 비었음')
```

visitedAry는 스택과 다르다. 스택에서 정점을 꺼내더라도 visitedAry에는 방문 기록이 남는다.<br>
정점 번호는 A=0, B=1, C=2, D=3으로 사용한다.<br>

```python
visitedAry = []
visitedAry.append(0)  # A 방문
visitedAry.append(1)  # B 방문
if 1 in visitedAry:
    print('B는 이미 방문함')
```

교재 사진에는 위 조건에서 A를 방문했다고 출력하는 부분이 있지만, 1번 정점은 B이므로 B가 맞다.<br>
방문 기록을 알파벳으로 출력할 때는 ord()로 A를 숫자 65로 바꾸고 chr()로 다시 문자로 바꾼다.<br>

```python
for i in visitedAry:
    print(chr(ord('A') + i), end=' ')
```

### 깊이 우선 탐색 단계별 과정
교재의 그래프는 A-C, A-D, B-C, C-D가 연결된 무방향 그래프다.<br>

| 출발점 / 도착점 | A | B | C | D |
|---|---|---|---|---|
| A | 0 | 0 | 1 | 1 |
| B | 0 | 0 | 1 | 0 |
| C | 1 | 1 | 0 | 1 |
| D | 1 | 0 | 1 | 0 |

정점 번호가 작은 것부터 연결 여부를 확인하므로 A에서는 C를 먼저 선택한다.<br>

0.첫 번째 정점 방문<br>
A(번호 0)를 current로 정하고 스택과 방문 기록에 넣는다.<br>

```python
stack = []
visitedAry = []
current = 0
stack.append(current)
visitedAry.append(current)
```

1.정점 C 방문<br>
A행을 0번부터 확인하면 C열에서 처음 1을 찾는다. C를 current로 바꾸고 스택과 방문 기록에 넣는다.<br>

```python
next = None
for vertex in range(4):
    if G1.graph[current][vertex] == 1:
        next = vertex
        break
current = next
stack.append(current)
visitedAry.append(current)
```

2.정점 B 방문<br>
C와 연결된 정점 중 A는 이미 방문했다. 다음으로 찾은 B를 방문한다. 스택은 A, C, B이고 방문 기록도 A, C, B다.<br>
방문한 정점을 건너뛰는 조건이 필요하다.<br>

```python
next = None
for vertex in range(4):
    if G1.graph[current][vertex] == 1:
        if vertex in visitedAry:
            pass
        else:
            next = vertex
            break
if next is not None:
    current = next
    stack.append(current)
    visitedAry.append(current)
```

3.되돌아오는 이동<br>
B는 C와 연결되어 있지만 C는 이미 방문했다. 새로운 정점이 없으므로 B를 스택에서 꺼내고 C로 돌아간다. 방문 기록에서는 B를 지우지 않는다.<br>

```python
if next is not None:
    current = next
    stack.append(current)
    visitedAry.append(current)
else:
    current = stack.pop()
```

4.정점 D 방문<br>
C에서 아직 방문하지 않은 D를 찾아 이동한다. 방문 기록은 A, C, B, D가 된다.<br>

5.되돌아오는 이동<br>
D에 연결된 A와 C는 모두 방문했으므로 D에서 C로 돌아간다.<br>

6.되돌아오는 이동<br>
C에도 남은 미방문 정점이 없으므로 A로 돌아간다. A의 다른 연결 정점인 D도 이미 방문했으므로 탐색을 끝낸다.<br>

방문 순서: A → C → B → D<br>
되돌아가는 이동까지 포함한 경로: A → C → B → C → D → C → A<br>
스택은 되돌아가면서 줄어들지만 방문 기록은 A, C, B, D로 남는다.<br>

### DFS 반복문의 핵심
1.현재 정점과 연결된 정점을 찾는다.<br>
2.이미 방문했다면 건너뛴다.<br>
3.방문하지 않은 정점을 찾으면 current로 바꾸고 스택과 방문 기록에 추가한다.<br>
4.찾지 못하면 스택에서 꺼내 이전 정점으로 돌아간다.<br>
5.스택이 빌 때까지 반복한다.<br>

```python
while len(stack) != 0:
    next = None
    for vertex in range(4):
        if G1.graph[current][vertex] == 1:
            if vertex in visitedAry:
                pass
            else:
                next = vertex
                break

    if next is not None:
        current = next
        stack.append(current)
        visitedAry.append(current)
    else:
        current = stack.pop()
```

## 그래프의 응용: 친구가 연결되는지 확인
비상 연락망에서 모임 대표인 문별부터 출발해 화사에게 연락이 닿는지 확인하는 문제다.<br>
직접 연결되지 않아도 다른 친구를 거쳐 도달할 수 있으면 연결된 것으로 본다.<br>
사진에는 모든 친구가 연결된 그래프와, 화사가 떨어져 연결이 끊긴 그래프가 나온다.<br>

### 연결 관계
정점 번호: 문별=0, 솔라=1, 휘인=2, 쯔위=3, 선미=4, 화사=5<br>
화사가 떨어진 예제의 간선은 문별-솔라, 문별-휘인, 솔라-쯔위, 휘인-쯔위, 쯔위-선미다.<br>
무방향 그래프이므로 간선의 양쪽 방향을 모두 1로 저장한다.<br>

```python
gSize = 6
G1 = Graph(gSize)
G1.graph[0][1] = 1; G1.graph[1][0] = 1
G1.graph[0][2] = 1; G1.graph[2][0] = 1
G1.graph[1][3] = 1; G1.graph[3][1] = 1
G1.graph[2][3] = 1; G1.graph[3][2] = 1
G1.graph[3][4] = 1; G1.graph[4][3] = 1
```

문별에서 DFS를 시작해 visitedAry에 화사(번호 5)가 있으면 연결된 것이고, 없으면 연결되지 않은 것이다.<br>

### findVertex() 함수
findVertex(g, findVtx)는 그래프 g에서 문별(0)을 시작점으로 DFS를 실행하고, 찾는 정점 findVtx에 도달할 수 있는지 True 또는 False로 반환한다.<br>
함수 안에서 스택과 방문 기록을 새로 만들기 때문에 여러 번 연결 여부를 검사할 수 있다.<br>

```python
def findVertex(g, findVtx):
    stack = []
    visitedAry = []
    current = 0
    stack.append(current)
    visitedAry.append(current)

    while len(stack) != 0:
        next = None
        for vertex in range(g.SIZE):
            if g.graph[current][vertex] != 0:
                if vertex in visitedAry:
                    pass
                else:
                    next = vertex
                    break

        if next is not None:
            current = next
            stack.append(current)
            visitedAry.append(current)
        else:
            current = stack.pop()

    if findVtx in visitedAry:
        return True
    else:
        return False
```

1.g는 인접 행렬을 가진 그래프다.<br>
2.findVtx는 연결 여부를 알아볼 정점 번호다.<br>
3.g.graph[current][vertex] != 0은 두 정점 사이에 간선이 있는지 확인한다.<br>
4.vertex in visitedAry는 이미 방문한 정점인지 확인한다.<br>
5.next가 있으면 방문하고, 없으면 pop()으로 되돌아간다.<br>
6.탐색이 끝나면 찾는 정점이 방문 기록에 있는지 확인해 True 또는 False를 반환한다.<br>

교재의 gSize=6은 함수 밖에 있는 전역 변수다. 위 코드는 그래프 자체의 크기인 g.SIZE를 사용하도록 바꾼 것으로 역할은 같다.<br>

## 신장 트리와 최소 비용 신장 트리
### 신장 트리
신장 트리(Spanning Tree)는 그래프의 모든 정점을 연결하면서 순환하는 길은 없는 그래프다.<br>
정점이 4개라면 신장 트리의 간선은 3개, 정점이 6개라면 간선은 5개다.<br>
간선 개수 = 정점 개수 - 1<br>
그래프가 처음부터 연결되지 않았다면 모든 정점을 포함하는 신장 트리를 만들 수 없다.<br>

### 가중치 그래프와 최소 비용 신장 트리
가중치 그래프는 간선마다 비용이나 거리 같은 숫자가 붙어 있는 그래프다.<br>
최소 비용 신장 트리(MST)는 모든 정점을 연결하는 신장 트리 중 간선 가중치의 합이 가장 작은 것이다.<br>
예를 들어 교재의 4개 정점 그래프에서는 신장 트리의 비용 합이 90, 100, 60으로 다를 수 있고, 그중 60이 최소 비용이다.<br>
도시를 자전거 도로로 연결할 때 총공사비를 가장 적게 만드는 데 활용할 수 있다.<br>
대표적인 방법으로 프림(Prim), 크루스칼(Kruskal) 알고리즘이 있다.<br>

## 크루스칼 알고리즘: 큰 간선부터 제거하는 방법
교재에서는 가중치가 큰 간선부터 지우되, 그래프가 끊어지면 다시 복구하는 방식으로 최소 비용 신장 트리를 만든다.<br>
모든 도시가 연결되어 있어야 하고, 최종 간선 수는 정점 수 - 1이어야 한다.<br>

### 도시와 가중치
정점 번호: 춘천=0, 서울=1, 속초=2, 대전=3, 광주=4, 부산=5<br>

| 간선 | 비용 |
|---|---:|
| 춘천-서울 | 10 |
| 춘천-속초 | 15 |
| 서울-속초 | 40 |
| 서울-대전 | 11 |
| 서울-광주 | 50 |
| 속초-대전 | 12 |
| 대전-광주 | 20 |
| 대전-부산 | 30 |
| 광주-부산 | 25 |

무방향 가중치 그래프에서는 연결되지 않은 곳은 0, 연결된 곳은 가중치를 저장한다. 양쪽 방향에 같은 숫자를 넣는다.<br>

### 가중치 간선 목록 만들기
인접 행렬에서 0이 아닌 값을 찾아 [가중치, 출발 정점, 도착 정점]으로 저장한다.<br>
무방향 그래프이므로 같은 간선이 양방향으로 두 번 저장된다. 따라서 9개 간선이 18개 항목으로 나온다.<br>

```python
edgeAry = []
for i in range(gSize):
    for k in range(gSize):
        if G1.graph[i][k] != 0:
            edgeAry.append([G1.graph[i][k], i, k])
```

### 가중치가 높은 순서로 정렬
itemgetter(0)은 각 항목의 0번 값인 가중치를 기준으로 정렬한다는 뜻이다.<br>
reverse=True는 큰 값부터 정렬한다는 뜻이다.<br>

```python
from operator import itemgetter
edgeAry = sorted(edgeAry, key=itemgetter(0), reverse=True)
```

### 중복 간선 제거
교재에서는 같은 간선이 연속으로 두 번 나오므로 0, 2, 4번처럼 두 칸씩 건너뛰어 하나씩 남긴다.<br>

```python
newAry = []
for i in range(0, len(edgeAry), 2):
    newAry.append(edgeAry[i])
```

중복 제거 후 간선은 비용순으로 50, 40, 30, 25, 20, 15, 12, 11, 10의 9개다.<br>

### 간선을 제거하는 규칙
1.가중치가 가장 높은 간선을 선택한다.<br>
2.간선 비용을 saveCost에 저장한다.<br>
3.인접 행렬의 양쪽 방향 값을 0으로 바꿔 임시로 제거한다.<br>
4.findVertex()로 두 끝 정점이 시작점에서 여전히 도달 가능한지 확인한다.<br>
5.두 정점 모두 도달 가능하면 간선을 완전히 제거한다.<br>
6.한쪽이라도 도달할 수 없으면 그래프가 끊어진 것이므로 원래 가중치로 복구한다.<br>
7.다음 간선을 검사한다. 복구한 간선은 배열에 남기므로 index를 1 증가시킨다.<br>

```python
index = 0
start = newAry[index][1]
end = newAry[index][2]
saveCost = newAry[index][0]

G1.graph[start][end] = 0
G1.graph[end][start] = 0

startYN = findVertex(G1, start)
endYN = findVertex(G1, end)

if startYN and endYN:
    del(newAry[index])
else:
    G1.graph[start][end] = saveCost
    G1.graph[end][start] = saveCost

index += 1
```

index += 1은 다음 간선을 검사하기 위해 필요하다. 간선을 삭제하면 다음 항목이 같은 인덱스로 당겨지므로 삭제한 경우에는 증가시키지 않아야 한다. 위 코드는 한 번의 검사 예시이고, 전체 반복문에서는 삭제 여부에 따라 index 증가 위치가 달라져야 한다.<br>

### 교재의 간선 제거 과정
1.서울-광주(50): 제거해도 다른 길로 연결되므로 제거한다.<br>
2.서울-속초(40): 제거해도 연결되므로 제거한다.<br>
3.대전-부산(30): 제거해도 광주-부산을 통해 연결되므로 제거한다.<br>
4.광주-부산(25): 제거하면 부산이 떨어져 나가므로 복구한다.<br>
5.대전-광주(20): 제거하면 광주와 부산이 나머지 도시에서 떨어지므로 복구한다.<br>
6.춘천-속초(15): 제거해도 서울-대전-속초 경로로 연결되므로 제거한다.<br>

이제 간선이 5개 남았으므로 종료한다. 정점 6개를 연결하는 신장 트리가 완성된 것이다.<br>

### 최종 간선과 비용
춘천-서울(10), 서울-대전(11), 대전-속초(12), 대전-광주(20), 광주-부산(25)이 남는다.<br>
총비용 = 10 + 11 + 12 + 20 + 25 = 78<br>


---
## 11월 12일 강의필기 및 정리
## 이진 트리
트리는 나무 Tree이고, 뿌리형태이다. 가지치기 하면서 분류한다.<br>
각 위치를 노드라고 한다. 각 노드는 선(edge, 에지)로 연결되어있다.<br>
위 노드와 아래노드를 부모와 자식관계라고 한다.<br>
자식노드의 개수를 차수(degree)라고 한다<br>
자식이 없는, 차수가 없는 노드를 리프라고 한다.<br>
트리의 차수는 가장 높은 차수의 노드를 기준으로 한다.<br>

**이진트리란?**<br>
이진트리:이진트리는 모든 노드의 자식이 최대 2개인 트리다.<br>
전형적인 이진트리: <br>
맨위에있는 노드를 루트라고 부른다.<br>
맨 위 중심 왼쪽으로 가지치기한 트리를 왼쪽 서브트리라고 부른다.<br>
맨 위 중심 오른쪽으로 가지치기한 트리를 오른쪽 서브트리라고 부른다.<br>
오른쪽 서브트리 안에서는 왼쪽 서브트리가 있다.<br>
왼쪽 서브트리 안에서는 오른쪽 서브트리가 있다.<br>
이진트리에는 번호를 부여할 수있다. 위에서 아래로, 왼쪽부터 오른쪽으로 붙인다.<br>

**이진트리의 종류**<br>
1.포화이진트리<br>
포화 이진트리는 모든 노드가 꽉 차있는 상태의 이진트리이다.<br>
노드의 개수는 2^높이-1로 계산된다.<br>
2.완전이진트리<br>
아까 이진트리란?에서 부여한 번호 순서대로(위에서 아래로, 왼쪽부터 오른쪽으로 붙인다.) 노드가 배치된다.<br>
노드가 일부 비어있어도 되지만, 번호 순서대로  왼쪽부터 오른쪽으로 채워져 있어야 한다.<br>
3.편향이진트리<br>
편향이진트리는 모든 노드가 왼쪽이나 오른쪽으로 연결된 트리다.<br>

이진트리 구조<br>
트리는 왼쪽자식과 오른쪽 자식으로 구성된다.<br>
그러므로 오른쪽과 왼쪽 링크가 있는 이중연결리스트 구조로 만들 수 있다.<br>

**이진트리의 간단 구현**<br>
### 이진트리의 생성<br>
1.루트 노드를 생성한다<br>
2.두번째 노드를 생성하고 루트노드의 왼쪽노드로 지정한다.<br>
3.세번째 노드를 생성하고 루트노드의 오른쪽 노드로 지정한다.<br>
4.네번째부터 여섯번째까지 노드를 생성하고 부모노드와 연결한다.<br>

def:함수를 정의한다<br>
__init__:객체를 생성할 때 자동 실행되는 초기화 메서드<br>
self:지금 생성하고 있는 객체 자신<br>
```python
class tree_node:
    def __init__(self):
        self.left = None
        self.data = None
        self.right = None

root_node = tree_node()  #루트 #1
root_node.data = "커피" #1

node1 = tree_node() #루트의 왼쪽 자식  #2
Node1.data = "녹차" #2
root_node.left = node1 #루트노드의 왼쪽자식을 node1으로 연결 #2

node2=tree_node() #루트노드의 오른쪽 자식 #3
node2.data="꿀물"#3
root_node.right = node2 #루트노드의 오른쪽자식을 node2로 연결#3

node3=tree_node() #4
node3.data="아이스티" #4
node1.left = node3  #4

node4=tree_node() #4
node4.data="레몬에이드" #4
node1.right = node4 #4

node5=tree_node() #4
node5.data="밀크티" #4
node2.left= node5 #4



print(root.node.data, end=" ")
print()
print(root_node.left, root_node.right.data, end="")
print()
print(root_node.left.left.data, root_node.left.right.data, root_node_right.left)
```
**이진 트리 순회**<br>
이진 트리의 노드 전체를 한 번씩 방문하는것을 순회라고 한다.<br>
**자료구조로 데이터를 효율적으로 활용하는 대표적인 방법은 필요한 데이터를 효과적으로 검색하는 것이다.**<br>
이를 위해 **전위순회, 중위순회, 후위순회**를 사용할 수 있다.<br>

1.전위 순회:노드의 데이터를 먼저 처리한다.<br>
 -1.현재 노드 데이터 처리<br>
 -2.왼쪽 서브 트리로 이동<br>
 -3.왼쪽 서브 트리 안에서 부여한 번호 순서대로(위에서 아래로, 왼쪽부터 오른쪽으로) 처리<br>
 -4.오른쪽 서브 트리로 이동<br>
 -5.오른쪽 서브 트리 안에서 부여한 번호 순서대로(위에서 아래로, 왼쪽부터 오른쪽으로) 처리<br>

2.중위 순회:노드의 데이터를 중간에 처리한다.<br>
 -1.왼쪽 서브 트리로 이동<br>
 -2.왼쪽 서브 트리 안에서 부여한 번호 순서대로(위에서 아래로, 왼쪽부터 오른쪽으로) 처리<br>
 -2.현재 노드 데이터 처리<br>
 -3.오른쪽 서브 트리로 이동<br>
 -4.오른쪽 서브 트리 안에서 부여한 번호 순서대로(위에서 아래로, 왼쪽부터 오른쪽으로) 처리<br>

3.후위 순회:노드의 데이터를 마지막에 처리한다.<br>
 -1.왼쪽 서브 트리로 이동<br>
 -2.왼쪽 서브 트리 안에서 부여한 번호 순서대로(위에서 아래로, 왼쪽부터 오른쪽으로) 처리<br>
 -3.오른쪽 서브 트리로 이동<br>
 -4.오른쪽 서브 트리 안에서 부여한 번호 순서대로(위에서 아래로, 왼쪽부터 오른쪽으로) 처리<br>
 -5.현재 노드 데이터 처리<br>

4.레벨 순회:<br>
가장 높은 자기 자신(현재)를 처리하고<br> 
그 아랫차수로 내려가 왼쪽자식 오른쪽 자식을 처리하고,<br> 
또 아랫찻수로 내려가왼쪽부터 오른쪽으로 모든 자식을 검색한다.<br>

검색 순서만 다를 뿐 작동원리는 같다.<br>
만약 현재노드가 루트가 아니라면, 현재노드에 왼쪽자식이 왼쪽서브트리, 오른쪽자식이 오른쪽서브트리 방식으로 진행된다.<br>
레벨 순회는 절대 위로 올라가지 않는다.
<br>

전위순회 작동<br>
0.전위 순회할 이진트리<br>
1.루트노드의 데이터를 처리하고 왼쪽 서브트리(루트의 왼쪽자식)로 이동한다.<br>
2.이동한 왼쪽 서브트리(루트의 왼쪽자식)의 첫번째를 처리하고 한 높이(뎁스,레벨)아래의 왼쪽으로 이동한다(왼쪽 서브트리, 루트의 왼쪽 자식의 자식으로 이동)<br>
3.이동한 왼쪽 서브트리의 데이터를 먼저 처리하고, 다시 왼쪽 서브트리로 내려간다. 없다면 오른쪽 서브트리로 내려간다. 그것도 없다면 그 노드는 처리가 완료된 것이다.(루트, 루트의 왼쪽자식, 루트의 왼쪽 자식의 왼쪽자식 완료)<br>
4.루트의 왼쪽 자식의 왼쪽자식은 더이상 처리할 것이 없으므로 윗 노드로 올라가서 처리하지 않았던 오른쪽 서브트리(루트의 왼쪽 자식의 오른쪽 자식)로 내려간다.<br>
5.이동한 오른쪽 서브 트리(루트의 왼쪽 자식의 오른쪽 자식)의 데이터를 먼저 처리하고, 왼쪽 서브트리를 처리한다. 만약 없다면 오른쪽 서브트리를 처리한다. 만약 그것도 없다면 오른쪽 서브트리(루트의 왼쪽 자식의 오른쪽 자식)는 처리가 완료되었다.<br>
6.현재노드(루트의 왼쪽 자식의 오른쪽 자식)는 처리가 완료되었으니  윗 노드(루트의 왼쪽 자식)로 올라간다. 루트의 왼쪽 자식도 처리되었으니 루트로 올라간다음 오른쪽 서브트리로(루트의 오른쪽 자식)으로 이동한다.<br>
7.이동한 오른쪽 서브트리(루트의 오른쪽 자식)의 데이터를 먼저 처리하고 왼쪽 서브트리(루트의 오른쪽 자식의 왼쪽 자식)로 이동한다.<br>
8.이동한 서브트리(루트의 오른쪽 자식의 왼쪽자식)의 데이터를먼저 처리하고 다시 왼쪽서브트리(루트의 오른쪽 자식의<br> 왼쪽자식의 왼쪽자식)를 처리한다. 만약 없다면 오른쪽 서브트리(루트의 오른쪽 자식의 오른쪽 자식)를 처리한다. 그것도 <br>없다면 루트의 오른쪽 자식의 왼쪽자식은 처리가 완료되었다. 그리고 모든 노드 순회가 완료되었다.<br>

이 순서를 보면 현재 데이터(루트)->왼쪽서브트리->오른쪽 서브트리 순서로 처리된 것을 알 수 있다.<br>

**이진 탐색 트리의 일반 구현**<br>
이진 탐색트리는 이진트리중 활용도가 높은 트리로, 데이터 크기를 기준으로 일정형태로 구성한다.<br>
**이진탐색트리 규칙**<br>
1. 왼쪽 서브 트리는 루트노드보다 모두 작은 값을 가진다.<br>
2. 오른쪽 서브트리는 루트 노드보다 모두 큰 값을가진다.<br>
3. 각 서브 트리도 1,2의 특징을 가진다.<br>
4. 모든 노드 값은 중복되지 않는다. 즉, 중복된 값은 이진 탐색트리에 저장할 수없다.<br>



---
## 원형큐
앞에서 다른 큐는 한 줄에 차례대로데이터가 입,출력되는 순차큐이다.<br>
**1.원형큐의 개념**<br>
원형큐는 큐의 처음과 끝이 연결된 구조이다.<br>
순차 큐처럼 배열로 구현하되, 큐의 끝에 다다르면 다시 처음으로 이어지도록처리하면 된다.<br>
앞이 빈 순차큐 10만개를 옮기려면 앞의 칸에서부터 99999번 칸까지 한칸씩 옮겨야 한다. 이렇게되면 오버헤드가 발생한다.<br>
오버헤드:특정 작업을 처리하기 위해 직접적으로 필요한 핵심 연산 외에, 시스템 관리나 데이터 구조 유지 등을 위해<br>부수적으로 소모되는 시간이나 메모리를 말한다.<br>
반면 원형큐는  앞이 비어도 rear를 처음으로 이동시킨 후 그 자리에 데이터를 입력하면 끝난다.훤씬 효율적이다.<br>

**2.원형큐 초기화**<br>
순차큐처럼 배열을 사용하지만, 원형큐는 0번칸 앞쪽이 -1이 아니므로 rear와 front를 0으로 초기화 한다.<br>
```python
원형큐 = [None, None, None, None, None]
front = rear = 0
```
**3.원형큐가 빈 경우와 꽉 찬 경우**<br>
원형큐가 비어있는지 여부는 순차큐가 비었는지 여부와 같다. 둘 다 front와 rear가 동일하면 비어있다는 의미다.<br>
```python
if(front값 == rear값):
 #큐가 비었음
```
rear+1과 front가 같은 경우에 원형큐가 꽉 찬 것으로 처리된다. <br>
``` python
if ((rear값+1)%큐크기 == (front값) :
    #큐가 꽉 찼음, 여기서 큐크기는 인덱스 번호가 아니다(0부터 세는것이 아니라 배열에 들어있는 인덱스의 갯수이다.)
```
공식이다. 외우자.<br>
순차큐와 다른 원형큐의 특징으로는 무조건 한 칸을(한 인덱스를)비워야 하는 것이다.<br>
(원형큐의 인덱스가 5개라면 4개만 사용한다.)<br>
데이터를 1개 더 추가하면 원형큐의 인덱스가 모두 차게되고, 그러면 rear가 한칸 증가해서 front와 rear가 같아져 <br>
원형큐가 비어있는것으로 오해받을 수 있기 때문이다.<br>

**4.원형큐 데이터 삽입**<br>
순차큐와 차이가 없다. <br>
하지만 마지막칸(원형큐의 배열의 크기가 5일때, 0부터 읽어 인덱스번호가 4인 칸) <br>
다음은 다시 0이므로 rear의 다음 칸을 계산하려면 rear+1값을 큐 크기(원형큐의 배열 크기)로 나눈 나머지 값으로 처리한다.<br>
```python
if (큐가 꽉 찼음):
    return
rear = (rear+1) % 큐크기#큐가 꽉 차지 않았다면 이 부분 실행
queue[rear]= "화사"
```
4.원형큐 추출<br>
원형큐에서 데이터를 추출하는 방법도 순차큐와 큰 차이가 없다.<br>
하지만 마지막 칸(원형큐의 배열의 크기가 5일때, 0부터 읽어 인덱스번호가 4인 칸) 다음은 다시 0이므로 front 다음은 다시 0이므로 front 다음 칸을 계산하려면 front+1값을 큐 크기(여기에서는 5)로 나눈 나머지 값으로 처리한다.<br>
```python
if (큐가 비었음) :
    return
front = (front+1)%큐크기#1
데이터 = queue[front]#2
queue[front] = None#3
```
## 순차 큐
---
큐는 FIFO(First In First Out)구조이다.<br>
큐는 처음 들어간 데이터가 처음 나온다.<br>
큐에 데이터를 넣는 과정을 enQueue(인큐)라고하고, 큐에 데이터를 추출하는 과정을 deQueue(데큐)라고 한다.<br>
큐에는 front(머리)와 rear(꼬리)가 있다.<br>
큐에 데이터를 삽입할때는 꼬리 다음 위치에 삽입한다.<br>
큐에 데이터를 추출할때는 머리 위치가 추출된다.<br>
교재에서 큐는 오른쪽이 입구, 왼쪽이 출구이다.<br>

아무런 데이터가 없을때는 front와 rear가 모두 -1이다<br>
### 데이터 삽입 enQueue<br>
데이터를 큐에 추가(enQueue)하면 rear가 오른쪽으로 한칸 이동한다.<br>
 +(+:"추가로" 라는 뜻)기존에 아무런 데이터가 없을때는 rear가 -1이므로, 0이된다<br>
 +front는 여전히 -1이다.<br>

출구는 하나 뿐이므로 오른쪽에서 들어온 데이터가 왼쪽으로 나갈 수밖에 없다.<br>
중간데이터는 당연히 꺼낼 수없다.
### 데이터 추출 deQueue
1.front를 오른쪽으로 한 칸 이동한다.<br>
2.front위치의 값을 추출한다.<br>
3.front위치의 값을 삭제한다.<br>

큐의 일반 구현<br>
1.큐 초기화<br>
2.큐 데이터 삽입<br>
3.큐 데이터 추출<br>
4.큐 데이터 확인<br>
5.큐 기능 개선<br>

큐 초기화<br>
1.빈 큐를 생성한다.<br>
+ 교재:큐를 생성할 때 빈 큐를 만들어야 하는데, 빈큐를 일일이 빈칸으로 만들 수없어 큐 초기화 코드를 쓴다.<br>
``` python
queue = [ None, None, None, None, None] #적을때 오래걸린다.
```
``` python
SIZE=5 #큐 크기
queue = [None for _ in range(SIZE)] #"SIZE만큼 None이 들어있는 빈 큐를 만든다" 라는 뜻
'''
range(SIZE) : 5번 반복 (0~4)
for : 반복 실행
_ : 반복 횟수만 필요하고 변수 값은 사용하지 않음
+ for _ in range(5):
    print("안녕") #<-반복횟수만 사용해서 안녕이 5번 출력됨
None : 아직 데이터가 없는 칸을 나타냄
queue : 만들어진 리스트를 저장하는 변수
'''
front = rear = -1 #이전 값이 없으니 -1부터 시작한다.
```
### 큐 데이터 삽입 과정<br>
[데이터 삽입 과정](#데이터-삽입-enqueue)에 추가로, 실제로 사용하기 위해서는 맨 처음 큐에 값을 넣기 전에, 큐가 꽉찼는지 확인해야한다. rear은 값을넣을때마다 값이 들어가는 위치를 가르키기 때문에 항상 값의 위치와 같다. SIZE는 배열의 크기이고, 배열의 번호는 배열의 크기가 5일떄 4인 식이니까(0부터 세서), SIZE-1을 하면 배열이 꽉 찼는지 확인할 수있다.

```python
def is_queue_full():
    global rear
    if rear == (rear == SIZE-1):
        return True # print("큐가 가득 찼습니다")
    else:
        return False #print("큐가 가득 차지 않았습니다")
```
데이터가 꽉찼는지 확인해서 데이터가 꽉 차지 않았다면 데이터를 넣을 수 있다.<br>
데이터를 삽입하는 함수는 이렇다.<br>
```python
def enqueue(data):
    global rear
    if is_queue_full():
        print("큐가 가득 찼습니다")
        return
    rear += 1
    test_queue[rear] = data
```
데이터를 삽입하는 과정을 설명하면 이러하다.<br>
1.배열의 자리가 있는지 확인하기위해 rear이 배열의 크기와 같은지 확인한다.<br>
2.data를 받는다. <br>
3.배열의 크기와 같은지 확인한 함수의 리턴값을 받아온다. <br>
4.만약 리턴값이 비어있다고(false) 하면 rear에 1을 더하고 배열의 rear번째의 인덱스에 받은 데이터를 넣는다.<br>

### 큐 데이터 추출 과정<br>
[데이터 추출 과정](#데이터-추출-dequeue)
데이터를 추출하려면 배열에 데이터가 있는지 먼저 확인해야한다. (초기값인 경우 둘 다 -1로 같다. 삽입할떄  rear가 오른쪽으로 가고, 추출을 완료했을 경우 front의 위치가 오른쪽으로 가고, 모두 추출할 경우 front는 rear와 같은 위치가 된다.)
```python
def is_queue_empty():
    global front, rear
    if front == rear:
        return True # print("큐가 비어있습니다")
    else:
        return False # print("큐가 비어있지 않습니다")
```
데이터가 있다면 추출할 수 있다.(false)
```python
def dequeue():
    global front
    if is_queue_empty():
        print("큐가 비어있습니다.")
        return None
    front +=1
    data = test_queue[front]
    test_queue[front] = None
    return data
```
데이터를 추출하는 과정을 설명하면 이러하다.
1.배열에 데이터가 있는지 확인하기 위해 rear이 front와 같은 위치인지 확인한다.
2.배열에 데이턱 있는지 확인한 함수의 리턴값을 받아온다.
2 만약 데이터가 있다고 하면(false라면)front에 1을 더하고 front가 가르키는 자리의 값을 저장한 다음에 front가 가르키는 자리의 값을 None으로 만든다.
3.data를 반환한다.

### 큐 데이터 확인
peek은 데이터를 큐에 그대로 두고 확인만 하는것을 말한다.(추출과다르게 삭제하지 않는다.)
1.큐가 비었는지 확인한다.
2.비어있지 않다면(false) front+1번쨰의 데이터를 리턴한다.
[완성본 아래에 기능 개선에 관한 내용이 이어진다.](#기능-개선dequeue-후-사용되지-않는-빈자리)

**모두 완성하면 이런 모습이다.**<br>
```python
#큐(queue) 초기화 함수
def init_queue(size):
    global test_queue, front, rear
    test_queue = [None] * size
    front = -1
    rear = -1
    return print("큐 초기화가 완료되었습니다. 큐 크기는"+str(size)+"입니다.")

def is_queue_full():
    global rear
    if rear ==len(test_queue) -1:
        return True # print("큐가 가득 찼습니다")
    else:
        return False #print("큐가 가득 차지 않았습니다")

def is_queue_empty():
    global front, rear
    if front == rear:
        return True # print("큐가 비어있습니다")
    else:
        return False # print("큐가 비어있지 않습니다")
    
def enqueue(data):
    global rear
    if is_queue_full():
        print("큐가 가득 찼습니다")
        return
    rear += 1
    test_queue[rear] = data

def dequeue():
    global front
    if is_queue_empty():
        print("큐가 비어있습니다.")
        return None
    front +=1
    data = test_queue[front]
    test_queue[front] = None
    """print("dequeue된 데이터:" + str(data)"""
    return data



def queue_print():
    print("===큐 상태===")
    for i in range(len(test_queue)):
        print(test_queue[i])
    print("=============")
    print("front:", front)
    print("rear:", rear)
    print("=============")

init_queue(5)


enqueue("커피")
enqueue("녹차")
enqueue("꿀물")
queue_print()


dequeue()
dequeue()
dequeue()
dequeue()
queue_print()
enqueue("콜라")
print("enqueue 후 상태:")
queue_print()
"""
data = dequeue()
print("dequeue된 데이터:" data)
dequeue()
queue_print()"""
```
### 기능 개선:dequeue 후 사용되지 않는 빈자리
교재와 수업에서, dequeue후 front의 생긴 빈 앞자리들이 빈채로 다시 사용되지 않는 문제가 있다고 한다.
다시 사용되지 않는 이유는, 큐의 여유공간을 이렇게 확인했기 때문이다.
```python
if (rear값 == 큐크기-1):
    큐가 꽉 찼음
```
한번 큐가 꽉 차면 rear은 큐크기-1로 고정되고, 앞쪽 여유공간이 있어도 rear값은 변하지 않기 때문에 여유공갆 확인은 방금처럼 하면 안되고, 큐 데이터를 앞으로 당긴 후 삽입하는 방식으로 해야 한다.
``` python
if (rear값 != 큐크기-1):
    #큐가 꽉 차지 않음
    return False
elif (rear값 == 큐크기 -1) and (front == -1):
    #큐가 꽉 찾음
    return True
else:
    #교재p.223[그림 7-14]의 (b)와 같은 상태, 데이터를 앞으로 당기면 큐가 꽉 차지 않음
```
예를 들어,
배열의 크기(큐크기)-1이 rear과 같지 않으면 큐가 꽉차지 않는다?
-> 큐크기-1보다 클 수 없고, 작은 경우는 만약 rear값이 2고, 큐크기-1이 4면, 뒷쪽 여유공간이 남아있다는 뜻이다.
배열의 크기-1이 rear과 같거나(큐크기-1 = rear), front=-1인 경우
->front가 -1인데 큐크기-1=rear라면 rear는 끝까지 채운거고, -1이라 추출한것이 없으니 큐가 꽉 찬것이다.
rear=큐크기-1, front != -1인 경우
->front가 -1이 아니고, rear은 큐크기-1과 같다면, 앞에 빈자리가 있는 상황이다.

이런경우
1.front+1위치부터 rear위치까지 왼쪽으로 한칸씩 이동시킨다.
2.front 값에서 1을 뺀다.
3.rear 값에서 1을 뺀다.
4.큐가 꽉 차지 않았다는 의미의 false를 반환한다.

이 문제를 해결한 개선된 알고리즘이 이것이다.
```python
def isQueueFull:
    global SIZE, queue, front, rear
    if (rear값 != 큐크기-1):
         #큐가 꽉 차지 않음
        return False
    elif (rear값 == 큐크기 -1) and (front == -1):
        #큐가 꽉 찼음
         return True
    else:
        for i in range(front+1, SIZE) #1
        queue[i-1]=queue[i] #1
        queue[i] = None #1
        front-=1 #2
        rear-=1 #3
        return False #4

SIZE = 5
queue = [None, None, "문별", "휘인", "선미"]
front = 1
rear = 4

```
## 9월 10일 2주차 강의 내용 

# html의 h1부터 h6까지 표현
# h1 크기
## h2 크기
### h3 크기
###### h6 크기

*이텔릭체*


**볼드**

***볼드이텔릭***

~~취소선~~

---
***
1. 사과
2. 배
3. 감

* 사과
    * 깎은 사과
    - 맛있는 사과
        * 3번째
        - 3번째
- 배
## 코드 블럭
``` python
양쪽으로 막아줘야 함
print("hello world")
```
``` java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
    }
}
```
문장 중에 `ctrl` 키가 나오면

## 링크
[구글 바로가기](https://google.com "alt 옵션")

[내부 링크](#최근날짜가-맨-위에-올라오게)
## 이미지 삽입
![구글 로고](image.png "google logo" )

오늘 필기내용(3주차) 자료구조:자료를 효율적으로 관리하는 방법 알고리즘:목적지까지 최적의이동경로를 찾는 방법 라면을 끓이는 방법이 알고리즘, 재료가 자료구조 자료구조의 개념 컴퓨터 프로그래밍 언어에서 효율적인 자료(데이터)의 형태 자료구조의 종류 단순자료구조, 선형 자료구조, 비선형 자료구조, 파일 자료구조 단순 자료구조:정수, 실수 , 문자. 문자열 선형 자료구조:리스트 스택 큐 비선형 자료구조:트리 그래프 파일 자료구조:순차파일 색인파일 직접 파일 first in first out 먼저간 데이터가 먼저 나옴 선입선출 이게 스택 선형 자료구조인가? first in last out 먼저간 데이터가 마지막에 나옴 이게 큐 비선형 자료구조 과장 부장 등 같은 트리가 있음 파일 자료구조도 비선형임근데 보관하는 방형애 따라서 순차인지 결정함 프로그래밍 언어의 데이터 형식에 해당하는 정수, 실수, 문자, 문자열등 정수: int의 형태로 소숫점이 없음 실수:소숫점이 있는 형태로 floar등으로 표현 문자:한 글자를 의미, char로 표현 주로 작은 따옴표로 묶어줌 문자열:글자 여러개를 연결한 것으로 string으로 표현 주로 큰 따옴표로 묶어줌 --화장실 파일 자료구조 직접파일 파일 내용을 임의의 물리적 위치에 기록하는 방식으로 직접 접근 방식이다. 색인 순차파일 순차 파일과 직접파일이 결합된 형태 알고리즘:어떤 문제를 해결해가는 논리적인 과정 알고리즘 예:트럭에는 최대 7톤의 무게를 실을 수 있고 단 1회만 운송할 수 있다면 선호도 합이 최대가 되도록 동물을 태우는 방법은? 코끼리:6톤 선호도 6 하마 4톤 선호도 3 기릭 무게5톤 선호도 5 돼지 3톤 선호도 4 암사자 2톤 선호도1 사자 2톤 선호도 1 얼룩말 2톤 선호도 1 자료구조: 컴퓨터 분야에서 효율적으로 접근하고 수정할 수 있도록 자료를 구성 관리 저장 하는것 알고리즘: 컴퓨터 분야나 수학 관련 등 분야에서 어떤 문제를 해결하기 위해 정해진 일련의 단계적인 절차나 방법 알고리즘 표현법 일반 언어 표현 일반적인 자연어를 사용해서 설명하듯이 알고리즘을 표현 일반 사람이 이해하기 쉽게 표현할 수 있으나, 최종적으로 코드로 변경하는데는 한계가 있음 어떤 알고리즘을 사용해야 할지 아이디어가 떠오르지 않는 시점에서 생각 범위를 넓히는 단계 정도에 사용하면 무난 알고리즘 표현법 순서도를 이용한 표현 여러 종류의 상자와 상자를 이어주는 화살표를 이용해서 순서를 표현 간단한 알고리즘은 쉽게 표현할 수 있지만 복잡한 알고리즘은 표현하기 어려운 경우도 있음 의사코드를 이용한 표현 프로그래밍 언어보다는 좀 더 인간의 언어에 가까운 형태 프로그램 코드와 일반 언어의 중간 형태 프로그램 코드를 직접 코딩하는 것보다 알고리즘을 좀 더 명확하게 정립하는데 도움이 되고 코드에서 설명을 하는데에 의미가 있음 프로그램 코드로 표현 실제로 사용하는 프로그래밍 언어의 코드로 바로 작성 가능 알고리즘 혼합형태 간단한 알고리즘은 직접 코드로 작성 복잡한 알고리즘은 순서도또는 의사코드로 표현 알고리즘의 성능 알고리즘 성능 측정 알고리즘을 소요시간 기준으로 알고리즘 성능을 분석 방법이 '시간 복잡도' 알고리즘의 성능 알고리즘 성능 표기 빅오 표기법의로 O(f(n))형태 대표적인 함수는 O(1), O(log n),O(n).. 자세한건 사진으로(사진 보내달라고 해야함) 자료구조와 알고리즘과 프로그램의 관계 자동차부품 자료구조 ->자동차 조립방법 알고리즘 -> 자동차 조합 프로그래밍 언어 -> 자동차 완성 프로그램 파이썬 소개 배우기도 쉽고 결과도 바로 확인할 수 있어 초보자에게 적합한 프로그래밍언어 귀도 반 로섬(1956년~)이라는 프로그래머가 C언어로 제작해 1991년에 공식으로 발표 사전적의미는 비단뱀으로 로고도 파란색과 노란색 비단뱀 두마리가 서로 얽혀있는 형태 선형리스트의 개념 데이터를 일정한 순서로 나열한 자료구조 순차 리스트(Ordered List)라고도 함 선형 리스트는 입력 순서대로 저장하는 데이터에 적당 선형리스트의 예 스택:먼저 들어간 사람이 나중에 나옴 큐:먼저 들어간 사람이 먼저 나옴 append함수를 쓰면