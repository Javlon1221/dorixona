import json
import os
from datetime import datetime

# ==================== YORDAMCHI FUNKSIYALAR ====================

def tozalash():
    """Ekranni tozalash"""
    os.system('cls' if os.name == 'nt' else 'clear')

def chiroyli_chiqar(text, ramka='═', uzunlik=60):
    """Matnni chiroyli ramka ichida chiqarish"""
    print(f"\n╔{ramka * uzunlik}╗")
    print(f"║{text.center(uzunlik)}║")
    print(f"╚{ramka * uzunlik}╝\n")

def fayl_ochish(fayl_nomi):
    """JSON fayldan ma'lumotlarni o'qish"""
    try:
        with open(fayl_nomi, "r", encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def fayl_yozish(fayl_nomi, malumotlar):
    """JSON faylga ma'lumotlarni yozish"""
    with open(fayl_nomi, "w", encoding='utf-8') as f:
        json.dump(malumotlar, f, indent=4, ensure_ascii=False)

def raqam_kiritish(xabar, turi='int', majburiy=True):
    """Raqam kiritishni tekshirish bilan"""
    while True:
        try:
            qiymat_str = input(xabar).strip()
            
            # Agar majburiy emas va bo'sh bo'lsa, None qaytarish
            if not majburiy and not qiymat_str:
                return None
            
            if turi == 'int':
                qiymat = int(qiymat_str)
                if qiymat < 0:
                    print("❌ Manfiy qiymat kiritish mumkin emas!")
                    continue
            elif turi == 'float':
                qiymat = float(qiymat_str)
                if qiymat < 0:
                    print("❌ Manfiy qiymat kiritish mumkin emas!")
                    continue
            return qiymat
        except ValueError:
            print(f"❌ Noto'g'ri qiymat! {'Butun son' if turi == 'int' else 'Raqam'} kiriting.")

def kutish():
    """Davom etish uchun kutish"""
    input("\n⏎ Davom etish uchun Enter tugmasini bosing...")

# ==================== ASOSIY FUNKSIYALAR ====================

def yangi_dori_qoshish():
    """Yangi dori qo'shish funksiyasi"""
    tozalash()
    chiroyli_chiqar("➕ YANGI DORI QO'SHISH", '═')
    
    dorilar = fayl_ochish("dorilar.json")
    
    nomi = input("📝 Dori nomi: ").strip()
    if not nomi:
        print("❌ Dori nomi bo'sh bo'lishi mumkin emas!")
        kutish()
        return
    
    # Dori allaqachon mavjud yoki yo'qligini tekshirish
    for dori in dorilar:
        if dori['nomi'].lower() == nomi.lower():
            print(f"⚠️  '{nomi}' nomdagi dori allaqachon mavjud!")
            kutish()
            return
    
    narxi = raqam_kiritish("💰 Narxi (so'm): ", 'float')
    soni = raqam_kiritish("📦 Soni (dona): ", 'int')
    ishlab_chiqaruvchi = input("🏭 Ishlab chiqaruvchi: ").strip()
    
    yangi_dori = {
        "nomi": nomi,
        "narxi": narxi,
        "soni": soni,
        "ishlab_chiqaruvchi": ishlab_chiqaruvchi,
        "qoshilgan_vaqt": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    dorilar.append(yangi_dori)
    fayl_yozish("dorilar.json", dorilar)
    
    chiroyli_chiqar(f"✅ '{nomi}' muvaffaqiyatli qo'shildi!", '─')
    kutish()

def dorilarni_korish():
    """Barcha dorilarni jadval ko'rinishida ko'rsatish"""
    tozalash()
    chiroyli_chiqar("📋 DORILAR RO'YXATI", '═')
    
    dorilar = fayl_ochish("dorilar.json")
    
    if not dorilar:
        chiroyli_chiqar("📭 Ro'yxat bo'sh! Avval dori qo'shing.", '─')
        kutish()
        return
    
    # Jadval sarlavhasi
    print("╔════╦════════════════════════════╦══════════════╦════════╦══════════════════════╗")
    print("║ №  ║ Dori nomi                  ║ Narxi        ║ Qoldiq ║ Ishlab chiqaruvchi   ║")
    print("╠════╬════════════════════════════╬══════════════╬════════╬══════════════════════╣")
    
    # Dorilar ro'yxati
    for idx, dori in enumerate(dorilar, 1):
        nomi = dori['nomi'][:26]
        narxi = f"{dori['narxi']:.2f}"
        soni = str(dori['soni'])
        ishlab = dori['ishlab_chiqaruvchi'][:20]
        
        # Kam qolgan dorilarni belgilash
        belgi = "⚠️ " if dori['soni'] <= 5 else "   "
        
        print(f"║{belgi}{idx:<2} ║ {nomi:<26} ║ {narxi:>12} ║ {soni:>6} ║ {ishlab:<20} ║")
    
    print("╚════╩════════════════════════════╩══════════════╩════════╩══════════════════════╝")
    print("\n⚠️  - Qoldiq 5 ta yoki undan kamroq")
    kutish()

def dori_sotish():
    """Dori sotish funksiyasi"""
    tozalash()
    chiroyli_chiqar("💊 DORI SOTISH", '═')
    
    dorilar = fayl_ochish("dorilar.json")
    
    if not dorilar:
        chiroyli_chiqar("📭 Ro'yxat bo'sh! Avval dori qo'shing.", '─')
        kutish()
        return
    
    # Dorilar ro'yxatini ko'rsatish
    for idx, dori in enumerate(dorilar, 1):
        print(f"{idx}. {dori['nomi']} - Qoldiq: {dori['soni']} dona - Narxi: {dori['narxi']:.2f} so'm")
    
    print()
    tanlov = raqam_kiritish("🔢 Qaysi dori sotiladi? (Raqamini kiriting): ", 'int')
    
    if not 1 <= tanlov <= len(dorilar):
        print("❌ Noto'g'ri raqam kiritildi!")
        kutish()
        return
    
    tanlangan_dori = dorilar[tanlov - 1]
    print(f"\n✅ Tanlandi: {tanlangan_dori['nomi']}")
    print(f"   Mavjud: {tanlangan_dori['soni']} dona")
    
    miqdor = raqam_kiritish("📦 Nechta sotiladi? ", 'int')
    
    if miqdor == 0:
        print("❌ Miqdor 0 dan katta bo'lishi kerak!")
        kutish()
        return
    
    if tanlangan_dori['soni'] < miqdor:
        print(f"❌ Yetarli mahsulot yo'q! Qoldiq: {tanlangan_dori['soni']} dona")
        kutish()
        return
    
    # Sotuvni amalga oshirish
    umumiy_narx = miqdor * tanlangan_dori['narxi']
    dorilar[tanlov - 1]['soni'] -= miqdor
    fayl_yozish("dorilar.json", dorilar)
    
    # Sotuv tarixini saqlash
    sotuv = {
        "dori_nomi": tanlangan_dori['nomi'],
        "miqdor": miqdor,
        "birlik_narxi": tanlangan_dori['narxi'],
        "umumiy_narx": umumiy_narx,
        "sotuv_vaqti": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    sotuvlar = fayl_ochish("sotuvlar.json")
    sotuvlar.append(sotuv)
    fayl_yozish("sotuvlar.json", sotuvlar)
    
    # Natija
    print("\n" + "="*60)
    print(f"✅ SOTUV MUVAFFAQIYATLI AMALGA OSHIRILDI!")
    print(f"   Dori: {tanlangan_dori['nomi']}")
    print(f"   Miqdor: {miqdor} dona")
    print(f"   Umumiy summa: {umumiy_narx:.2f} so'm")
    print(f"   Qoldiq: {dorilar[tanlov - 1]['soni']} dona")
    print("="*60)
    
    kutish()

def sotuvlar_tarixini_korish():
    """Barcha sotuvlar tarixini ko'rsatish"""
    tozalash()
    chiroyli_chiqar("📊 SOTUVLAR TARIXI", '═')
    
    sotuvlar = fayl_ochish("sotuvlar.json")
    
    if not sotuvlar:
        chiroyli_chiqar("📭 Hali hech qanday sotuv amalga oshirilmagan!", '─')
        kutish()
        return
    
    # Jadval sarlavhasi
    print("╔════╦════════════════════════╦════════╦══════════════╦══════════════╦═══════════════════╗")
    print("║ №  ║ Dori nomi              ║ Miqdor ║ Birlik narxi ║ Umumiy narx  ║ Sotuv vaqti       ║")
    print("╠════╬════════════════════════╬════════╬══════════════╬══════════════╬═══════════════════╣")
    
    umumiy_summa = 0
    for idx, sotuv in enumerate(sotuvlar, 1):
        nomi = sotuv['dori_nomi'][:22]
        miqdor = str(sotuv['miqdor'])
        
        # Eski va yangi formatni qo'llab-quvvatlash
        if 'birlik_narxi' in sotuv:
            birlik = f"{sotuv['birlik_narxi']:.2f}"
        else:
            # Eski format: birlik narxini hisoblash
            birlik = f"{sotuv['umumiy_narx'] / sotuv['miqdor']:.2f}"
        
        umumiy = f"{sotuv['umumiy_narx']:.2f}"
        vaqt = sotuv['sotuv_vaqti']
        
        umumiy_summa += sotuv['umumiy_narx']
        
        print(f"║ {idx:<2} ║ {nomi:<22} ║ {miqdor:>6} ║ {birlik:>12} ║ {umumiy:>12} ║ {vaqt:<17} ║")
    
    print("╚════╩════════════════════════╩════════╩══════════════╩══════════════╩═══════════════════╝")
    print(f"\n💰 JAMI SOTUV SUMMASI: {umumiy_summa:.2f} so'm")
    
    kutish()

def dori_qidirish():
    """Dori nomini qidirish"""
    tozalash()
    chiroyli_chiqar("🔍 DORI QIDIRISH", '═')
    
    dorilar = fayl_ochish("dorilar.json")
    
    if not dorilar:
        chiroyli_chiqar("📭 Ro'yxat bo'sh!", '─')
        kutish()
        return
    
    qidiruv = input("🔎 Dori nomini kiriting: ").strip().lower()
    
    if not qidiruv:
        print("❌ Qidiruv so'zi bo'sh bo'lishi mumkin emas!")
        kutish()
        return
    
    topilganlar = [d for d in dorilar if qidiruv in d['nomi'].lower()]
    
    if not topilganlar:
        print(f"\n❌ '{qidiruv}' so'zi bo'yicha hech narsa topilmadi!")
        kutish()
        return
    
    print(f"\n✅ {len(topilganlar)} ta natija topildi:\n")
    
    for idx, dori in enumerate(topilganlar, 1):
        print(f"{idx}. {dori['nomi']}")
        print(f"   💰 Narxi: {dori['narxi']:.2f} so'm")
        print(f"   📦 Qoldiq: {dori['soni']} dona")
        print(f"   🏭 Ishlab chiqaruvchi: {dori['ishlab_chiqaruvchi']}")
        print(f"   📅 Qo'shilgan: {dori['qoshilgan_vaqt']}")
        print()
    
    kutish()

def dori_tahrirlash():
    """Dori ma'lumotlarini tahrirlash"""
    tozalash()
    chiroyli_chiqar("✏️  DORI TAHRIRLASH", '═')
    
    dorilar = fayl_ochish("dorilar.json")
    
    if not dorilar:
        chiroyli_chiqar("📭 Ro'yxat bo'sh!", '─')
        kutish()
        return
    
    # Dorilar ro'yxatini ko'rsatish
    for idx, dori in enumerate(dorilar, 1):
        print(f"{idx}. {dori['nomi']} - Narxi: {dori['narxi']:.2f} - Qoldiq: {dori['soni']}")
    
    print()
    tanlov = raqam_kiritish("🔢 Qaysi dorini tahrirlaysiz? (Raqamini kiriting): ", 'int')
    
    if not 1 <= tanlov <= len(dorilar):
        print("❌ Noto'g'ri raqam!")
        kutish()
        return
    
    dori = dorilar[tanlov - 1]
    print(f"\n✅ Tahrirlash uchun tanlandi: {dori['nomi']}\n")
    
    # Tahrirlash menyusi
    print("Nimani o'zgartirmoqchisiz?")
    print("1. Nomi")
    print("2. Narxi")
    print("3. Soni")
    print("4. Ishlab chiqaruvchi")
    print("5. Bekor qilish")
    
    tanlov2 = input("\nTanlang (1-5): ").strip()
    
    if tanlov2 == "1":
        yangi_nomi = input(f"Yangi nomi [{dori['nomi']}]: ").strip()
        if yangi_nomi:
            dori['nomi'] = yangi_nomi
        else:
            print("❌ Nomi bo'sh bo'lishi mumkin emas!")
            kutish()
            return
    elif tanlov2 == "2":
        print(f"Hozirgi narxi: {dori['narxi']:.2f} so'm")
        yangi_narxi = raqam_kiritish("Yangi narxi: ", 'float')
        dori['narxi'] = yangi_narxi
    elif tanlov2 == "3":
        print(f"Hozirgi soni: {dori['soni']} dona")
        yangi_soni = raqam_kiritish("Yangi soni: ", 'int')
        dori['soni'] = yangi_soni
    elif tanlov2 == "4":
        yangi_ishlab = input(f"Yangi ishlab chiqaruvchi [{dori['ishlab_chiqaruvchi']}]: ").strip()
        if yangi_ishlab:
            dori['ishlab_chiqaruvchi'] = yangi_ishlab
        else:
            print("⚠️  Ishlab chiqaruvchi o'zgartirilmadi")
    elif tanlov2 == "5":
        print("❌ Bekor qilindi!")
        kutish()
        return
    else:
        print("❌ Noto'g'ri tanlov!")
        kutish()
        return
    
    dorilar[tanlov - 1] = dori
    fayl_yozish("dorilar.json", dorilar)
    
    chiroyli_chiqar("✅ Ma'lumotlar muvaffaqiyatli yangilandi!", '─')
    kutish()

def dori_ochirish():
    """Dorini o'chirish"""
    tozalash()
    chiroyli_chiqar("🗑️  DORI O'CHIRISH", '═')
    
    dorilar = fayl_ochish("dorilar.json")
    
    if not dorilar:
        chiroyli_chiqar("📭 Ro'yxat bo'sh!", '─')
        kutish()
        return
    
    # Dorilar ro'yxatini ko'rsatish
    for idx, dori in enumerate(dorilar, 1):
        print(f"{idx}. {dori['nomi']} - Qoldiq: {dori['soni']}")
    
    print()
    tanlov = raqam_kiritish("🔢 Qaysi dorini o'chirasiz? (Raqamini kiriting): ", 'int')
    
    if not 1 <= tanlov <= len(dorilar):
        print("❌ Noto'g'ri raqam!")
        kutish()
        return
    
    dori_nomi = dorilar[tanlov - 1]['nomi']
    tasdiqlash = input(f"\n⚠️  '{dori_nomi}' ni o'chirishni tasdiqlaysizmi? (ha/yo'q): ").strip().lower()
    
    if tasdiqlash in ['ha', 'yes', 'y', 'h']:
        dorilar.pop(tanlov - 1)
        fayl_yozish("dorilar.json", dorilar)
        chiroyli_chiqar(f"✅ '{dori_nomi}' muvaffaqiyatli o'chirildi!", '─')
    else:
        print("❌ O'chirish bekor qilindi!")
    
    kutish()

def kam_qolgan_dorilar():
    """Qoldig'i 5 ta yoki undan kam bo'lgan dorilarni ko'rsatish"""
    tozalash()
    chiroyli_chiqar("⚠️  KAM QOLGAN DORILAR (≤5 dona)", '═')
    
    dorilar = fayl_ochish("dorilar.json")
    
    if not dorilar:
        chiroyli_chiqar("📭 Ro'yxat bo'sh!", '─')
        kutish()
        return
    
    kam_dorilar = [d for d in dorilar if d['soni'] <= 5]
    
    if not kam_dorilar:
        chiroyli_chiqar("✅ Barcha dorilar yetarli miqdorda mavjud!", '─')
        kutish()
        return
    
    print("╔════╦════════════════════════════╦════════╦══════════════════════╗")
    print("║ №  ║ Dori nomi                  ║ Qoldiq ║ Ishlab chiqaruvchi   ║")
    print("╠════╬════════════════════════════╬════════╬══════════════════════╣")
    
    for idx, dori in enumerate(kam_dorilar, 1):
        nomi = dori['nomi'][:26]
        soni = str(dori['soni'])
        ishlab = dori['ishlab_chiqaruvchi'][:20]
        
        print(f"║ {idx:<2} ║ {nomi:<26} ║ {soni:>6} ║ {ishlab:<20} ║")
    
    print("╚════╩════════════════════════════╩════════╩══════════════════════╝")
    print(f"\n⚠️  JAMI {len(kam_dorilar)} ta dori qoldiq'i kam!")
    
    kutish()

# ==================== ASOSIY MENYU ====================

def asosiy_menyu():
    """Asosiy menyu"""
    while True:
        tozalash()
        chiroyli_chiqar("🏥 APTEKA BOSHQARUV TIZIMI 🏥", '═')
        
        print("╔══════════════════════════════════════════════════════════╗")
        print("║  1. ➕  Yangi dori qo'shish                              ║")
        print("║  2. 📋  Dorilarni ko'rish                                ║")
        print("║  3. 💊  Dori sotish                                      ║")
        print("║  4. 📊  Sotuvlar tarixini ko'rish                        ║")
        print("║  5. 🔍  Dori qidirish                                    ║")
        print("║  6. ✏️   Dori tahrirlash                                  ║")
        print("║  7. 🗑️   Dori o'chirish                                   ║")
        print("║  8. ⚠️   Kam qolgan dorilar (≤5 dona)                    ║")
        print("║  9. 🚪  Dasturdan chiqish                                ║")
        print("╚══════════════════════════════════════════════════════════╝")
        
        tanlov = input("\n🔢 Tanlang (1-9): ").strip()
        
        if tanlov == "1":
            yangi_dori_qoshish()
        elif tanlov == "2":
            dorilarni_korish()
        elif tanlov == "3":
            dori_sotish()
        elif tanlov == "4":
            sotuvlar_tarixini_korish()
        elif tanlov == "5":
            dori_qidirish()
        elif tanlov == "6":
            dori_tahrirlash()
        elif tanlov == "7":
            dori_ochirish()
        elif tanlov == "8":
            kam_qolgan_dorilar()
        elif tanlov == "9":
            tozalash()
            chiroyli_chiqar("👋 Dastur tugatildi. Xayr!", '─')
            break
        else:
            chiroyli_chiqar("❌ Noto'g'ri tanlov! Qayta urinib ko'ring.", '─')
            kutish()

# ==================== DASTUR BOSHLASH ====================

if __name__ == "__main__":
    asosiy_menyu()