# Program Voting dengan Python

print("=== Program Voting ===")
print("Pilih makanan yang ingin kamu pilih:")
print("1. Kwetiau")
print("2. tteokbeokki")
print("3. Ramen")

# Input vote dari pengguna
vote = input("Masukkan nomor pilihan (1/2/3): ")

# Mengecek pilihan dengan if-else
if vote == "1":
    print("Kamu memilih Kwetiau!")
elif vote == "2":
    print("Kamu memilih tteokbeokki!")
elif vote == "3":
    print("Kamu memilih Ramen!")
else:
    print("Pilihan tidak valid. Harap masukkan 1, 2, atau 3.")