def main():
    print("Program Bangun Datar")
    nama = input("Masukkan nama: ")

    bangun = ["Persegi", "Persegi Panjang", "Segitiga", "Lingkaran"]

    hitung = "ya"
    while hitung == "ya":
        print("\nDaftar Bangun Datar:")
        i = 0
        while i < len(bangun):
            print(i + 1, bangun[i])
            i += 1

        pilih = int(input("Pilih bangun datar (1-4): "))

        if pilih == 1:
            s = float(input("Masukkan sisi: "))
            keliling = 4 * s
            luas = s * s
            print("Keliling =", keliling)
            print("Luas =", luas)

        elif pilih == 2:
            p = float(input("Masukkan panjang: "))
            l = float(input("Masukkan lebar: "))
            keliling = 2 * (p + l)
            luas = p * l
            print("Keliling =", keliling)
            print("Luas =", luas)

        elif pilih == 3:
            a = float(input("Masukkan sisi a: "))
            b = float(input("Masukkan sisi b: "))
            c = float(input("Masukkan sisi c: "))
            alas = float(input("Masukkan alas: "))
            tinggi = float(input("Masukkan tinggi: "))
            keliling = a + b + c
            luas = 0.5 * alas * tinggi
            print("Keliling =", keliling)
            print("Luas =", luas)

        elif pilih == 4:
            r = float(input("Masukkan jari-jari: "))
            keliling = 2 * 3.14 * r
            luas = 3.14 * r * r
            print("Keliling =", keliling)
            print("Luas =", luas)

        else:
            print("\nTerima kasih", nama)
            print("Selesai")
            return

        hitung = input("\nHitung lagi? (ya/tidak): ")

    print("\nTerima kasih", nama)
    print("Selesai")


main()
