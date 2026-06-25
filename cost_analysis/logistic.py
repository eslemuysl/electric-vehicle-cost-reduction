import matplotlib.pyplot as plt
import numpy as np

# 1. DATASET: Cemre's Excel "Logistics" data for Turkey (English Labels)
categories = ['Local Raw Materials', 'Inbound Logistics', 'Outbound Distribution', 'Port, Storage\n& Insurance', 'Freight', 'Government\nIncentives', 'TOTAL TCO\nLOGISTICS']
values = [12000, 2200, 750, 550, 450, -7000, 8950] 

# 2. WATERFALL MATH
base = 0
bottoms = []
colors = []

for idx, val in enumerate(values):
    if idx == len(values) - 1: # Final total column
        bottoms.append(0)
        colors.append('#800020') # Corporate Burgundy
    else:
        if val > 0:
            bottoms.append(base)
            colors.append('#7f8c8d') # Gray for additions
            base += val
        else:
            base += val
            bottoms.append(base)
            colors.append('#e74c3c') # Red for subtractions (Incentives)

# 3. PLOT CREATION
fig, ax = plt.subplots(figsize=(12, 6))
x = np.arange(len(categories))
width = 0.6

for i in range(len(categories)):
    ax.bar(x[i], abs(values[i]), width, bottom=bottoms[i], color=colors[i], edgecolor='white')
    
    # Label positioning
    if i == len(categories) - 1:
        y_pos = values[i] + 350
        label = f"${values[i]}"
        text_color = 'black'
    else:
        y_pos = bottoms[i] + abs(values[i]) / 2
        label = f"+${values[i]}" if values[i] > 0 else f"-${abs(values[i])}"
        text_color = 'white'
        
    ax.text(x[i], y_pos, label, ha='center', va='center', fontweight='bold', color=text_color, fontsize=10)

# Formatting
ax.set_ylabel('Cost (USD)', fontsize=12, fontweight='bold')
ax.set_title('Turkey Logistics Operations Waterfall Analysis', fontsize=14, fontweight='bold', color='#5b0017')
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=10, fontweight='bold', rotation=15, ha='right')
ax.yaxis.grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig('waterfall_logistics_en.png', dpi=300)
plt.show()