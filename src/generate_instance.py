import numpy as np
import os

def generate_vrp_file(coord_file_path, dist_file_path, output_file_path, num_vehicles, max_clients_per_vehicle):
    """
    Generates a .vrp file in standard format using coordinate and distance files.
    Compatible with the HGS-CVRP algorithm.
    
    Args:
        coord_file_path (str): Path to the coordinates file.
        dist_file_path (str): Path to the distance matrix file. (Not used here)
        output_file_path (str): Path where the .vrp file will be saved.
        num_vehicles (int): Number of available vehicles.
        max_clients_per_vehicle (int): Maximum number of clients a vehicle can handle.
    """
    # Read coordinate file
    try:
        # Try reading directly with NumPy
        coordinates = np.loadtxt(coord_file_path, delimiter=None)
    except:
        # Fallback to manual parsing if format is not suitable
        with open(coord_file_path, 'r') as f:
            lines = f.readlines()
            coordinates = []
            for line in lines:
                parts = line.strip().split()
                if len(parts) >= 2:  # Ensure at least x and y values
                    try:
                        x = float(parts[0])
                        y = float(parts[1])
                        coordinates.append([x, y])
                    except ValueError:
                        continue  # Skip invalid lines
            coordinates = np.array(coordinates)
    
    # Check if any coordinates were successfully read
    if len(coordinates) == 0:
        raise ValueError("Failed to read coordinates from file.")
    
    # Total number of nodes (1 depot + n clients)
    num_nodes = len(coordinates)
    
    # Set vehicle capacity based on max clients per vehicle
    capacity = max_clients_per_vehicle
    
    # Assume the first node is the depot
    depot_index = 0
    
    # Compute the minimum number of vehicles needed
    min_vehicles_needed = (num_nodes - 1 + max_clients_per_vehicle - 1) // max_clients_per_vehicle
    k_value = min(num_vehicles, min_vehicles_needed)
    
    # Generate the .vrp file
    with open(output_file_path, 'w') as f:
        # Metadata section
        base_name = os.path.basename(output_file_path).split('.')[0]
        f.write(f"NAME : \t{base_name}-n{num_nodes}-k{k_value}\t\n")
        f.write(f"COMMENT : \t\"Generated from coordinate files for HGS-CVRP\"\t\n")
        f.write(f"TYPE : \tCVRP\t\n")
        f.write(f"DIMENSION : \t{num_nodes}\t\n")
        f.write(f"EDGE_WEIGHT_TYPE : \tEUC_2D\t\n")
        f.write(f"CAPACITY : \t{capacity}\t\n")
        
        # Node coordinates section
        f.write("NODE_COORD_SECTION\t\t\n")
        for i in range(num_nodes):
            node_id = i + 1  # Node IDs start at 1
            x, y = coordinates[i]
            f.write(f"{node_id}\t{x}\t{y}\n")
        
        # Demand section: depot = 0, each client = 1
        f.write("DEMAND_SECTION\t\t\n")
        for i in range(num_nodes):
            node_id = i + 1
            demand = 0 if i == depot_index else 1
            f.write(f"{node_id}\t{demand}\t\n")
        
        # Depot section
        f.write("DEPOT_SECTION\t\t\n")
        f.write(f"\t{depot_index + 1}\t\n")  # Depot ID
        f.write("\t-1\t\n")  # End of depot section
        f.write("EOF\t\t\n")  # End of file

if __name__ == "__main__":
    # Problem parameters
    num_vehicles = 20
    max_clients_per_vehicle = 12
    
    # File paths
    coord_file_path = "Coord.txt"
    dist_file_path = "Dist.txt"  # Not directly used here
    output_file_path = "instance.vrp"
    
    # Generate .vrp file
    generate_vrp_file(coord_file_path, dist_file_path, output_file_path, num_vehicles, max_clients_per_vehicle)
    
    print(f".vrp file successfully generated at {output_file_path}")
    print("This file is compatible with the HGS-CVRP algorithm.")
