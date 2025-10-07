import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
contracts = pd.read_csv("contracts.csv")

# Summarise contract status counts
status_counts = contracts['Status'].value_counts()

# Plot the bar chart
plt.figure(figsize=(8, 5))
plt.bar(status_counts.index, status_counts.values)
plt.title('Number of Contracts by Status')
plt.xlabel('Contract Status')
plt.ylabel('Number of Contracts')
plt.grid(axis='y', linestyle='--', linewidth=0.5)

# Save the figure
plt.tight_layout()
plt.savefig('contract_dashboard.png')
plt.close()
