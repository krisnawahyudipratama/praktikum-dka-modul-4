import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Menyiapkan Data dari Tabel
data = {
    'Nama': ['Budi', 'Siti', 'Asep', 'Dewi', 'Andi', 'Lestari', 'Joko', 'Rina', 'Fajar', 'Indah', 'Agus', 'Fitri', 'Rudi', 'Maya', 'Hadi', 'Sri', 'Wawan', 'Yuni', 'Bambang', 'Ayu'],
    'Algo': [81.24, 98.52, 91.96, 87.96, 74.68, 74.68, 71.74, 95.99, 88.03, 91.24, 70.62, 99.1, 94.97, 76.37, 75.45, 75.5, 79.13, 85.74, 82.96, 78.74],
    'Matdis': [73.66, 84.86, 71.03, 97.28, 77.76, 89.88, 79.35, 85.6, 86.4, 75.55, 99.09, 93.25, 98.18, 96.84, 87.94, 97.66, 72.65, 75.88, 71.36, 79.76],
    'AI': [95.89, 88.7, 79.93, 71.91, 79.33, 79.76, 91.89, 89.13, 96.62, 84.17, 73.59, 91.4, 92.82, 86.84, 93.13, 84.81, 85.68, 82.83, 70.76, 73.24],
    'Angkatan': [2023, 2024, 2022, 2024, 2023, 2022, 2022, 2022, 2024, 2023, 2022, 2022, 2022, 2024, 2024, 2023, 2024, 2022, 2023, 2022]
}

df = pd.DataFrame(data)

# Menghitung rata-rata nilai per mahasiswa (dari 3 matkul)
df['Rata_Mhs'] = df[['Algo', 'Matdis', 'AI']].mean(axis=1)

# Grouping berdasarkan Angkatan
stats = df.groupby('Angkatan')['Rata_Mhs'].agg(['max', 'min', 'mean']).reset_index()

# 2. Visualisasi dengan Matplotlib
plt.figure(figsize=(10, 6))
x = np.arange(len(stats['Angkatan']))
width = 0.25

plt.bar(x - width, stats['max'], width, label='Maksimum', color='skyblue')
plt.bar(x, stats['mean'], width, label='Rata-rata', color='orange')
plt.bar(x + width, stats['min'], width, label='Minimum', color='salmon')

plt.xlabel('Tahun Angkatan')
plt.ylabel('Nilai')
plt.title('Statistik Nilai Mahasiswa per Angkatan')
plt.xticks(x, stats['Angkatan'])
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()