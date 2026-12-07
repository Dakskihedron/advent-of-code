import math


class Graph:
    def __init__(self):
        self.__vertices = {}

    def vertices(self):
        return self.__vertices.keys()

    def add_vertex(self, vertex):
        if not vertex in self.__vertices:
            self.__vertices[vertex] = []

    def add_adj(self, vertex, value):
        if not value in self.__vertices[vertex]:
            self.__vertices[vertex].append(value)

    def get_adj(self, vertex):
        return self.__vertices[vertex]

    def remove_vertex(self, vertex):
        self.__vertices.pop(vertex)

    def remove_adj(self, vertex, value):
        self.__vertices[vertex].remove(value)

    def __str__(self):
        return str(self.__vertices)


# Part one
def id_of_light_in_grid_centre(data):
    graph = Graph()

    for instr in data:
        v0, vx = instr.split('-')
        vx = vx.split(',')

        graph.add_vertex(v0)

        for v in vx:
            graph.add_vertex(v)
            graph.add_adj(v0, v)
            graph.add_adj(v, v0)

    queue = [v for v in graph.vertices() if len(graph.get_adj(v)) == 2]

    while len(graph.vertices()) > 1:
        v0 = queue.pop(0)
        adj = graph.get_adj(v0)

        for v in adj:
            graph.remove_adj(v, v0)

        graph.remove_vertex(v0)

        for v in adj:
            if not v in queue:
                queue.append(v)

    centre_id = list(graph.vertices())[0]

    print('Part one:', centre_id)


# Part two
def offset_matrix_and_find_coords_of_light(matrix):
    coord1 = None
    coord2 = None
    coord3 = None

    for y in range(len(matrix)):
        for x in range(len(matrix)):
            if matrix[y][x] == '1':
                coord1 = (y, x)
            elif matrix[y][x] == '2':
                coord2 = (y, x)
            elif matrix[y][x] == '3':
                coord3 = (y, x)

    offset_y = None
    offset_x = None

    c1y, c1x = coord1

    if c1y < 30:
        offset_y = 30 - c1y
    elif c1y > 30:
        offset_y = -(c1y - 30)

    if c1x < 47:
        offset_x = 47 - c1x
    elif c1x > 47:
        offset_x = -(c1x - 47)

    coord2 = (coord2[0] + offset_y, coord2[1] + offset_x)
    coord3 = (coord3[0] + offset_y, coord3[1] + offset_x)

    if coord2 == (59, 29) and coord3 == (35, 56):
        for y in range(len(matrix)):
            for x in range(len(matrix)):
                if matrix[y][x] == '2026':
                    return ','.join([str(x + offset_x), str(y + offset_y)])

    return None


def find_coordinates_of_light(data):
    graph = Graph()

    for instr in data:
        v0, vx = instr.split('-')
        vx = vx.split(',')

        graph.add_vertex(v0)

        for v in vx:
            graph.add_vertex(v)
            graph.add_adj(v0, v)
            graph.add_adj(v, v0)

    corners = [v for v in graph.vertices() if len(graph.get_adj(v)) == 2]

    dists = {}
    prev = {}
    queue = []

    for v in graph.vertices():
        dists[v] = float('inf')
        prev[v] = None
        queue.append(v)

    dists[corners[0]] = 0
    paths = []

    while len(queue) > 0:
        u = min(queue, key=dists.get)
        queue.remove(u)

        for v in graph.get_adj(u):
            alt = dists[u] + 1
            if alt < dists[v]:
                dists[v] = alt
                prev[v] = u

    for c in corners[1:]:
        path = []
        u = c
        if prev[u] or u == corners[0]:
            while u:
                path.append(u)
                u = prev[u]

        paths.append(path)

    n = int(math.sqrt(len(graph.vertices())))
    edges = [p for p in paths if len(p) == n]

    seen = set(edges[0])
    matrix = [[None for _ in range(n)] for _ in range(n)]
    matrix[0] = edges[0]

    for i in range(0, n - 1):
        for j in range(0, n):
            adj = set(graph.get_adj(matrix[i][j])) - seen
            v = adj.pop()
            matrix[i+1][j] = v
            seen.add(v)

    coords = None

    for i in range(4):
        matrix = list(zip(*matrix[::-1]))
        mirrored_mat = [_[::-1] for _ in matrix]

        coords = offset_matrix_and_find_coords_of_light(matrix)
        if coords:
            break

        coords = offset_matrix_and_find_coords_of_light(mirrored_mat)
        if coords:
            break

    print('Part two:', coords)


def main():
    with open('inputs/day-6.in', 'r') as file:
        data = file.read().strip().split('\n')

    id_of_light_in_grid_centre(data)
    find_coordinates_of_light(data)


if __name__ == '__main__':
    main()
