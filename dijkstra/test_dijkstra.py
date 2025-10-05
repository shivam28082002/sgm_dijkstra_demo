from dijkstra import dijkstra
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 5)],
    'C': [('D', 1)],
    'D': []
}

start_node = 'A'
result = dijkstra(graph, start_node)

print("Shortest distances from node A:")
for node, dist in result.items():
    print(f"A → {node} = {dist}")
