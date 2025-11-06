'''
-Breadth First Search Python Algorithm-
Using a simple graph and in build functions in python
'''


def bfs(graph, start_node):

    #List to keep track of visited nodes
    visited = []

    #List to keep track of which node to visit next
    queue = []

    #Starting from the given node 
    queue.append(start_node)
    visited.append(start_node)

    print(f"Starting BFS from node: {start_node}")

    #loop until there's atleast one node in the queue
    while queue:

        #Take the front node in the queue as current node
        current_node = queue.pop(0)
        print(f"Visiting: {current_node}")

        #Checks for all the neighbors of current node
        for item in graph.get(current_node, []):
            if item not in visited:
                visited.append(item)
                queue.append(item)

    print(f"List of nodes: {visited}")
    print("BFS complete!")


# Sample Graph

sample_graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Start the search from node 'A'
bfs(sample_graph, 'A')

