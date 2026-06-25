import matplotlib.pyplot as plt
import numpy as np

# 1. VERİLER (Senin Projenden)
years = np.arange(0, 11)

# Verileri numpy array olarak tanımlıyoruz (Hata riskini sıfıra indirir)
tr_cashflow = np.array([-472 + 1374 * y for y in years])
us_cashflow = np.array([-806 + 104 * y for y in years])

# 2. GRAFİK ÇİZİMİ
fig, ax = plt.subplots(figsize=(10, 6))

# Başa baş (Sıfır) Çizgisi
ax.axhline(0, color='black', linewidth=1.5, zorder=1)

# Fotoğraftaki estetik: Kalın çizgiler ve üstünde belirgin yuvarlak işaretçiler (markers)
ax.plot(years, tr_cashflow, color='#e74c3c', linewidth=3.5, marker='o', markersize=9, markerfacecolor='#c0392b', markeredgecolor='white', markeredgewidth=1.5, label='Turkey Factory', zorder=2)
ax.plot(years, us_cashflow, color='#3498db', linewidth=3.5, marker='o', markersize=9, markerfacecolor='#2980b9', markeredgecolor='white', markeredgewidth=1.5, label='USA Factory', zorder=2)

# 3. TASARIM VE FORMATLAMA
ax.set_title('Return of Investment', fontsize=18, fontweight='bold', pad=20)
ax.set_xlabel('Year', fontsize=12, fontweight='bold')
ax.set_ylabel('Million USD', fontsize=12, fontweight='bold')

# Fotoğraftaki gibi arka plan ızgarası
ax.grid(True, linestyle='-', alpha=0.3)
ax.set_xlim(0, 10)
ax.set_xticks(years)

# Lejantı (Açıklamaları) fotoğraftaki gibi en alta, yan yana koyma
ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.18), ncol=2, frameon=False, fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('return_of_investment_final.png', dpi=300, bbox_inches='tight')
plt.show()