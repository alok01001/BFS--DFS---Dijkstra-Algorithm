import math

def dijkstra_with_path(graph, start_node):
    """
    Finds the shortest paths from start_node to all other nodes
    and the path to get there.
    """
    
    # 1. Create a table to store the shortest distance to each node
    distances = {}
    
    # 2. Create a table to store the "previous" node in the shortest path
    #    This lets us rebuild the path at the end.
    previous_nodes = {}
    
    # 3. Create a list to track which nodes are "locked in" (visited)
    visited = []
    
    # Initialize all distances as infinity and previous nodes as unknown
    for node in graph:
        distances[node] = math.inf
        previous_nodes[node] = None 
    
    # The distance from the start node to itself is 0
    distances[start_node] = 0
    
    # Start the algorithm with the start_node
    current_node = start_node
    
    # Loop as long as we have a valid (unvisited) node to process
    while current_node is not None:
        
        # Get the (locked-in) shortest distance to the current node
        current_distance = distances[current_node]

        # "Relax" all neighbors: Check if we found a shorter path
        # 'graph[current_node].items()' gets all neighbors and the weight (cost)
        for neighbor, weight in graph[current_node].items():
            
            # Calculate the distance to the neighbor *through* the current node
            new_distance = current_distance + weight
            
            # If this new path is shorter than the one we have on record...
            if new_distance < distances[neighbor]:
                # ...update the shortest distance
                distances[neighbor] = new_distance
                # ...and update the "breadcrumb trail"
                previous_nodes[neighbor] = current_node
        
        # Add the current node to the "locked in" list
        visited.append(current_node)
        
        # --- Find the next node to visit ---
        # This is the "greedy" part:
        # We pick the unvisited node with the SMALLEST total distance
        next_node = None
        smallest_distance = math.inf
        
        # Loop through all nodes to find the next one
        for node in distances:
            # Check if it's unvisited AND its distance is the smallest so far
            if node not in visited and distances[node] < smallest_distance:
                smallest_distance = distances[node]
                next_node = node
                
        # Set the 'current_node' for the next loop.
        # If 'next_node' is None (all nodes visited), the while loop will stop.
        current_node = next_node
        
    # When the loop is done, return the final tables
    return distances, previous_nodes

# --- PRINT FUNCTION ---
def print_paths(distances, previous_nodes, start_node):
    """
    Prints the shortest path results as simple strings.
    """
    print(f"\n--- Shortest Paths from '{start_node}' ---")

    for node in sorted(distances):
        # Skip the start node itself
        if node == start_node:
            continue
            
        distance = distances[node]
        
        if distance == math.inf:
            print(f"Node '{node}' is UNREACHABLE")
            continue

        # --- This part traces back the path ---
        path = []
        current = node
        while current is not None:
            path.append(current)
            current = previous_nodes[current]
        
        path.reverse()
        
        path_str = " -> ".join(path)
        
        print(f"Path to '{node}': {path_str} (Cost: {distance})")


# --- Example Graph ---
if __name__ == "__main__":
    graph = {
        'A': {'B': 2, 'C': 5},
        'B': {'A': 2, 'C': 1, 'D': 6},
        'C': {'A': 5, 'B': 1, 'D': 2},
        'D': {'B': 6, 'C': 2}
    }
    
    start_node = 'A'
    distances, previous_nodes = dijkstra_with_path(graph, start_node)
    
    print_paths(distances, previous_nodes, start_node)