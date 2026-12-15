# Uy vazifalari daftari

Uy vazifalarini yozib boradigan oddiy konsol dastur. Vazifalar SQLite bazada
(`vazifalar.db`) saqlanadi, shuning uchun dastur yopilsa ham yo'qolmaydi.

## Dastur nima qiladi

Menyu orqali:

1. **Vazifa qo'shish** — fan, vazifa matni va muddatni kiritasiz.
2. **Vazifalar ro'yxati** — barcha vazifalar jadval ko'rinishida chiqadi
   (`[x]` — bajarilgan, `[ ]` — bajarilmagan).
3. **Bajarildi deb belgilash** — vazifa id raqamini kiritasiz.
4. **Vazifani o'chirish** — vazifa id raqamini kiritasiz.
5. **Chiqish**

Raqam o'rniga harf yoki bo'sh Enter kiritilsa, dastur yiqilmaydi — xato haqida
xabar berib, menyuga qaytadi.

## Baza tuzilishi

Baza: `vazifalar.db`, jadval: `vazifalar`

| Ustun       | Turi    | Ma'nosi                          |
|-------------|---------|----------------------------------|
| `id`        | INTEGER | vazifa raqami (avtomatik)        |
| `fan`       | TEXT    | fan nomi                         |
| `vazifa`    | TEXT    | vazifa matni                     |
| `muddat`    | TEXT    | topshirish muddati               |
| `bajarildi` | INTEGER | 0 — bajarilmagan, 1 — bajarilgan |

## Qanday ishga tushiriladi

Kompyuterda Python 3 o'rnatilgan bo'lishi kerak (qo'shimcha kutubxona kerak emas).

```
git clone https://github.com/shaxriyorkhan/uy-vazifalari-daftari.git
cd uy-vazifalari-daftari
python main.py
```

Birinchi ishga tushirilganda `main.py` yonida `vazifalar.db` fayli yaratiladi.
Uni **DB Browser for SQLite** dasturida ochib, `vazifalar` jadvalidagi
ma'lumotlarni ko'rish mumkin.

## Men nimani o'rgandim

- **SQLite bilan ishlash.** Baza bu oddiy fayl (`vazifalar.db`) ekan, uni
  DB Browser'da ochib, jadvaldagi ma'lumotlarni ko'rsa bo'ladi.
- **Bazaga yozishning 4 qadami:** `connect` (ulanish), `execute` (SQL bajarish),
  `commit` (saqlash), `close` (yopish). `commit` qilinmasa, o'zgarish bazaga
  saqlanmay qolishini tushundim.
- **SQL buyruqlari:** `INSERT` (qo'shish), `SELECT` (o'qish), `UPDATE` (o'zgartirish),
  `DELETE` (o'chirish). `UPDATE` va `DELETE` da `WHERE` yozilmasa butun jadval
  o'zgarib ketadi, shuning uchun u albatta kerak.
- **`?` belgisi.** Qiymatlarni SQL ichiga to'g'ridan-to'g'ri yozmasdan `?` orqali
  uzatish xavfsizroq ekan.
- **`while True` menyu.** Menyu cheksiz takrorlanadi, "Chiqish" tanlanganda
  `break` bilan to'xtaydi.
- **Xatolarga chidamlilik.** Raqam o'rniga harf kiritilsa, `int()` `ValueError`
  beradi. Uni `try/except` bilan ushlab, dastur yiqilmasdan xabar chiqarishni o'rgandim.
  Bo'sh Enter ham alohida tekshiriladi.
- **Funksiyalar qiymat qaytaradi.** Masalan, `bajarildi_belgilash` vazifa topilsa
  `True`, topilmasa `False` qaytaradi va shunga qarab ekranga xabar chiqadi.
- **Git va GitHub.** `git init`, `.gitignore` (bazani va `__pycache__` ni
  yuklamaslik uchun), har bir ish uchun alohida commit va `git push`.
- **AI bilan ishlash.** `CLAUDE.md` da qoidalar yozib qo'ysam, AI shunga amal qilib
  kod yozadi. Lekin AI yozgan kodni o'zim o'qib tushunishim va tekshirishim kerak.
