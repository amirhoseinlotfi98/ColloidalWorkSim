import numpy as np
from tqdm import tqdm


def simulate(
    t_p,
    num_trajectories,
    dt=0.001,
    random_seed=None
):
    """
    Simultaneously simulate forward and reverse protocols
    and return their trajectories.
    """

    if random_seed is not None:
        np.random.seed(random_seed)

    diffusion_coefficient = np.sqrt(2.0)
    
    sigma_forward = 1.0                 # sqrt(1/λ0)  with λ0 = 1
    sigma_reverse = np.sqrt(1/2)        # sqrt(1/λf)  with λf = 2

    diffusion_dt = diffusion_coefficient * np.sqrt(dt)
    time_grid = np.arange(0.0, t_p + dt , dt)
    num_steps = len(time_grid)

    # ===== Initial conditions =====
    x_forward_state = np.random.normal(0.0, sigma_forward, num_trajectories)
    x_reverse_state = np.random.normal(0.0, sigma_reverse, num_trajectories)

    w_forward_state = np.zeros(num_trajectories)
    w_reverse_state = np.zeros(num_trajectories)

    # ===== Allocate arrays =====
    x_forward_paths = np.zeros((num_steps, num_trajectories))
    x_reverse_paths = np.zeros((num_steps, num_trajectories))

    w_forward_paths = np.zeros((num_steps, num_trajectories))
    w_reverse_paths = np.zeros((num_steps, num_trajectories))

    # ===== Time loop (single loop) =====
    for step_index, current_time in tqdm(
        enumerate(time_grid),
        total=num_steps,
        desc="Forward + Reverse simulation"
    ):

        # -------- lambda values --------
        lambda_forward = 1.0 + current_time / t_p
        lambda_reverse = 1.0 + (t_p - current_time) / t_p

        # -------- Noise terms --------
        noise_forward = np.random.normal(0.0, diffusion_dt, num_trajectories)
        noise_reverse = np.random.normal(0.0, diffusion_dt, num_trajectories)

        # -------- Update forward --------
        drift_forward = -lambda_forward * x_forward_state
        x_forward_state = x_forward_state + drift_forward * dt + noise_forward
        w_forward_state = w_forward_state + (x_forward_state**2) * (dt / (2.0 * t_p))

        # -------- Update reverse --------
        drift_reverse = -lambda_reverse * x_reverse_state
        x_reverse_state = x_reverse_state + drift_reverse * dt + noise_reverse
        w_reverse_state = w_reverse_state - (x_reverse_state**2) * (dt / (2.0 * t_p))

        # -------- Store --------
        x_forward_paths[step_index] = x_forward_state
        x_reverse_paths[step_index] = x_reverse_state

        w_forward_paths[step_index] = w_forward_state
        w_reverse_paths[step_index] = w_reverse_state

    # Transpose to shape (num_trajectories, num_steps)
    x_forward_paths = x_forward_paths.T
    x_reverse_paths = x_reverse_paths.T

    w_forward_paths = w_forward_paths.T
    w_reverse_paths = w_reverse_paths.T

    return (
        x_forward_paths,
        w_forward_paths,
        x_reverse_paths,
        w_reverse_paths,
        time_grid
    )


#=======  Saving generated data  =======

def save_simulation_results(
    x_forward_paths,
    w_forward_paths,
    x_reverse_paths,
    w_reverse_paths,
    time_grid,
    t_p,
    num_trajectories,
    dt
):

    file_name = f"N={num_trajectories}_t_p={t_p}_dt={dt}.npz"

    np.savez(
        file_name,
        x_forward=x_forward_paths,
        w_forward=w_forward_paths,
        x_reverse=x_reverse_paths,
        w_reverse=w_reverse_paths,
        time_grid=time_grid,
        t_p=t_p,
        num_trajectories=num_trajectories,
        dt=dt
    )
    return file_name