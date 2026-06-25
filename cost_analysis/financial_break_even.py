import matplotlib.pyplot as plt
import numpy as np

# 1. DATASET (10-Year Projection: 2028 - 2038)
years = np.arange(2028, 2039)
t = np.arange(0, 11) # Time index from 0 to 10

# Cumulative Revenue (Assuming same sales volume & price for both locations)
revenue = 3.0 * t

# Cumulative Costs (CAPEX + OPEX + BOM)
# Turkey: Lower initial investment, lower operational costs. Break-even at 4.5 years.
cost_tr = 2.0 + 2.555 * t 
# USA: High CAPEX, very high operational/labor costs. Break-even at 10 years.
cost_us = 4.0 + 2.6 * t   

# 2. PLOT CREATION (Side-by-side: 1 row, 2 columns)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# --- CHART 1: TURKEY ---
ax1.plot(years, cost_tr, label='Cumulative Cost', color='#7f8c8d', linewidth=3, marker='o')
ax1.plot(years, revenue, label='Cumulative Revenue', color='#800020', linewidth=3, marker='s')

# Shading for Loss (Red) and Profit (Green) areas
ax1.fill_between(years, cost_tr, revenue, where=(revenue < cost_tr), interpolate=True, color='#e74c3c', alpha=0.2)
ax1.fill_between(years, cost_tr, revenue, where=(revenue >= cost_tr), interpolate=True, color='#2ecc71', alpha=0.2)

# Annotation for Break-Even
ax1.annotate('Break-Even Point\n(~4.5 Years / Q3 2032)', xy=(2032.5, 13.5), xytext=(2028.5, 18),
            arrowprops=dict(facecolor='black', shrink=0.05, width=2, headwidth=8),
            fontsize=11, fontweight='bold', color='black')

ax1.set_title('TURKEY Location: Break-Even Analysis', fontsize=14, fontweight='bold', color='#5b0017')
ax1.set_ylabel('Cumulative Amount (Billion USD)', fontsize=12, fontweight='bold')
ax1.set_xlabel('Years', fontsize=12, fontweight='bold')
ax1.set_xticks(years)
ax1.yaxis.grid(True, linestyle='--', alpha=0.7)
ax1.legend(loc='upper left')

# --- CHART 2: USA ---
ax2.plot(years, cost_us, label='Cumulative Cost', color='#7f8c8d', linewidth=3, marker='o')
ax2.plot(years, revenue, label='Cumulative Revenue', color='#800020', linewidth=3, marker='s')

# Shading for Loss (Red) and Profit (Green) areas
ax2.fill_between(years, cost_us, revenue, where=(revenue < cost_us), interpolate=True, color='#e74c3c', alpha=0.2)
ax2.fill_between(years, cost_us, revenue, where=(revenue >= cost_us), interpolate=True, color='#2ecc71', alpha=0.2)

# Annotation for Break-Even
ax2.annotate('Break-Even Point\n(~10 Years / 2038)', xy=(2038, 30), xytext=(2032, 25),
            arrowprops=dict(facecolor='black', shrink=0.05, width=2, headwidth=8),
            fontsize=11, fontweight='bold', color='black')

ax2.set_title('USA Location: Break-Even Analysis', fontsize=14, fontweight='bold', color='#5b0017')
ax2.set_ylabel('Cumulative Amount (Billion USD)', fontsize=12, fontweight='bold')
ax2.set_xlabel('Years', fontsize=12, fontweight='bold')
ax2.set_xticks(years)
ax2.yaxis.grid(True, linestyle='--', alpha=0.7)
ax2.legend(loc='upper left')

# Final adjustments and saving the high-res image
plt.tight_layout()
plt.savefig('breakeven_comparison_en.png', dpi=300)
plt.show()