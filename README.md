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

<!-- Bu bo'limni o'zingiz yozing (topshiriq talabi). -->
