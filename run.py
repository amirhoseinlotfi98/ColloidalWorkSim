import os
import numpy as np

from data_generator import simulate, save_simulation_results
from validation_test import validate_crooks
from plot import plot_work_distribution, plot_random_trajectories


# ---------------------------------------------------------
# Helper: validate that an npz file contains required keys
# ---------------------------------------------------------
def check_simulation_file(file_path):
    required_keys = [
        "x_forward", "w_forward", 
        "x_reverse", "w_reverse",
        "time_grid", "t_p", "dt", 
        "num_trajectories"
    ]

    try:
        data = np.load(file_path)
    except Exception:
        return False, "Could not open file."

    missing = [k for k in required_keys if k not in data.files]
    if missing:
        return False, f"Missing keys: {missing}"

    return True, None


# ---------------------------------------------------------
# Main Runner
# ---------------------------------------------------------
def run():
    print("\n===== Simulation Runner =====\n")

    # -----------------------------------------------------
    # A) Ask user whether they want new simulation or use file
    # -----------------------------------------------------
    print("Do you want to:")
    print("1. Run a new simulation")
    print("2. Load an existing simulation (.npz file)")
    print("3. Exit")

    choice0 = input("Enter option [1/2/3]: ").strip()

    # -----------------------------------------------------
    # OPTION 1 — Run Simulation
    # -----------------------------------------------------
    if choice0 == "1":
        print("\n=== New Simulation ===")

        # Get parameters
        try:
            N = int(input("Enter number of trajectories N (default=1000): ") or 1000)
            t_p = float(input("Enter protocol time t_p (default=10.0): ") or 10.0)
            dt = float(input("Enter time step dt (default=0.01): ") or 0.01)
        except ValueError:
            print("Invalid numerical input. Exiting.")
            return

        # Run simulation
        print("\nRunning simulation...")
        x_f, w_f, x_r, w_r, time_grid = simulate(t_p, N, dt)

        # Save
        file_path = save_simulation_results(
            x_f, w_f, x_r, w_r, time_grid, t_p, N, dt
        )

        print(f"\nSimulation completed and saved to:\n{file_path}\n")

    # -----------------------------------------------------
    # OPTION 2 — Load existing file
    # -----------------------------------------------------
    elif choice0 == "2":
        print("\n=== Load Existing Simulation ===")

        file_path = input("Enter path to simulation .npz file: ").strip()

        if not os.path.isfile(file_path):
            print("ERROR: File not found.")
            return

        valid, err = check_simulation_file(file_path)
        if not valid:
            print(f"ERROR: Not a valid simulation file. {err}")
            return

        print("File loaded successfully.\n")

    # -----------------------------------------------------
    # OPTION 3 — Exit
    # -----------------------------------------------------
    elif choice0 == "3":
        print("Exiting.")
        return

    else:
        print("Invalid option. Exiting.")
        return

    # -----------------------------------------------------
    # B) Ask what analysis to perform
    # -----------------------------------------------------
    print("What would you like to do with this simulation?")
    print("1. Crooks Validation")
    print("2. Work PDF Distribution Plot")
    print("3. Plot Trajectories (x(t), W(t))")
    print("4. Exit")

    choice = input("Enter option [1/2/3/4]: ").strip()

    # -----------------------------------------------------
    # C) Run Selected Analysis
    # -----------------------------------------------------
    if choice == "1":
        print("\nRunning Crooks Validation...")
        validate_crooks(file_path)

    elif choice == "2":
        print("\nPlotting Work PDF Distribution...")
        plot_work_distribution(file_path)

    elif choice == "3":
        print("\nPlotting sample trajectories...")
        plot_random_trajectories(file_path)

    elif choice == "4":
        print("Exiting.")
        return

    else:
        print("Invalid choice. Exiting.")
        return


# ---------------------------------------------------------
if __name__ == "__main__":
    run()
