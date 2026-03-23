from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def fill_order(self, v, visited, stack):
        visited.add(v)
        for neighbour in self.graph[v]:
            if neighbour not in visited:
                self.fill_order(neighbour, visited, stack)
        stack.append(v)

    def get_transpose(self):
        g = Graph(self.V)
        for u in self.graph:
            for v in self.graph[u]:
                g.add_edge(v, u)
        return g

    def dfs(self, v, visited, component):
        visited.add(v)
        component.append(v)
        for neighbour in self.graph[v]:
            if neighbour not in visited:
                self.dfs(neighbour, visited, component)

    def find_scc(self):
        stack = []
        visited = set()

        # Step 1: Fill stack with vertices in finishing order
        for vertex in self.V:
            if vertex not in visited:
                self.fill_order(vertex, visited, stack)

        # Step 2: Transpose graph
        transpose_graph = self.get_transpose()

        # Step 3: Process vertices in stack order
        visited.clear()
        scc_list = []

        while stack:
            v = stack.pop()
            if v not in visited:
                component = []
                transpose_graph.dfs(v, visited, component)
                scc_list.append(component)

        return scc_list


# ---- Construct Graph EXACTLY as per diagram ----
vertices = ['a','b','c','d','e','f','g','h']
g = Graph(vertices)

# IMPORTANT: ensure no leftover edges
g.graph.clear()

# Correct edges
g.add_edge('a','b')
g.add_edge('b','c')
g.add_edge('c','a')

g.add_edge('b','d')
g.add_edge('d','c')

g.add_edge('c','e')

g.add_edge('e','f')
g.add_edge('f','d')

g.add_edge('f','g')
g.add_edge('g','e')

g.add_edge('g','h')
g.add_edge('h','f')


# ---- Find SCCs ----
sccs = g.find_scc()

print("Strongly Connected Components (SCCs)")
print("------------------------------------")

output_lines = []
output_lines.append("Strongly Connected Components (SCCs)")
output_lines.append("------------------------------------")

for i, component in enumerate(sccs, 1):
    comp_str = "{ " + ", ".join(component) + " }"
    line = f"SCC {i}: {comp_str}"
    print(line)
    output_lines.append(line)

# ---- Save to file ----
with open("scc_results.txt", "w") as file:
    for line in output_lines:
        file.write(line + "\n")

print("\nOutput saved to scc_results.txt")