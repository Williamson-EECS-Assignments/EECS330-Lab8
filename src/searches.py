from collections import deque

# a class that represents a vertex in a graph
# conains a name, a list of adjacent vertices, a color, a distance from the source vertex, and a parent vertex
class Vertex:
    def __init__(self, name):
        self.name = name
        self.adjacent = []
        self.color = 'WHITE'
        self.d = float('inf')
        self.pi = None

    # add an undirected edge between this vertex and another vertex
    def add_uedge(self, vertex: 'Vertex'):
        self.adjacent.append(vertex) # add the vertex to the adjacent list of this vertex
        vertex.adjacent.append(self) # make all edges undirected by adding the vertex to the adjacent list of the other vertex

    # add a directed edge from this vertex to another vertex
    def add_edge(self, vertex: 'Vertex'):
        self.adjacent.append(vertex) # add the vertex to the adjacent list of this vertex

# breadth-first search algorithm that takes a graph and a starting vertex as
# input and explores the graph in a breadth-first manner, marking the distance
# from the starting vertex to each vertex in the graph
def bfs(graph, start):
    for vertex in graph: # initialize all vertices in the graph to be unvisited (WHITE), with infinite distance and no parent
        if vertex != start: # the starting vertex will be initialized separately
            vertex.color = 'WHITE'
            vertex.d = float('inf')
            vertex.pi = None
    # initialize the starting vertex to be visited (GRAY), with distance 0 and no parent, and add it to the queue
    start.color = 'GRAY'
    start.d = 0
    start.pi = None
    queue = deque([start])

    # explore the graph in a breadth-first manner until the queue is empty
    while queue: # while there are still vertices to explore
        u = queue.popleft() # get the next vertex from the queue
        for v in u.adjacent: # for each adjacent vertex of the current vertex
            if v.color == 'WHITE': # if the adjacent vertex has not been visited yet
                v.color = 'GRAY' # mark the adjacent vertex as visited
                v.d = u.d + 1 # set the distance of the adjacent vertex to be one more than the distance of the current vertex
                v.pi = u # set the parent of the adjacent vertex to be the current vertex
                queue.append(v) # add the adjacent vertex to the queue to be explored later
        u.color = 'BLACK' # mark the current vertex as fully explored (BLACK)

# depth-first search algorithm that takes a graph as input and explores the
# graph in a depth-first manner, marking the discovery and finishing times of
# each vertex in the graph
def dfs(graph):
    # initialize all vertices in the graph to be unvisited (WHITE) and with no parent
    for vertex in graph:
        vertex.color = 'WHITE'
        vertex.pi = None
    # initialize a time variable to keep track of the discovery and finishing times of the vertices
    time = 0
    # explore the graph in a depth-first manner by calling the dfsVisit function on each unvisited vertex in the graph
    for vertex in graph:
        if vertex.color == 'WHITE': # if the vertex has not been visited yet
            time = dfsVisit(vertex, time) # call the dfsVisit function on the vertex to explore it and update the time variable

def dfsVisit(vertex, time):
    time += 1 # increment the time variable to mark the discovery time of the vertex
    vertex.d = time # set the discovery time of the vertex to the current time
    vertex.color = 'GRAY' # mark the vertex as visited (GRAY)
    for v in vertex.adjacent: # for each adjacent vertex of the current vertex
        if v.color == 'WHITE': # if the adjacent vertex has not been visited yet
            v.pi = vertex # set the parent of the adjacent vertex to be the current vertex
            time = dfsVisit(v, time) # recursively call the dfsVisit function on the adjacent vertex to explore it and update the time variable
    time += 1 # increment the time variable to mark the finishing time of the vertex
    vertex.f = time # set the finishing time of the vertex to the current time
    vertex.color = 'BLACK' # mark the vertex as fully explored (BLACK)
    return time # return the updated time variable to the caller to keep track of the discovery and finishing times of the vertices

def BFS_test():
    # create a graph with vertices and edges to test the BFS algorithm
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

    # run the BFS algorithm on the graph starting from vertex s and print the distance from s to each vertex in the graph
    bfs(graph, s)

    # print the distance from the starting vertex s to each vertex in the graph after running the BFS algorithm
    print("BFS:")
    for vertex in graph:
        print(f"{vertex.name}: d={vertex.d}")

def DFS_test():
    # create a graph with vertices and edges to test the DFS algorithm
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

    # run the DFS algorithm on the graph and print the discovery and finishing times of each vertex in the graph
    dfs(graph)

    # print the discovery and finishing times of each vertex in the graph after running the DFS algorithm
    print("DFS:")
    for vertex in graph:
        print(f"{vertex.name}: d={vertex.d}, f={vertex.f}")

def main():
    # run the BFS and DFS tests to demonstrate the functionality of the algorithms
    BFS_test()
    DFS_test()

if __name__ == "__main__":
    main()