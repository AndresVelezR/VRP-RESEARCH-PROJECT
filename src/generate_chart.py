import matplotlib.pyplot as plt
import numpy as np
import re

# Function to read coordinates from Coord.txt
def read_coordinates(path):
    coords = []
    with open(path, 'r') as f:
        for line in f:
            x, y = map(float, line.strip().split())  # Split each line into X and Y and convert to float
            coords.append((x, y))  # Append as tuple
    return np.array(coords)  # Return as numpy array

# Function to read routes and total cost from mySolution.sol
def read_routes(path):
    routes = []
    cost = 0
    with open(path, 'r') as f:
        for line in f:
            if line.startswith('Route'):
                nodes = list(map(int, re.findall(r'\d+', line)[1:]))  # Extract node numbers, ignoring route index
                routes.append(nodes)
            elif line.startswith('Cost'):
                cost = float(line.split()[1])  # Extract cost value
    return routes, cost

# Read coordinates and routes
coords = read_coordinates('Coord.txt')
routes, total_cost = read_routes('mySolution.sol')

# Create a color palette for plotting routes
colors = plt.cm.tab20(np.linspace(0, 1, len(routes)))

# 1. General plot with all routes
plt.figure(figsize=(12, 8))
plt.scatter(coords[1:, 0], coords[1:, 1], c='blue', label='Clients', s=30, alpha=0.5)
plt.scatter(coords[0, 0], coords[0, 1], c='red', label='Depot', s=100, marker='s')
for i, route in enumerate(routes):
    # HGS numbers clients 1..n with the depot as 0, which matches the row order of Coord.txt
    full_route = [0] + route + [0]  # Add depot at beginning and end
    x = coords[full_route, 0]
    y = coords[full_route, 1]
    plt.plot(x, y, c=colors[i], label=f'Route {i+1}', linewidth=1.5, alpha=0.7)
plt.title(f'CVRP Solution - Total Cost: {total_cost}', fontsize=14)
plt.xlabel('X Coordinate')
plt.ylabel('Y Coordinate')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True)
plt.tight_layout()
plt.savefig('cvrp_routes.png')  # Save general plot as PNG

# 2. Individual subplots for each route
n_routes = len(routes)
cols = 3
rows = (n_routes + cols - 1) // cols
fig, axes = plt.subplots(rows, cols, figsize=(15, 5 * rows))
axes = axes.flatten() if n_routes > 1 else [axes]  # Flatten axes for easy iteration

for i, route in enumerate(routes):

    full_route = [0] + route + [0]  # Add depot

    ax = axes[i]
    route_nodes = coords[route]
    ax.scatter(route_nodes[:, 0], route_nodes[:, 1], c='blue', label='Clients', s=50)
    ax.scatter(coords[0, 0], coords[0, 1], c='red', label='Depot', s=100, marker='s')

    x = coords[full_route, 0]
    y = coords[full_route, 1]
    ax.plot(x, y, c=colors[i], label=f'Route {i+1}', linewidth=2)

    # Draw arrows between nodes to indicate direction
    for j in range(len(full_route)-1):
        ax.arrow(x[j], y[j], x[j+1]-x[j], y[j+1]-y[j], 
                 color=colors[i], length_includes_head=True, 
                 head_width=0.5, head_length=0.5, alpha=0.7)

    ax.set_title(f'Route {i+1}')
    ax.set_xlabel('X Coordinate')
    ax.set_ylabel('Y Coordinate')
    ax.grid(True)
    ax.legend()

# Turn off empty subplots (if any)
for i in range(len(routes), len(axes)):
    axes[i].axis('off')

plt.tight_layout()
plt.savefig('cvrp_routes_by_vehicle.png')  # Save individual plots as PNG
plt.show()
