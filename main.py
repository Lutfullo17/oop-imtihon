import re
import qrcode
import os
from reportlab.pdfgen import canvas
from datetime import datetime
class Product:
    def __init__(self, name, narxi, miqdor, muddati):
        self.name = name
        self.narxi = narxi
        self.miqdor = miqdor
        self.muddati = muddati


    def edit(self):
        field = input("1. Name \n 2. Narxi \n 3. Miqdori \n 4. Muddati \n 5. Exit \n  : ")
        new_field = input("Yangi Kiriting: ")
        if field == "1":
            self.name = new_field
            print("Name Tahrirlandi")
        elif field == '2':
            self.narxi = new_field
            print("Narxi Tahrirlandi")
        elif field == '3':
            self.miqdor = new_field
            print("Miqdori Tahrirlandi")
        elif field == '4':
            self.muddati = str(new_field)
            print("Muddati Tahrirlandi")
        elif field == '5':
            print("Exit")
            return
        else:
            print("Faqat (1-5) ")

class User:
    def __init__(self, name, family, username, password, phone,role="user", balans=0):
        self.name = name
        self.family = family
        self.username = username
        self.password = password
        self.phone = phone
        self.balans = balans
        self.role = role
        self.savat = Savat(self)

class Savat:
    def __init__(self,user):
        self.user = user
        self.savatall = []
        self.jaminaxr = 0

class Order:
    def __init__(self, order_id, user, maxsulot, sana):
        self.order_id = order_id
        self.user = user
        self.maxsulot = maxsulot
        self.umumiysumma = 0
        self.sana = sana


class Market:
    def __init__(self):
        self.username = "admin"
        self.password = "1234"
        self.current_user = None
        self.maxsulots = []
        self.users = []
        self.orders = []
        self.umumiysumma = 0

    def checkout(self):
        savat = self.current_user.savat.savatall
        umumiy = self.current_user.savat.jaminaxr

        if not savat:
            print("Savat bo'sh!")
            return

        file_name = "chek.pdf"

        # QR kod yaratish
        qr_data = f"To'lov: {umumiy} so'm | User: {self.current_user.username}"
        qr_img = qrcode.make(qr_data)
        qr_img.save("qr.png")

        # PDF yaratish
        pdf = canvas.Canvas(file_name)
        pdf.setFont("Helvetica", 12)

        pdf.drawString(100, 800, "---------- CHEK ----------")
        pdf.drawString(100, 780, f"Sana: {datetime.now().strftime('%Y-%m-%d %H:%M')}")

        y = 750
        for item in savat:
            pdf.drawString(100, y,
                           f"{item['Nomi']}  x{item['Miqdor']}  = {item['Jami Narx']} so'm")
            y -= 20

        pdf.drawString(100, y - 20, f"Umumiy summa: {umumiy} so'm")

        # QR kodni PDFga qo'yish
        pdf.drawImage("qr.png", 100, y - 200, width=150, height=150)

        pdf.save()

        print("Chek tayyor: chek.pdf ✔")

        # 🟢 AUTO-OPEN (FAQAT WINDOWS)
        try:
            os.startfile(file_name)
            print("Chek avtomatik ochildi!")
        except:
            print("PDFni qo'lda oching: chek.pdf")

    def ruyxat(self):
        while True:
            name = input("Name: ")
            if re.fullmatch(r"[A-Za-z]+", name):
                break
            print("❗ Name faqat harflardan iborat bo‘lishi kerak")

        while True:
            family = input("Family: ")
            if re.fullmatch(r"[A-Za-z]+", family):
                break
            print("❗ Family faqat harflardan iborat bo‘lishi kerak")


        while True:
            username = input("Username: ")
            if re.fullmatch(r"[A-Za-z0-9_]{4,15}", username):
                break
            print("❗ Username 4–15 belgidan iborat bo‘lishi va faqat harf/raqam bo‘lishi kerak")


        while True:
            password = input("Password: ")
            if re.fullmatch(r"\d{4}", password):
                password = int(password)
                break
            print("❗ Password faqat raqam va 4 xonali bo‘lishi kerak")


        while True:
            phone = input("Phone: ")
            if re.fullmatch(r"9\d{8}", phone):
                phone = int(phone)
                break
            print("❗ Telefon raqami 9 bilan boshlanib 9 xonali bo‘lishi kerak (masalan: 901234567)")

        while True:
            balans = input("Balans: ")
            if re.fullmatch(r"\d+", balans):
                balans = int(balans)
                break
            print("❗ Balans faqat raqam bo‘lishi kerak")

        user = User(name, family, username, password, phone,"user", balans)
        self.users.append(user)
        print("✅ Foydalanuvchi muvaffaqiyatli qo‘shildi!")

    def view_user(self):
        if not self.users:
            print("Userlar Mavjud emas")
            return
        count = 0
        for i in self.users:
            count += 1
            print(f"{count}. Name: {i.name}, Family: {i.family}, Username: {i.username}, Password: {i.password}, Phone: {i.phone}, Balans: {i.balans} ")

    def add_maxsulot(self):
        print("Maxsulot qo'shish")
        while True:
            name = input("Name: ")
            if re.fullmatch(r"[A-Za-z]+", name):
                break
            print("❗ Name faqat harflardan iborat bo‘lishi kerak")


        while True:
            narxi = input("Narxini kiriting: ")
            if narxi.isdigit():
                narxi = int(narxi)
                break
            print("❗ Narx faqat raqam bo‘lishi kerak")

        while True:
            miqdor = input("Soni/Kg Kiriting: ")
            if miqdor.isdigit():
                miqdor = int(miqdor)
                break
            print("❗ Miqdor faqat raqam bo‘lishi kerak")

        while True:
            muddati = input("Amal qilish mudatini kiriting: ")
            if re.fullmatch(r"^(0[1-9]|[12][0-9]|3[01])\.(0[1-9]|1[0-2])\.(19|20)\d\d$", muddati):
                break
            print("❗ Muddati faqat Sana bo‘lishi kerak")

        pro = Product(name,narxi,miqdor,muddati)
        self.maxsulots.append(pro)
        print("✅ Maxsulot muvaffaqiyatli Qo'shildi")



    def login(self):
        name = input("Username: ")
        password = input("Password: ")

        for item in self.users:
            if item.username == name and str(item.password) == password:
                self.current_user = item
                print("✅ User Managerdasiz!")
                self.user_manager()
                return
        if name == self.username and password == str(self.password):
            print("✅ Admin Managerdasiz!")
            self.admin_manager()
            return
        print("Login Yoki Parol Xato")


    def view_maxsulot(self):
        if not self.maxsulots:
            print("Maxsulotlar mavjud emas")
            return
        count = 0
        for item in self.maxsulots:
            count += 1
            print(f"{count}, Name: {item.name}, Narxi: {item.narxi}, Miqdor: {item.miqdor}, Muddati: {item.muddati}.")

    def delete_maxsulot(self):
        if not self.maxsulots:
            print("Maxsulotlar mavjud emas")
            return

        self.view_maxsulot()

        try:
            index = int(input("Maxsulot raqamini kiriting: "))
        except ValueError:
            print("❗ Faqat raqam kiriting!")
            return

        if index < 1 or index > len(self.maxsulots):
            print("Bunday maxsulot mavjud emas")
            return
        maxsulot = self.maxsulots.pop(index-1)
        print(f"{maxsulot.name}, Maxsuloti O'chirildi")

    def edit_pro(self):
        if not self.maxsulots:
            print("Maxsulotlar mavjud emas")
            return
        self.view_maxsulot()
        try:
            tanla = int(input("Tanlang: "))
        except ValueError:
            print("Faqat raqam bulishi kk")
            return
        if tanla < 1 or tanla > len(self.maxsulots):
            print("Bunday Maxsulot Mavjud emas ")
        p = self.maxsulots[tanla -1]
        p.edit()



    def sotib_olish(self):
        print("== Sotib Olish ==")
        if not self.maxsulots:
            print("Maxsulotlar mavjud emas")
            return

        count = 0
        for item in self.maxsulots:
            count += 1
            print(f"{count}, Name: {item.name}, Narxi: {item.narxi}, Miqdor: {item.miqdor}.")
        while True:
            tanla = input("Maxsulot Raqamini kiriting: ")

            if not tanla.isdigit():
                print("❗ Tanlov Faqat Raqam bulishhi kerak ")
                continue

            tanla = int(tanla)

            if tanla < 1 or tanla > len(self.maxsulots):
                print("❗ Bunday maxsulot mavjud emas!")
                continue
            break
        maxsulot = self.maxsulots[tanla - 1]

        while True:
            miqdor = input(f"{maxsulot.name}, dan Qancha Miqdor Kiriting: ")

            if not miqdor.isdigit():
                print("❗ Miqdor faqat raqam bo‘lishi kerak!")
                return
            miqdor = int(miqdor)

            if miqdor > maxsulot.miqdor:
                print("Bizda buncha Maxsulot yo'q")
                return

            jami_narx = miqdor * maxsulot.narxi
            print(f"Jami Narx: {jami_narx}")
            user1 = {
                'Nomi': maxsulot.name,
                'Narxi': maxsulot.narxi,
                'Miqdor': miqdor,
                'Jami Narx': jami_narx
            }
            self.current_user.savat.savatall.append(user1)

            self.current_user.savat.jaminaxr += jami_narx

            maxsulot.miqdor -= miqdor
            print("Maxsulot Savat Qo'shildi")
            break

    def delete_savat(self):
        if not self.current_user.savat.savatall:
            print("Maxsulotlar Mavjud emas ")
            return
        count = 0
        for i in self.current_user.savat.savatall:
            count += 1
            print(f"{count}. Name: {i['Nomi']}, Narxi: {i['Narxi']}, Miqdor: {i['Miqdor']}, Jami Narx: {i['Jami Narx']}")

        try:
            tanlov = int(input("Maxsulot Tanlang: "))
        except ValueError:
            print("Faqat raqam kiritinng")
            return

        if tanlov < 1 or tanlov > len(self.current_user.savat.savatall):
            print("Bunday Maxsulot mavjud emas")
            return

        uchir = self.current_user.savat.savatall.pop(tanlov - 1)
        self.current_user.savat.jaminaxr -= uchir['Jami Narx']
        print("Savatdan O'chirldi")

    def tulov(self):
        if not self.current_user.savat.savatall:
            print("Maxsulotlar Mavjud emas ")
            return

        umumiy = self.current_user.savat.jaminaxr
        print(f"Umumiy Narx: {umumiy} So'm")

        if self.current_user.balans < umumiy:
            print("Balansda mablag' yetarli emas")
            return

        self.current_user.balans -= umumiy


        self.umumiysumma += umumiy
        self.checkout()
        self.current_user.savat.savatall.clear()
        self.current_user.savat.jaminaxr = 0



        print("To'lov amalga oshirildi")

    def view_savat(self):
        if not self.current_user.savat.savatall:
            print("Maxsulotlar Mavjud emas ")
            return
        count = 0
        for i in self.current_user.savat.savatall:
            count += 1
            print(f"{count}. Name: {i['Nomi']}, Narxi: {i['Narxi']}, Miqdor: {i['Miqdor']}, Jami Narx: {i['Jami Narx']}")

        print(f"\n🧾 Umumiy summa: {self.current_user.savat.jaminaxr} so'm\n")

        print("1. Maxsulotga To'lov  \n2. Maxsulot O'chirish \n3. Orqaga")
        tanlov = int(input("Tanlang: "))
        if tanlov == 1:
            self.tulov()
        elif tanlov == 2:
            self.delete_savat()
        elif tanlov == 3:
            return
        else:
            print("Faqat (1-3) tanlang")



    def balans_qoshish(self):
        print(f"Hozirgi Balans: {self.current_user.balans} So'm")
        summa = input("Pul kiriting: ")
        if not summa.isdigit():
            print("Pulingiz Faqat Raqam bulish kerak ")
            return

        summa = int(summa)
        if summa <= 0:
            print("0 dan katta bulish kerak")
            return

        self.current_user.balans += summa
        print("Balans pul Qo'shildi")


    def menu(self):
        while True:
            kod = input("1. Log in \n 2. Register \n : ")
            if kod == "1":
                self.login()
            elif kod == "2":
                self.ruyxat()
            else:
                print("Faqat (1-2) Tanlang")
                break


    def admin_manager(self):
        while True:
            kod = input("1. Maxsulot Ko'rish \n2. Maxsulot Qo'shish \n3. Maxsulot Tahrirlash \n4. Maxsulot O'chirish \n5. Userlarni Ko'rish \n6. Login \n 7. Exit \n : ")
            if kod == '1':
                self.view_maxsulot()
            elif kod == '2':
                self.add_maxsulot()
            elif kod == '3':
                self.edit_pro()
            elif kod == '4':
                self.delete_maxsulot()
            elif kod == '5':
                self.view_user()
            elif kod == '6':
                self.login()
            elif kod == '7':
                print("Tizimdan chiqdingiz")
                break
            else:
                print("Faqat (1-6) Tanlang ")

    def user_manager(self):
        while True:
            kod = input("1. Maxsulot ko'rish \n 2. Xarid Qilish \n 3. Savatni Ko'rish \n 4. Pul kiritish\n 5. Login \n 6. Exit \n :  ")
            if kod == '1':
                self.view_maxsulot()
            elif kod == '2':
                self.sotib_olish()
            elif kod == '3':
                self.view_savat()
            elif kod == '4':
                self.balans_qoshish()
            elif kod == '5':
                self.login()
            elif kod == '6':
                print("Tizimdan chiqdingiz")
                break
            else:
                print("Faqat (1-6) Tanlang ")



a1 = Market()
a11 = User("Ali", "Aliyev", "user", 1111, 989898989, balans=6566)
a12 = User("Vali", "Aliyev", "user15", 5555, 989898989, balans=5445)
a1.users.append(a11)
a1.users.append(a12)

b11 = Product("olma", 15,50,"10.12.2025")
b12 = Product("non", 5,20,"10.12.2026")
a1.maxsulots.append(b11)
a1.maxsulots.append(b12)

a1.menu()
