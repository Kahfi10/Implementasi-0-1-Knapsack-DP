# IMPLEMENTASI ALGORITMA BACKTRACKING (0/1 KNAPSACK)
# Studi Kasus: Loadout Misi Infiltrasi Cyber
# Oleh: [Nama Anda]

items = [
    {"nama": "Rugged Laptop",       "berat": 3, "nilai": 90},
    {"nama": "Drone Surveillance",  "berat": 2, "nilai": 75},
    {"nama": "Hydraulic Cutter",    "berat": 8, "nilai": 40},
    {"nama": "WiFi Pineapple",      "berat": 1, "nilai": 60},
    {"nama": "RFID Cloner",         "berat": 1, "nilai": 55},
    {"nama": "Night Vision Goggles","berat": 2, "nilai": 80},
    {"nama": "Portable Server",     "berat": 6, "nilai": 50},
    {"nama": "Climbing Rope",       "berat": 5, "nilai": 30},
    {"nama": "Signal Jammer",       "berat": 4, "nilai": 65},
    {"nama": "Backup Battery Array","berat": 7, "nilai": 35}
]

MAX_CAPACITY = 25
n = len(items)
max_profit = 0
best_solution = []

def knapsack_backtracking(index, current_weight, current_profit, current_solution):
    global max_profit, best_solution
    
    # Basis: Cek Batas
    if current_weight > MAX_CAPACITY:
        return # PRUNING terjadi di sini

    # Basis: Daun tercapai
    if index == n:
        if current_profit > max_profit:
            max_profit = current_profit
            best_solution = current_solution[:]
        return

    # Cabang Kiri: Ambil Item (x=1)
    current_solution[index] = 1
    # Pengecekan awal (Pruning Early Detection) agar tidak masuk rekursi jika sudah overload
    if current_weight + items[index]["berat"] <= MAX_CAPACITY:
        knapsack_backtracking(index + 1, 
                              current_weight + items[index]["berat"], 
                              current_profit + items[index]["nilai"], 
                              current_solution)
    
    # Cabang Kanan: Tidak Ambil Item (x=0)
    current_solution[index] = 0
    knapsack_backtracking(index + 1, current_weight, current_profit, current_solution)

# Eksekusi
initial_solution = [0] * n
knapsack_backtracking(0, 0, 0, initial_solution)

# OUTPUT
print(f"Nilai Maksimum (Z): {max_profit}")
print(f"Total Berat: {sum(items[i]['berat'] for i in range(n) if best_solution[i]==1)} kg")
print("Daftar Item Terpilih:")
for i in range(n):
    if best_solution[i] == 1:
        print(f"- {items[i]['nama']} (B:{items[i]['berat']}, N:{items[i]['nilai']})")