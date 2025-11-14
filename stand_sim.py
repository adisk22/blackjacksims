# plot_stands.py

import matplotlib.pyplot as plt
from gamesetup import simulate_dealer_stands

# Pick the dealer's upcard
upcard = 6
simulations = 1000

# Run simulation
stand_counts = simulate_dealer_stands(upcard, simulations)

# Prepare data for plotting
x = sorted(stand_counts.keys())
y = [stand_counts[val] for val in x]

# Plot
plt.figure(figsize=(8, 5))
plt.bar([str(val) for val in x], y, color='skyblue')
plt.title(f'Dealer Stand Totals (Upcard = {upcard})')
plt.xlabel('Final Standing Total')
plt.ylabel('Frequency')
plt.grid(axis='y')
plt.tight_layout()
plt.show()
