import matplotlib.pyplot as plt
from gamesetup import simulate_dealer_busts

# Define range of dealer upcards
cards = list(range(2, 12))
card_labels = [str(c) if c != 11 else 'A' for c in cards]
bust_rates = []

# Simulate bust rate for each upcard
for card in cards:
    bust_rate = simulate_dealer_busts(card, simulations=10000)
    bust_rates.append(bust_rate)

# Plot the results
plt.figure(figsize=(10, 6))
plt.plot(card_labels, [r * 100 for r in bust_rates], marker='o', linewidth=2)
plt.title('Dealer Bust Rate by Starting Card')
plt.xlabel('Dealer Upcard')
plt.ylabel('Bust Rate (%)')
plt.ylim(0, max(bust_rates) * 100 + 5)
plt.grid(True)

# Annotate each point
for i, rate in enumerate(bust_rates):
    plt.text(i, rate * 100 + 1, f'{rate*100:.1f}%', ha='center')

plt.tight_layout()
plt.show()
