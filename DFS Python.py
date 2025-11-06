'''
-Depth First Search Python Algorithm-
Using a simple graph and in build functions in python

In DFS we use stack to consider the next node: From the list we append 
elements on the TOP and take elements from TOP
'''


def dfs(graph, start_node):

    #List to keep track of visited nodes
    visited = []

    #List to keep track of which node to visit next
    stack = []

    #Starting from the given node 
    stack.append(start_node)
    visited.append(start_node)

    print(f"Starting DFS from node: {start_node}")

    #loop until there's atleast one node in the Stack
    while stack:

        #Take the Top node(most recent node) in the Stack as current node
        current_node = stack.pop()
        print(f"Visiting: {current_node}")

        #Checks for all the neighbors of current node
        for nb in graph.get(current_node, []):
            if nb not in visited:
                visited.append(nb)
                stack.append(nb)

    print(f"List of nodes: {visited}")
    print("DFS complete!")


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
dfs(sample_graph, 'A')

