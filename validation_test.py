import numpy as np
import matplotlib.pyplot as plt

def validate_crooks(file_path):
    # 1. Load Data
    data = np.load(file_path)
    w_f_paths = data['w_forward']
    w_r_paths = data['w_reverse']

    W_f = w_f_paths[:, -1]
    W_r = w_r_paths[:, -1]

    minus_W_r = -W_r

    # 2. Sturges Rule
    N_samples = len(W_f)
    num_bins = int(np.floor(np.log2(N_samples) + 1))

    bins = np.linspace(
        min(W_f.min(), minus_W_r.min()),
        max(W_f.max(), minus_W_r.max()),
        num_bins
    )

    # 3. Theoretical ΔF
    delta_F_theory = 0.5 * np.log(2.0)

    # 4. Histogram (density + raw counts)
    hist_f_counts, bin_edges = np.histogram(W_f, bins=bins, density=False)
    hist_r_counts, _         = np.histogram(minus_W_r, bins=bins, density=False)

    # density version (PDF)
    bin_width = bin_edges[1] - bin_edges[0]
    hist_f = hist_f_counts / (N_samples * bin_width)
    hist_r = hist_r_counts / (N_samples * bin_width)

    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

    # 5. Remove zero bins
    mask = (hist_f_counts > 0) & (hist_r_counts > 0)

    # 6. Log-ratio
    log_ratio = np.log(hist_f[mask] / hist_r[mask])

    # 7. Poisson error bars
    # σ_P = sqrt(n) / (N * dW)
    sigma_Pf = np.sqrt(hist_f_counts[mask]) / (N_samples * bin_width)
    sigma_Pr = np.sqrt(hist_r_counts[mask]) / (N_samples * bin_width)

    # propagate error:
    # σ_log = sqrt( (σF/PF)^2 + (σR/PR)^2 )
    sigma_log = np.sqrt(
        (sigma_Pf / hist_f[mask])**2 +
        (sigma_Pr / hist_r[mask])**2
    )

    # 8. Plot
    plt.figure(figsize=(8, 5))

    # error bars
    plt.errorbar(
        bin_centers[mask],
        log_ratio,
        yerr=sigma_log,
        fmt='o',
        markersize=4,
        capsize=3,
        label=r"Simulated $\ln\!\left[\frac{P_F}{P_R}\right]$"
    )

    # theory line
    plt.plot(
        bin_centers[mask],
        bin_centers[mask] - delta_F_theory,
        'r--',
        label=r"Theory: $W - \Delta F$"
    )

    plt.xlabel(r"Work $W$", fontsize=12)
    plt.ylabel(r"$\ln\!\left[\dfrac{P_F(W)}{P_R(-W)}\right]$", fontsize=12)
    plt.title("Crooks Relation with Poisson error bars", fontsize=14)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
