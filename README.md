 
---

# 📦 Dori Maʼlumotlari Boshqarish Loyihasi

Bu kichik Python loyihasi dorilar ro'yxatini yaratish, saqlash va ko'rish imkonini beradi. Ma'lumotlar `dorilar.json` faylida saqlanadi.

---

## 🚀 Funksiyalar

- **Yangi dori qo'shish**: foydalanuvchi dori haqida ma'lumot kiritadi (`nomi`, `narxi`, `soni`, `ishlab chiqaruvchi`) va JSON faylga yoziladi.
- **Dorilar ro'yxatini ko'rish**: mavjud dorilarni chiroyli jadval shaklida ko'rsatadi.
- **Xatolikdan himoyalangan**: noto'g'ri narx yoki son kiritilganda foydalanuvchini ogohlantiradi.
- **Avtomatik saqlash**: barcha maʼlumotlar `dorilar.json` faylida saqlanadi.
- **Chiroyli dizayn**: konsolda maʼlumotlar chiroyli ramkalar ichida chiqariladi.

---

## 🛠️ Foydalanish

1. **Loyihani yuklab oling yoki nusxalab oling**.
2. **Python** o'rnatilganligiga ishonch hosil qiling. (3.7+ tavsiya qilinadi)
3. Terminalda quyidagilarni ishga tushiring:

```bash
python main.py
```

> **Eslatma:** `main.py` — bu asosiy fayl nomi. 

---

## 📄 Asosiy funksiyalar haqida

### 1. Yangi dori qo'shish

- Konsolda foydalanuvchi:
  - **Nomi** (matn)
  - **Narxi** (raqam)
  - **Soni** (butun son)
  - **Ishlab chiqaruvchi** (matn)
  
  kabi maydonlarni to'ldiradi.
- Kiritilgan maʼlumotlar JSON faylga saqlanadi.
- Muvaffaqiyatli qoʻshilganligi haqida xabar ko‘rsatiladi.

### 2. Dorilar ro'yxatini ko'rish

- Saqlangan barcha dorilar chiroyli jadval shaklida konsolda chiqadi.
- Agar ro'yxat bo'sh bo'lsa, `Ro'yxat bo'sh!` xabari ko'rsatiladi.

---

## 🗂️ Foydalaniladigan asosiy fayllar

| Fayl nomi     | Tavsifi                              |
| ------------- | ------------------------------------- |
| `main.py`     | Asosiy dastur kodi                    |
| `dorilar.json`| Dorilar haqidagi maʼlumotlar saqlanadi |

---

## 📝 Strukturasi (Mermaid Diagram)

```mermaid
flowchart TD
    ![alt text](image.png)
```

---

## ℹ️ Qo'shimcha ma'lumot

- **`dorilar.json`** fayli dastur bilan bir papkada bo'lishi kerak.
- Agar fayl mavjud bo'lmasa, dastur avtomatik yaratadi.
- Ma'lumotlar `UTF-8` kodlash bilan saqlanadi, shuning uchun o‘zbekcha harflar to‘g‘ri chiqadi.

---


 