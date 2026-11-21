class graph:
    def __init__(self, size):
        self.SIZE = size
        self.graph = [[0 for _ in range(size)] for _ in range(size)]

G1, G3 = None, None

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

print("G1 무방향 그래프")
for row in range(G1.SIZE):
    for col in range(G1.SIZE):
        print(G1.graph[row][col], end=" ")
    print()

"""출력과 주석빼고는 한글로 하지말기(변수명, 함수명, 클래스명 등)"""
"""pop()은 내장함수임
이스엡티 함수를 pop()하기전에 불러서 빈 배열인지 확인해야함"""
"""지나간 배열인지 적어두는게 visitedary임
깊이 우선으로, 옆에 형제 노드들도 검색하고"""



