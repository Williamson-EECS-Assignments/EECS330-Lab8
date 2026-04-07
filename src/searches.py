from collections import deque
class Vertex:
    def __init__(self, name):
        self.name = name
        self.adjacent = []
        self.color = 'WHITE'
        self.d = float('inf')
        self.pi = None

    # make all edges undirected by adding the vertex to the adjacent list of the other vertex
    def add_uedge(self, vertex: 'Vertex'):
        self.adjacent.append(vertex)
        vertex.adjacent.append(self)

    def add_edge(self, vertex: 'Vertex'):
        self.adjacent.append(vertex)

def bfs(graph, start):
    for vertex in graph:
        if vertex != start:
            vertex.color = 'WHITE'
            vertex.d = float('inf')
            vertex.pi = None
    start.color = 'GRAY'
    start.d = 0
    start.pi = None
    queue = deque([start])

    while queue:
        u = queue.popleft()
        for v in u.adjacent:
            if v.color == 'WHITE':
                v.color = 'GRAY'
                v.d = u.d + 1
                v.pi = u
                queue.append(v)
        u.color = 'BLACK'

def dfs(graph):
    for vertex in graph:
        vertex.color = 'WHITE'
        vertex.pi = None
    time = 0
    for vertex in graph:
        if vertex.color == 'WHITE':
            time = dfsVisit(vertex, time)

def dfsVisit(vertex, time):
    time += 1
    vertex.d = time
    vertex.color = 'GRAY'
    for v in vertex.adjacent:
        if v.color == 'WHITE':
            v.pi = vertex
            time = dfsVisit(v, time)
    time += 1
    vertex.f = time
    vertex.color = 'BLACK'
    return time

def BFS_test():
    r = Vertex('r')
    s = Vertex('s')
    t = Vertex('t')
    u = Vertex('u')
    v = Vertex('v')
    w = Vertex('w')
    x = Vertex('x')
    y = Vertex('y')
    z = Vertex('z')

    s.add_uedge(r)
    s.add_uedge(u)
    s.add_uedge(v)
    r.add_uedge(t)
    r.add_uedge(w)
    t.add_uedge(u)
    u.add_uedge(y)
    y.add_uedge(v)
    y.add_uedge(x)
    x.add_uedge(w)
    x.add_uedge(z)
    z.add_uedge(w)
    w.add_uedge(v)

    graph = [s, r, u, v, t, w, y, x, z]
    bfs(graph, s)
    print("BFS:")
    for vertex in graph:
        print(f"{vertex.name}: d={vertex.d}")

def DFS_test():
    u = Vertex('u')
    v = Vertex('v')
    w = Vertex('w')
    x = Vertex('x')
    y = Vertex('y')
    z = Vertex('z')

    u.add_edge(v)
    u.add_edge(x)
    v.add_edge(y)
    w.add_edge(y)
    w.add_edge(z)
    x.add_edge(v)
    y.add_edge(x)
    z.add_edge(z)

    graph = [u, v, w, x, y, z]
    dfs(graph)
    print("DFS:")
    for vertex in graph:
        print(f"{vertex.name}: d={vertex.d}, f={vertex.f}")

def main():
    BFS_test()
    DFS_test()

if __name__ == "__main__":
    main()