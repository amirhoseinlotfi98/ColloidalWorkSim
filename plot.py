import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

def plot_work_distribution(file_path):

    # 1. Load Data
    data = np.load(file_path)
    w_forward_paths = data['w_forward']
    t_p = float(data['t_p'])
    N = int(data['num_trajectories'])
    
    w_final = w_forward_paths[:, -1]

    # 2. Sturges Rule
    num_bins = int(np.floor(np.log2(N) + 1))
    counts, bin_edges = np.histogram(w_final, bins=num_bins, density=False)
    
    bin_width = bin_edges[1] - bin_edges[0]
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2.0
    
    # making PDF
    p_hat = counts / N
    probs = p_hat / bin_width
    
    # (Binomial/Poisson error)
    std_err = (1.0 / bin_width) * np.sqrt((p_hat * (1.0 - p_hat)) / N)

    # 3. Fig configs
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle(f'Work Distribution ($t_p={t_p}$, $N={N}$)', fontsize=16)

    # since in the linear pdf plot we would see the biggest error bars for regions we have more data it is more comprehnsible to-
    #- plot semi-log pdf to see the relative error. for this purpose we define two scales
    scales = ['linear', 'log']
    titles = ['(a) Linear Scale', '(b) Semi-Log Scale']
    
    for i, ax in enumerate(axes):
        valid = probs > 0 if scales[i] == 'log' else np.ones_like(probs, dtype=bool)
        
        ax.errorbar(bin_centers[valid], probs[valid], yerr=std_err[valid], 
                     fmt='o', label='Simulation', color='royalblue', 
                     capsize=3, markersize=4, elinewidth=1)

# ----check if we are in slow driving regime
        if t_p >= 50:
            # Variance: sigma^2 = 3 / (16 * t_p)
            # Mean: <W> = Delta F + 0.5 * sigma^2
            std2_th = (3.0 / (16.0 * t_p))
            std_th = np.sqrt(std2_th)
            delta_F = 0.5 * np.log(2.0)
            mean_th = delta_F + (0.5 * std2_th)
            
            x_plot = np.linspace(w_final.min(), w_final.max(), 500)
            theoretical_pdf = norm.pdf(x_plot, mean_th, std_th)
            
            ax.plot(x_plot, theoretical_pdf, 'r--', lw=2, label='Theory (Gaussian)')

        ax.set_yscale(scales[i])
        ax.set_title(titles[i], fontsize=14)
        ax.set_xlabel('Work ($W$)', fontsize=12)
        ax.set_ylabel('PDF $P(W)$', fontsize=12)
        ax.legend()
        ax.grid(True, which="both", ls="--", alpha=0.5)
        
        if scales[i] == 'log':
            ax.set_ylim(bottom=probs[probs > 0].min() * 0.5)

    plt.tight_layout()
    plt.show()


#========plot samples========== 


def plot_random_trajectories(file_path, num_samples=None, mode=None):


    data = np.load(file_path)

    # choosing between forward or reverse trajectories
    if mode is None:
        mode = input("Which trajectories to plot? [forward/reverse]: ").strip().lower()
        if mode not in ["forward", "reverse"]:
            print("Invalid choice, defaulting to forward.")
            mode = "forward"

    if mode == "forward":
        x = data.get("x_forward", None)
        w_time = data.get("w_forward", None) 
    else:
        x = data.get("x_reverse", None)
        w_time = data.get("w_reverse", None)

    if num_samples is None:
        try:
            user_in = input("Enter number of sample trajectories to plot (default=5): ").strip()
            num_samples = 5 if user_in == "" else int(user_in)
        except ValueError:
            print("Invalid input. Using default num_samples = 5")
            num_samples = 5
    # checks if there is enogh data to plot location evolution
    has_x = x is not None and x.size > 0
    # checks if there is enogh data to plot accumulated work evolution
    has_wt = w_time is not None and w_time.size > 0

    N = int(data["num_trajectories"])
    steps = len(data["time_grid"])
    t_p = float(data["t_p"])
    dt = float(data["dt"])

    t = np.linspace(0, t_p, steps)

    # choosing number of samples wanted to be plotted randomly
    num_samples = min(num_samples, N)
    idx = np.random.choice(N, size=num_samples, replace=False)

    # ----------------------------------------
    # 1) plotting x(t)
    # ----------------------------------------
    if has_x:
        plt.figure(figsize=(10, 5))
        for i in idx:
            plt.plot(t, x[i], lw=1)
        plt.xlabel("Time (t)")
        plt.ylabel("Position x(t)")
        plt.title(f"Random {num_samples} trajectories (Position vs Time)")
        plt.grid(True)
        plt.tight_layout()
        plt.show()
    else:
        print("WARNING: x_forward/x_reverse")

    # ----------------------------------------
    # ploting w(t)
    # ----------------------------------------
    if has_wt:
        plt.figure(figsize=(10, 5))
        for i in idx:
            plt.plot(t, w_time[i], lw=1)
        plt.xlabel("Time (t)")
        plt.ylabel("Work W(t)")
        plt.title(f"Random {num_samples} trajectories (Work vs Time)")
        plt.grid(True)
        plt.tight_layout()
        plt.show()
    else:
        print("WARNING: x_forward/x_reverse")
