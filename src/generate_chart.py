import matplotlib.pyplot as plt
import numpy as np
import re

# Function to read coordinates from Coord.txt
def leer_coordenadas(archivo):
    coordenadas = []
    with open(archivo, 'r') as f:
        for linea in f:
            x, y = map(float, linea.strip().split())  # Split each line into X and Y and convert to float
            coordenadas.append((x, y))  # Append as tuple
    return np.array(coordenadas)  # Return as numpy array

# Function to read routes and total cost from mySolution.sol
def leer_rutas(archivo):
    rutas = []
    costo = 0
    with open(archivo, 'r') as f:
        for linea in f:
            if linea.startswith('Route'):
                nodos = list(map(int, re.findall(r'\d+', linea)[1:]))  # Extract node numbers, ignoring route index
                rutas.append(nodos)
            elif linea.startswith('Cost'):
                costo = float(linea.split()[1])  # Extract cost value
    return rutas, costo

# Read coordinates and routes
coordenadas = leer_coordenadas('Coord.txt')
rutas, costo_total = leer_rutas('mySolution.sol')

# Create a color palette for plotting routes
colores = plt.cm.tab20(np.linspace(0, 1, len(rutas)))

# 1. General plot with all routes
plt.figure(figsize=(12, 8))
plt.scatter(coordenadas[1:, 0], coordenadas[1:, 1], c='blue', label='Clients', s=30, alpha=0.5)
plt.scatter(coordenadas[0, 0], coordenadas[0, 1], c='red', label='Depot', s=100, marker='s')
for i, ruta in enumerate(rutas):
    ruta = [nodo - 1 for nodo in ruta]  # Convert 1-based to 0-based index
    ruta_completa = [0] + ruta + [0]  # Add depot at beginning and end
    x = coordenadas[ruta_completa, 0]
    y = coordenadas[ruta_completa, 1]
    plt.plot(x, y, c=colores[i], label=f'Route {i+1}', linewidth=1.5, alpha=0.7)
plt.title(f'CVRP Solution - Total Cost: {costo_total}', fontsize=14)
plt.xlabel('X Coordinate')
plt.ylabel('Y Coordinate')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True)
plt.tight_layout()
plt.savefig('cvrp_general.png')  # Save general plot as PNG

# 2. Individual subplots for each route
n_rutas = len(rutas)
cols = 3
filas = (n_rutas + cols - 1) // cols
fig, axes = plt.subplots(filas, cols, figsize=(15, 5 * filas))
axes = axes.flatten() if n_rutas > 1 else [axes]  # Flatten axes for easy iteration

for i, ruta in enumerate(rutas):
    ruta = [nodo - 1 for nodo in ruta]  # Convert to 0-based index
    ruta_completa = [0] + ruta + [0]  # Add depot

    ax = axes[i]
    nodos_ruta = coordenadas[ruta]
    ax.scatter(nodos_ruta[:, 0], nodos_ruta[:, 1], c='blue', label='Clients', s=50)
    ax.scatter(coordenadas[0, 0], coordenadas[0, 1], c='red', label='Depot', s=100, marker='s')

    x = coordenadas[ruta_completa, 0]
    y = coordenadas[ruta_completa, 1]
    ax.plot(x, y, c=colores[i], label=f'Route {i+1}', linewidth=2)

    # Draw arrows between nodes to indicate direction
    for j in range(len(ruta_completa)-1):
        ax.arrow(x[j], y[j], x[j+1]-x[j], y[j+1]-y[j], 
                 color=colores[i], length_includes_head=True, 
                 head_width=0.5, head_length=0.5, alpha=0.7)

    ax.set_title(f'Route {i+1}')
    ax.set_xlabel('X Coordinate')
    ax.set_ylabel('Y Coordinate')
    ax.grid(True)
    ax.legend()

# Turn off empty subplots (if any)
for i in range(len(rutas), len(axes)):
    axes[i].axis('off')

plt.tight_layout()
plt.savefig('cvrp_rutas_individuales.png')  # Save individual plots as PNG
plt.show()
