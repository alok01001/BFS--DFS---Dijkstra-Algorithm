import math

def dijkstra_with_path(graph, start_node):
    """
    Finds the shortest distance from start_node to all other nodes in a weighted Graph
    and the path to get there.
    """  
    
    #Create Data Sets to store distances and previous node for each node
    distances = {}
    previous_nodes = {}

    #Create a List of visited nodes
    visited = [] 
    
    #Initialize all distances as infinity and previous nodes as unknown 
    for node in graph:
        distances[node] = math.inf
        previous_nodes[node] = None 
    
    distances[start_node] = 0
    current_node = start_node
    
    # Loop until we have Unvisited nodes
    while current_node is not None:
        
        # Get the (locked-in) shortest distance to the current node
        current_distance = distances[current_node]

        # Scan all neighbours to search for shorter paths
        # 'graph[current_node].items()' gets all neighbors and their weight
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
        # We pick the UNVISITED node with the SMALLEST total distance
        next_node = None #Initialize the variable
        smallest_distance = math.inf 
        
        # Loop through all nodes to find the next one
        for node in distances:
            # Check if it's unvisited AND its distance is the smallest so far
            if node not in visited and distances[node] < smallest_distance:
                smallest_distance = distances[node]
                next_node = node
                
        # Set the 'current_node' for the next loop.
        current_node = next_node
        
    return distances, previous_nodes

# PRINT PATH FUNCTION 
def print_paths(distances, previous_nodes, start_node):
    
    print(f"\n--- Shortest Paths from '{start_node}' ---")

    for node in sorted(distances):
        # Skip the start node itself
        if node == start_node:
            continue
            
        distance = distances[node]
        
        if distance == math.inf:
            print(f"Node '{node}' is UNREACHABLE")
            continue

        # This part traces back the path
        path = []
        current = node
        while current is not None:
            path.append(current)
            current = previous_nodes[current]
        
        path.reverse()
        path_str = " -> ".join(path)
        
        print(f"Path to '{node}': {path_str} (Cost: {distance})")


# Main Function having a sample Graph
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
