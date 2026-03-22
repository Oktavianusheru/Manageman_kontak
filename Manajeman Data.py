"Manajemen Data"
kontak_1 = {'nama':"Oktavianus Heru", 'no.hp':"085299745288",'email':"oktavianusheru@gmail.com"}
kontak_2 = {'nama':"Andrini Manggampa", 'no.hp':"085299745299",'email':"andrinimangapa@gmail.com"}
# kontak_3 = {'nama':"Fransiska", 'no.hp':"085299745277",'email':"fransiska@gmail.com"}
# kontak_4 = {'nama':"Anna Febrianti", 'no.hp':"085299745277",'email':"Annafebrianti@gmail.com"}
kontak = [kontak_1,kontak_2]

def melihat_kontak():
    if kontak:
        print("\nKontak Anda: ")
        for num, item in enumerate(kontak, start=1):
            print(f'{num}.{item["nama"]} ({item["no.hp"]}, {item["email"]})')

        while True:
            kembali_kontak = int(input("Tekan Tombol 0 Untuk Kembali Ke Menu Kontak: "))
            if kembali_kontak == 0:
                break
            else:
                print("Anda Salah Memasukan Pilihan,Mohon Coba Lagi")
    else:
        while True:
            kembali_kontak1 = int(input("Kontak Kosong, Tekan Tombol 0 Untuk Kembali Ke Menu Kontak: "))
            if kembali_kontak1 == 0:
                break
            else:
                print("Data Tidak Ditemukan")

def menambahkan_kontak_baru():
    nama = input("Masukkan Nama Anda: ")
    no_hp = input("Masukkan No.HP Anda: ")
    email = input("Masukkan Email Anda: ")
    kontak_baru = {'nama': nama, 'no.hp': no_hp, 'email': email}
    kontak.append(kontak_baru)
    while True:
        kontak_berhasil = int(input("\nKontak Anda Berhasil Di Tambahkan, Tekan 0 untuk kembali ke Menu Kontak: "))
        if kontak_berhasil == 0:
            break
        else:
            print("Maaf Anda Memasukan Pilihan Yang Salah, Mohon Coba Lagi!!!")

def menghapus_kontak():
    if kontak:
        for num, item in enumerate(kontak, start=1):
            print(f'{num}.{item["nama"]} ({item["no.hp"]}, {item["email"]})')
        hapus_kontak = int(input("Pilih No.Kontak Yang Akan DiHapus: "))
        del kontak[hapus_kontak - 1]
        # while True:
        kontak_hapus = int(input("\nkontak Anda Berhasil Di Hapus, Tekan 0 untuk kembali ke Menu Kontak"
                                     "Tekan 1 Untuk Menghapus Kontak: "))
        if kontak_hapus == 0:
            return

        elif kontak_hapus == 1:
            if kontak:
                for num, item in enumerate(kontak, start=1):
                    rint(f'{num}.{item["nama"]} ({item["no.hp"]}, {item["email"]})')
                hapus_kontak = int(input("Pilih No.Kontak Yang Akan DiHapus: "))
                del kontak[hapus_kontak - 1]
            else:
                while True:
                    menu_utama1= int(input("Kontak Kosong,Tekan 0 untuk kembali Ke Menu Utama: "))
                    if menu_utama1 == 0:
                        break

        else:
            print("Maaf Anda Memasukan Pilihan Yang Salah, Mohon Coba Lagi!!!")

while True:
    print("\nMenu Kontak: ")
    print("1. Melihat Semua Kontak")
    print("2. Menambahkan Kontak Baru")
    print("3. Menghapus Kontak")
    print("4. Keluar dari Kontak")

    menu_kontak=input("Masukkan pilihan menu kontak (1,2,3,atau 4): ")
    if menu_kontak == "1":
        melihat_kontak()

    elif menu_kontak == "2":
        menambahkan_kontak_baru()

    elif menu_kontak == "3":
        menghapus_kontak()

    elif menu_kontak =="4":
        break

    else:
        print("Pilihan Menu Kontak Yang Anda Pilih Tidak Ditemukan")
