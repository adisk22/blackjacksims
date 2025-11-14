# plot_combined.py

import matplotlib.pyplot as plt
from gamesetup import simulate_dealer_stands, simulate_dealer_busts

from collections import defaultdict

# Upcard to analyze
upcard = 10
simulations = 1000

# Run simulations
stand_counts = simulate_dealer_stands(upcard, simulations)
busts = int(simulate_dealer_busts(upcard, simulations) * simulations)

# Merge data
outcomes = defaultdict(int, stand_counts)
outcomes['bust'] = busts

# Plot data
labels = [str(i) for i in range(17, 22)] + ['bust']
values = [outcomes[i] for i in range(17, 22)] + [outcomes['bust']]

plt.figure(figsize=(10, 6))
plt.bar(labels, values, color=['#4CAF50'] * 5 + ['#F44336'])  # Green for stands, red for bust

# Labels
plt.title(f'Dealer Outcomes for Upcard = {upcard}')
plt.xlabel('Outcome')
plt.ylabel('Frequency')
plt.grid(axis='y')
plt.tight_layout()
plt.show()
