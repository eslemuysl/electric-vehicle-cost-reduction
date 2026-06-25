import matplotlib.pyplot as plt
import numpy as np

# 1. VERİ SETİNİ TANIMLAMA (Excel'den Gelen Özet Veriler)
categories = ['BOM', 'CAPEX + OPEX', 'Logistic', 'LCCA for 10 years']
tr_costs = [31035.47, 6200.00, 8950.00, 9406.00]
usa_costs = [40805.13, 9000.00, 13750.00, 21485.00]

# X eksenindeki konumları ayarlamak için numpy kullanıyoruz
x = np.arange(len(categories))
width = 0.35 # Sütunların kalınlığı

# ---------------------------------------------------------
# GRAFİK 1: TÜRKİYE VS ABD TCO KIYASLAMASI (BAR CHART)
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))

# Sütunları çizdiriyoruz. Bordo (#800020) ve Gri (#7f8c8d) kurumsal renklerimiz.
rects1 = ax.bar(x - width/2, tr_costs, width, label='Turkey ($)', color='#800020')
rects2 = ax.bar(x + width/2, usa_costs, width, label='USA ($)', color='#7f8c8d')

# Eksen isimleri ve başlıklar
ax.set_ylabel('Cost (USD)', fontsize=12, fontweight='bold')
ax.set_title('Turkey and USA: Comparison of TCO and Cost Breakdown', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=10, fontweight='bold')
ax.legend()
ax.yaxis.grid(True, linestyle='--', alpha=0.7) # Arka plana okumayı kolaylaştıran ızgara ekliyoruz

# Sütunların tepesine rakamları otomatik yazdıran fonksiyon
def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'${int(height):,}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10)

autolabel(rects1)
autolabel(rects2)

plt.tight_layout()
plt.savefig('tco_bar_chart2.png', dpi=300) # Yüksek çözünürlüklü (300 dpi) kaydet
plt.show()

# ---------------------------------------------------------
# GRAFİK 2: TÜRKİYE MALİYET KIRILIMI (DONUT CHART)
# ---------------------------------------------------------
fig2, ax2 = plt.subplots(figsize=(8, 8))

# Yüzdelik dilimlerin isimleri ve oranları
labels = ['BOM\n%55.8', 'CAPEX + OPEX\n%11.2', 'Logistic\n%16.1', 'LCCA (10 Years)\n%16.9']
sizes = tr_costs
colors = ['#800020', '#A52A2A', '#7f8c8d', '#bdc3c7'] # Bordo ve gri tonlamaları
explode = (0.05, 0, 0, 0)  # BOM parçasını (en büyük maliyet) hafifçe dışarı çıkarıp vurguluyoruz

# Pasta grafiğini çizdiriyoruz
ax2.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='', 
        shadow=False, startangle=140, textprops={'fontsize': 11, 'fontweight': 'bold'})

ax2.set_title('Turkey: Total Cost of Ownership (TCO) Breakdown', fontsize=14, fontweight='bold')

# Pasta grafiğini "Donut" grafiğine çeviren sihirli hamle: Ortaya beyaz bir daire eklemek
centre_circle = plt.Circle((0,0),0.70,fc='white')
fig2.gca().add_artist(centre_circle)

# Donut'ın tam ortasına toplam maliyeti yazdırıyoruz
plt.text(0, 0, f'Total TCO\n$55,591', ha='center', va='center', fontsize=14, fontweight='bold', color='#800020')

plt.tight_layout()
plt.savefig('tco_donut_chart.png', dpi=300)
plt.show()