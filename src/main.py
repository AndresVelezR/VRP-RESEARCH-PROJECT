import shutil
import subprocess
import os
import sys

class CVRPManager:
    """Class to manage the execution of commands related to the CVRP problem."""
    
    def __init__(self):
        """Initializes build and main directory paths and creates the build directory if it doesn't exist."""
        self.build_dir = os.path.abspath('./build')
        self.main_dir = os.path.abspath('.')
        os.makedirs(self.build_dir, exist_ok=True)  # Create build folder if it doesn't exist

    def _run_command(self, command, cwd=None, capture_output=True, show_output=True):
        """
        Executes a shell command and handles errors.

        Args:
            command (list): Command and arguments as a list.
            cwd (str): Working directory (optional).
            capture_output (bool): If True, captures stdout/stderr.
            show_output (bool): If True, prints stdout/stderr to console.

        Returns:
            bool: True if the command runs successfully, False otherwise.
        """
        try:
            result = subprocess.run(
                command,
                cwd=cwd if cwd else self.main_dir,
                capture_output=capture_output,
                text=True,
                check=True
            )
            if capture_output and show_output:
                if result.stdout:
                    print("Command output:")
                    print(result.stdout)
                if result.stderr:
                    print("Command errors:")
                    print(result.stderr)
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error executing command: {e.stderr if capture_output else e}")
            return False
        except FileNotFoundError as e:
            print(f"Command or folder not found: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error: {e}")
            return False

    def clean_build(self):
        """Cleans the contents of the build directory."""
        print(f"Cleaning content of: {self.build_dir}")
        shutil.rmtree(self.build_dir, ignore_errors=True)
        os.makedirs(self.build_dir, exist_ok=True)
        return True

    def run_cmake(self):
        """Runs cmake inside the build directory."""
        print(f"Running cmake in: {self.build_dir}")
        return self._run_command(['cmake', '..'], cwd=self.build_dir)

    def run_make(self):
        """Runs make inside the build directory."""
        print(f"Running make in: {self.build_dir}")
        return self._run_command(['make'], cwd=self.build_dir)

    def generate_instance(self):
        """Generates an instance by executing generate_instance.py."""
        print("Generating instance with generate_instance.py")
        return self._run_command(['python3', 'generate_instance.py'], cwd=self.main_dir)

    def run_hgs_cvrp(self):
        """
        Executes hgs_cvrp inside the build directory with specified arguments.
        Outputs are printed directly to the console.
        """
        print(f"Running hgs_cvrp in: {self.build_dir}")
        return self._run_command(
            ['./hgs_cvrp', '../instance.vrp', '../mySolution.sol', '-veh', '20'],
            cwd=self.build_dir,
            capture_output=False,
            show_output=True
        )

    def make_charts(self):
        """Generates charts by running generate_chart.py."""
        print("Generating charts with generate_chart.py")
        return self._run_command(['python3', 'generate_chart.py'], cwd=self.main_dir)

def display_menu():
    """Displays the main menu of options."""
    print("\n=== CVRP Execution Menu ===")
    print("1. Clean build, run cmake and make")
    print("2. Generate instance")
    print("3. Run hgs_cvrp")
    print("4. Generate charts")
    print("5. Exit")
    print("===========================")

def main():
    """Main function to execute the interactive menu."""
    manager = CVRPManager()
    
    while True:
        display_menu()
        opcion = input("Select an option (1-5): ").strip()
        
        if opcion == '1':
            if (manager.clean_build() and 
                manager.run_cmake() and 
                manager.run_make()):
                print("Clean and build completed successfully.")
            else:
                print("Error during clean or build.")
        
        elif opcion == '2':
            if manager.generate_instance():
                print("Instance generated successfully.")
        
        elif opcion == '3':
            if manager.run_hgs_cvrp():
                print("hgs_cvrp executed successfully.")
        
        elif opcion == '4':
            if manager.make_charts():
                print("Charts generated successfully.")
        
        elif opcion == '5':
            print("Exiting the program.")
            sys.exit(0)
        
        else:
            print("Invalid option. Please select between 1 and 5.")

if __name__ == "__main__":
    main()
