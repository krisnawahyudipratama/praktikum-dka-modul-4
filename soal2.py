import matplotlib.pyplot as plt
import networkx as nx

# Inisialisasi Graf
G = nx.Graph()

# Tambahkan Edge (Jarak antar kota di Pulau Jawa dari soal sebelumnya)
edges = [
    ('Jakarta', 'Bandung', 270), ('Jakarta', 'Cirebon', 327),
    ('Bandung', 'Cirebon', 120), ('Bandung', 'Yogyakarta', 373),
    ('Cirebon', 'Semarang', 305), ('Cirebon', 'Yogyakarta', 210),
    ('Yogyakarta', 'Semarang', 109), ('Yogyakarta', 'Surakarta', 60),
    ('Semarang', 'Surakarta', 97), ('Semarang', 'Surabaya', 369),
    ('Surakarta', 'Surabaya', 370), ('Surabaya', 'Malang', 94)
]
G.add_weighted_edges_from(edges)

# Mengatur Posisi Manual (X=Bujur, Y=Lintang perkiraan agar mirip peta)
pos = {
    'Jakarta': (0, 5),
    'Bandung': (1, 2),
    'Cirebon': (3, 4),
    'Semarang': (6, 4),
    'Yogyakarta': (5, 1),
    'Surakarta': (7, 2),
    'Surabaya': (10, 4),
    'Malang': (10, 1)
}

plt.figure(figsize=(12, 6))

# Gambar Simpul dan Sisi
nx.draw(G, pos, with_labels=True, node_color='lightgreen', 
        node_size=2000, font_size=10, font_weight='bold', edge_color='gray')

# Tampilkan Label Bobot (Jarak)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

plt.title("Visualisasi Graf Peta Kota di Pulau Jawa")
plt.show()