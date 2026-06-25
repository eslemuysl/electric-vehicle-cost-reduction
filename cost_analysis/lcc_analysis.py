import matplotlib.pyplot as plt
import numpy as np

# 1. VERİ SETİ (10 Yıllık CO2 Emisyonu - Metrik Ton)
# Not: EV'lerin batarya üretiminden dolayı ilk üretim emisyonu yüksektir, ancak kullanımda fark atarlar.
categories = ['ICE Premium SUV\n(Internal Combustion)', 'Our Premium EV SUV\n(100% Electric)']
manufacturing_emissions = np.array([12.5, 16.0]) # Gri Bölge (Üretim)
usage_emissions = np.array([55.0, 18.5]) # Bordo Bölge (Kullanım - Yakıt vs Elektrik Şebekesi)

x = np.arange(len(categories))
width = 0.4

fig, ax = plt.subplots(figsize=(9, 6))

# 2. YIĞILMIŞ GRAFİK (Stacked Bar) OLUŞTURMA
# Alt Bar: Üretim Fazı (Gri)
p1 = ax.bar(x, manufacturing_emissions, width, label='Manufacturing Phase', color='#7f8c8d', edgecolor='white')
# Üst Bar: 10 Yıllık Kullanım Fazı (Bordo) - 'bottom' parametresi ile gri barın üstüne oturtuyoruz
p2 = ax.bar(x, usage_emissions, width, bottom=manufacturing_emissions, label='10-Year Usage Phase', color='#800020', edgecolor='white')

# 3. ETİKETLER VE METİNLER
# Barların en üstüne Toplam Emisyonu yazdırıyoruz
totals = manufacturing_emissions + usage_emissions
for i, total in enumerate(totals):
    ax.text(i, total + 1, f"{total} Tons CO2", ha='center', va='bottom', fontweight='bold', fontsize=12, color='black')

# Barların içine spesifik tonajları yazdırıyoruz (Okunabilirlik için beyaz ve ortalanmış)
for i in range(len(x)):
    # Gri barın ortası
    ax.text(i, manufacturing_emissions[i]/2, f"{manufacturing_emissions[i]} t", ha='center', va='center', color='white', fontweight='bold')
    # Bordo barın ortası (Alt barın yüksekliği + kendi yüksekliğinin yarısı)
    ax.text(i, manufacturing_emissions[i] + usage_emissions[i]/2, f"{usage_emissions[i]} t", ha='center', va='center', color='white', fontweight='bold')

# Eksen ve Başlık Ayarları
ax.set_ylabel('Total CO2 Emissions (Metric Tons)', fontsize=12, fontweight='bold')
ax.set_title('Sustainability: 10-Year Carbon Footprint Comparison', fontsize=14, fontweight='bold', color='#5b0017')
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=11, fontweight='bold')
ax.legend(loc='upper right')
ax.yaxis.grid(True, linestyle='--', alpha=0.7)

# Kaydet ve Göster
plt.tight_layout()
plt.savefig('carbon_footprint_comparison_en.png', dpi=300)
plt.show()