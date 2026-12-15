# Uy vazifalari daftari — qoidalar

Men uy vazifalarimni yozib boradigan dastur qilyapman. Python va SQLite
ishlataman. Kod yozayotganda shu qoidalarga amal qil:

1. **Izohlarni o'zbekcha yoz.** Kodni o'zim o'qib tushunishim kerak, shuning uchun
   izohlar, docstring'lar va menyudagi yozuvlar o'zbek tilida bo'lsin.

2. **Baza nomi `vazifalar.db`, jadval nomi `vazifalar`.** Ustunlar: `id`, `fan`,
   `vazifa`, `muddat`, `bajarildi`. Bu nomlarni o'zgartirma, boshqa nom o'ylab topma.

3. **Xatolarni yashirma.** `except: pass` yoki bo'sh `except` yozma. Biror narsa
   xato bo'lsa, ekranda nima xato bo'lganini ko'rishim kerak.

4. **Dasturni o'zing ishga tushirma.** Kodni yozib berasan, ishga tushirib
   tekshirishni men o'zim qilaman.

5. **`UPDATE` va `DELETE` da albatta `WHERE` bo'lsin.** Aks holda butun jadval
   o'zgarib yoki o'chib ketadi. Qiymatlarni SQL ichiga qo'shib yozma, `?` orqali uzat.

6. **Kodni sodda yoz.** Faqat `sqlite3` kutubxonasi. Har bir ish alohida funksiyada
   bo'lsin, chunki himoyada har bir qatorni tushuntirib berishim kerak.
