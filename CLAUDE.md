# Uy vazifalari daftari — AI uchun qoidalar

Bu loyiha: uy vazifalarini SQLite bazada saqlaydigan konsol dastur (Python).

## Qoidalar

1. **Izohlar o'zbekcha.** Koddagi barcha izohlar (`#`) va docstring'lar o'zbek tilida
   yozilsin. Menyu va xabarlar ham o'zbekcha bo'lsin.

2. **Baza va jadval nomi o'zgarmaydi.**
   - Baza fayli: `vazifalar.db` (dastur fayli turgan papkada).
   - Jadval: `vazifalar`.
   - Ustunlar: `id`, `fan`, `vazifa`, `muddat`, `bajarildi`.
   Boshqa nom o'ylab topma.

3. **Xatolarni yashirma.** `except: pass` yoki bo'sh `except` yozma. Faqat aniq xatoni
   ushla (masalan, `ValueError`) va foydalanuvchiga tushunarli xabar chiqar.

4. **Dasturni o'zing ishga tushirma.** Kodni yozib ber, ishga tushirib tekshirishni
   men o'zim qilaman.

5. **`UPDATE` va `DELETE` faqat `WHERE` bilan.** Hech qachon butun jadvalni o'zgartirib
   yoki o'chirib yuboradigan so'rov yozma. Qiymatlarni SQL ichiga to'g'ridan-to'g'ri
   qo'shma, `?` belgisi bilan uzat.

6. **Sodda yoz.** Faqat Python'ning standart kutubxonasi (`sqlite3`). Har bir ish
   alohida funksiyada bo'lsin, men har bir qatorni tushuntirib bera olishim kerak.
