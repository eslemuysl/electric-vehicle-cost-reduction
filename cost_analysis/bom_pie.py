import matplotlib.pyplot as plt

# Veriler
labels = [
    'Chassis and Body', 'Battery Pack', 'Interior Hardware & Glass', 
    'Motor & Inverter', 'Electronics & Sensor', 'Regulation & Parts'
]
sizes = [9200, 9000, 4500, 4000, 3500, 855]

# Orijinal görsele uygun bordo ve gri tonları
colors = ['#5e1729', '#7c1e34', '#879799', '#99a9aa', '#bec6c8', '#d9dbdc']

# Grafik oluşturma
fig, ax = plt.subplots(figsize=(10, 7))
ax.pie(sizes, labels=[f"{l}\n(${s:,})" for l, s in zip(labels, sizes)], 
       autopct='%1.1f%%', startangle=140, colors=colors, 
       textprops={'fontsize': 10, 'weight': 'bold'})

ax.axis('equal')  # Tam daire olmasını sağlar
plt.title('Premium SUV: Breakdown of BOM (Part) Cost Per Unit Vehicle', fontsize=14, weight='bold', pad=20)
plt.tight_layout()

# PNG olarak kaydetme
plt.savefig('Premium_SUV_BOM_Chart.png', dpi=300, bbox_inches='tight')
print("Grafik başarıyla 'Premium_SUV_BOM_Chart.png' olarak kaydedildi!")