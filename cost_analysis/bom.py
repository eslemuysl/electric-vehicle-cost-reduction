import matplotlib.pyplot as plt
import squarify # Treemap çizmek için özel kütüphane

# 1. VERİ SETİ: Ozan'ın BOM sekmesindeki Türkiye maliyet kırılımı ($)
components = [
    'Chassis and Body\n($9.200)', 
    'Battery Pack\n(68 kWh)\n($9.000)', 
    'Interior Hardware & Glass\n($4.500)', 
    'Motor & Inverter\n($4.000)', 
    'Electronics & Sensor\n($3.500)', 
    'Regulation & R&D\n($855)' # 750$ Homologasyon + 85$ Ar-Ge + 20$ İşçilik
]
costs = [9200, 9000, 4500, 4000, 3500, 855]

# Bordo, Gri ve Siyahın tonlarından oluşan kurumsal paletimiz
colors = ['#5b0017', '#800020', '#7f8c8d', '#95a5a6', '#bdc3c7', '#d3d3d3']

# 2. GRAFİK OLUŞTURMA
fig, ax = plt.subplots(figsize=(12, 7))

# squarify kütüphanesi ile alanları maliyetlerin büyüklüğüne göre bölüyoruz
squarify.plot(sizes=costs, label=components, color=colors, alpha=0.9, 
              edgecolor="white", linewidth=2, text_kwargs={'fontsize': 11, 'fontweight': 'bold', 'color': 'white'})

# Arka plan ve başlık ayarları
plt.title('Premium SUV: Breakdown of BOM (Part) Cost Per Unit Vehicle', fontsize=16, fontweight='bold', pad=20)
plt.axis('off') # Eksen çizgilerini kaldırıyoruz çünkü treemap'te gereksiz

plt.tight_layout()
plt.savefig('bom_treemap_chart.png', dpi=300)
plt.show()