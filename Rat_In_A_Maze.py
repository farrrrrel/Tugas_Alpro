import time
import os


maze1_sederhana = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]

def bersihkan_layar():
    """Fungsi untuk membersihkan terminal secara otomatis layaknya animasi."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_solusi(labirin, solusi_sementara, x_tikus, y_tikus, pesan=""):
    """Mencetak labirin dan posisi tikus step-by-step ke layar CLI."""
    N = len(labirin)
    bersihkan_layar()
    print("=== VISUALISASI RAT IN A MAZE (BACKTRACKING) ===\n")
    print(f"Status: {pesan}\n")
    
    for i in range(N):
        for j in range(N):
            
            if i == x_tikus and j == y_tikus:
                if i == N - 1 and j == N - 1:
                    print(" 🐭 ", end="") 
                else:
                    print(" 🐀 ", end="") 
            elif i == N - 1 and j == N - 1 and solusi_sementara[i][j] != 1:
                print(" 🧀 ", end="") 
             
            elif solusi_sementara[i][j] == 1:
                print(" 🟩 ", end="") 
            elif labirin[i][j] == 0:
                print(" ⬛ ", end="") 
            else:
                print(" ⬜ ", end="") 
        print()
    print("\n================================================")
    
    
    jeda_waktu = 0.8
    time.sleep(jeda_waktu) 

def apakah_aman(labirin, x, y, solusi_sementara):
    """Mengecek apakah tikus bisa berpindah ke koordinat (x, y)."""
    N = len(labirin)
    if x >= 0 and x < N and y >= 0 and y < N and labirin[x][y] == 1 and solusi_sementara[x][y] == 0:
        return True
    return False

def selesaikan_labirin_util(labirin, x, y, solusi_sementara):
    N = len(labirin)
    
    
    if x == N - 1 and y == N - 1 and labirin[x][y] == 1:
        solusi_sementara[x][y] = 1
        print_solusi(labirin, solusi_sementara, x, y, "🎉 NYAM! Tikus berhasil menemukan KEJU! 🧀")
        return True

   
    if apakah_aman(labirin, x, y, solusi_sementara):
        
        solusi_sementara[x][y] = 1
        print_solusi(labirin, solusi_sementara, x, y, f"Maju ke koordinat ({x}, {y})...")

        
        if selesaikan_labirin_util(labirin, x + 1, y, solusi_sementara) == True:
            return True
        if selesaikan_labirin_util(labirin, x, y + 1, solusi_sementara) == True:
            return True
        if selesaikan_labirin_util(labirin, x - 1, y, solusi_sementara) == True:
            return True
        if selesaikan_labirin_util(labirin, x, y - 1, solusi_sementara) == True:
            return True

        
        solusi_sementara[x][y] = 0
        print_solusi(labirin, solusi_sementara, x, y, f"Buntu! ({x}, {y}) BALIK ARAH (Backtrack)...")
        return False

    return False

def mulai_solve(labirin, nama_labirin):
    N = len(labirin)
    solusi_sementara = [[0 for _ in range(N)] for _ in range(N)]
    
    bersihkan_layar()
    print(f"Mempersiapkan {nama_labirin}...")
    time.sleep(2)
    
    if selesaikan_labirin_util(labirin, 0, 0, solusi_sementara) == False:
        bersihkan_layar()
        print(f"=== {nama_labirin} ===")
        print("\n❌ SOLUSI TIDAK DITEMUKAN!")
        print("Tikus sudah mencoba SEMUA jalur dan berulang kali Backtrack, tapi labirin sepenuhnya buntu. 😭")
        return False
        
    return True

if __name__ == "__main__":
   
    mulai_solve(maze1_sederhana, "Labirin 1 (Sederhana 4x4)")
    print("\n🎉 SIMULASI SELESAI! TUGAS SELESAI DENGAN SEMPURNA! 🎉")
