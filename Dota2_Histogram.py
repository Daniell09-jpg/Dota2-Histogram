import numpy as np
import matplotlib.pyplot as plt

# ── Setup: 2000 random samples per distribution ──────────────────────────────
np.random.seed(42)
N = 2000

# ── Generate data for each of the 10 distributions ───────────────────────────

# 1. EXPONENTIAL — time between hero kills (seconds)
exp_data = np.random.exponential(scale=20, size=N)

# 2. NORMAL — total gold earned per match
normal_data = np.random.normal(loc=18000, scale=3000, size=N)

# 3. POISSON — number of tower kills per match
poisson_data = np.random.poisson(lam=4, size=N)

# 4. BINOMIAL — heroes with positive KDA out of 10 players
binom_data = np.random.binomial(n=10, p=0.55, size=N)

# 5. TRIANGULAR — match duration estimate (minutes): min=20, peak=40, max=90
triang_data = np.random.triangular(left=20, mode=40, right=90, size=N)

# 6. LOGNORMAL — player net worth (gold), right-skewed
lognorm_data = np.random.lognormal(mean=9, sigma=0.5, size=N)

# 7. GAMMA — total damage dealt per hero
gamma_data = np.random.gamma(shape=3, scale=2000, size=N)

# 8. BETA — win rate proportion per hero (between 0 and 1)
beta_data = np.random.beta(a=5, b=5, size=N)

# 9. WEIBULL — time until first Roshan kill (minutes)
weibull_data = 25 * np.random.weibull(a=2.5, size=N)

# 10. UNIFORM — random hero pick slot (1 to 10)
uniform_data = np.random.randint(low=1, high=11, size=N)

# ── Plot all 10 histograms in a 2x5 grid ─────────────────────────────────────
fig, axes = plt.subplots(2, 5, figsize=(20, 8))
fig.suptitle("Dota 2 Dataset — Family of Distributions (IT2032)", fontsize=15, fontweight='bold', y=1.01)

distributions = [
    (exp_data,     "1. Exponential",  "Time between kills (sec)",       15, "#378ADD"),
    (normal_data,  "2. Normal",       "Total gold earned",               15, "#1D9E75"),
    (poisson_data, "3. Poisson",      "Tower kills per match",           10, "#D85A30"),
    (binom_data,   "4. Binomial",     "Heroes w/ positive KDA (of 10)", 11, "#D4537E"),
    (triang_data,  "5. Triangular",   "Match duration (minutes)",        14, "#7F77DD"),
    (lognorm_data, "6. Lognormal",    "Player net worth (gold)",         15, "#639922"),
    (gamma_data,   "7. Gamma",        "Damage dealt per hero",           15, "#BA7517"),
    (beta_data,    "8. Beta",         "Win rate proportion (0–1)",       15, "#3B6D11"),
    (weibull_data, "9. Weibull",      "Time to first Roshan (min)",      14, "#E24B4A"),
    (uniform_data, "10. Uniform",     "Hero pick slot (1–10)",           10, "#888780"),
]

for ax, (data, title, xlabel, bins, color) in zip(axes.flatten(), distributions):
    ax.hist(data, bins=bins, color=color, edgecolor='white', linewidth=0.5, alpha=0.9)
    ax.set_title(title, fontsize=11, fontweight='bold', pad=6)
    ax.set_xlabel(xlabel, fontsize=8, color='#444')
    ax.set_ylabel("Frequency", fontsize=8, color='#444')
    ax.tick_params(labelsize=7)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig("dota2_histograms.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print("Done! Chart saved as dota2_histograms.png")