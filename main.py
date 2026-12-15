# Uy vazifalari daftari
# Vazifalar SQLite bazada (vazifalar.db, jadval: vazifalar) saqlanadi.

import sqlite3
from pathlib import Path

# Baza fayli main.py turgan papkada yaratiladi
BAZA = Path(__file__).parent / "vazifalar.db"


# ---------------- Baza bilan ishlovchi funksiyalar ----------------

def jadval_yaratish():
    """vazifalar jadvalini yaratadi (agar hali yo'q bo'lsa). Hech narsa qaytarmaydi."""
    conn = sqlite3.connect(BAZA)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS vazifalar (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            fan       TEXT    NOT NULL,
            vazifa    TEXT    NOT NULL,
            muddat    TEXT    NOT NULL,
            bajarildi INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    conn.close()


def vazifa_qoshish(fan, vazifa, muddat):
    """Yangi vazifani bazaga yozadi va uning id raqamini (int) qaytaradi."""
    conn = sqlite3.connect(BAZA)  # 1-qadam: bazaga ulanish
    cur = conn.cursor()
    cur.execute(  # 2-qadam: SQL so'rovni bajarish
        "INSERT INTO vazifalar (fan, vazifa, muddat, bajarildi) VALUES (?, ?, ?, 0)",
        (fan, vazifa, muddat),
    )
    conn.commit()  # 3-qadam: o'zgarishni saqlash
    yangi_id = cur.lastrowid
    conn.close()  # 4-qadam: ulanishni yopish
    return yangi_id


def vazifalar_royxati():
    """Barcha vazifalarni list qilib qaytaradi.
    Har bir element: (id, fan, vazifa, muddat, bajarildi) ko'rinishidagi tuple."""
    conn = sqlite3.connect(BAZA)
    cur = conn.cursor()
    cur.execute("SELECT id, fan, vazifa, muddat, bajarildi FROM vazifalar ORDER BY id")
    qatorlar = cur.fetchall()
    conn.close()
    return qatorlar


def bajarildi_belgilash(vazifa_id):
    """Vazifani bajarildi (1) deb belgilaydi.
    Vazifa topilsa True, topilmasa False qaytaradi."""
    conn = sqlite3.connect(BAZA)
    cur = conn.cursor()
    cur.execute("UPDATE vazifalar SET bajarildi = 1 WHERE id = ?", (vazifa_id,))
    conn.commit()
    topildi = cur.rowcount > 0  # nechta qator o'zgardi: 0 bo'lsa, bunday id yo'q
    conn.close()
    return topildi


def vazifa_ochirish(vazifa_id):
    """Vazifani bazadan o'chiradi.
    O'chirilsa True, bunday id topilmasa False qaytaradi."""
    conn = sqlite3.connect(BAZA)
    cur = conn.cursor()
    cur.execute("DELETE FROM vazifalar WHERE id = ?", (vazifa_id,))
    conn.commit()
    topildi = cur.rowcount > 0
    conn.close()
    return topildi


# ---------------- Foydalanuvchidan ma'lumot olish ----------------

def son_sorash(savol):
    """Foydalanuvchidan butun son so'raydi.
    To'g'ri son kiritilsa int, harf yoki bo'sh Enter bo'lsa None qaytaradi."""
    matn = input(savol).strip()
    if matn == "":
        print("Xato: hech narsa kiritilmadi.")
        return None
    try:
        return int(matn)
    except ValueError:
        print(f"Xato: '{matn}' son emas, raqam kiriting.")
        return None


def matn_sorash(savol):
    """Foydalanuvchidan matn so'raydi.
    Matn bo'sh bo'lmasa uni (str), bo'sh bo'lsa None qaytaradi."""
    matn = input(savol).strip()
    if matn == "":
        print("Xato: bu maydon bo'sh bo'lmasligi kerak.")
        return None
    return matn


# ---------------- Menyu bandlari ----------------

def royxatni_chiqarish():
    """Vazifalarni ekranga jadval ko'rinishida chiqaradi va vazifalar sonini (int) qaytaradi."""
    qatorlar = vazifalar_royxati()
    if len(qatorlar) == 0:
        print("Hozircha vazifa yo'q.")
        return 0

    print(f"{'ID':<4} {'Holat':<6} {'Fan':<15} {'Muddat':<12} Vazifa")
    print("-" * 60)
    for vazifa_id, fan, vazifa, muddat, bajarildi in qatorlar:
        holat = "[x]" if bajarildi == 1 else "[ ]"
        print(f"{vazifa_id:<4} {holat:<6} {fan:<15} {muddat:<12} {vazifa}")
    return len(qatorlar)


def qoshish_menyusi():
    """1-band: fan, vazifa va muddatni so'rab, yangi vazifa qo'shadi."""
    fan = matn_sorash("Fan: ")
    if fan is None:
        return
    vazifa = matn_sorash("Vazifa: ")
    if vazifa is None:
        return
    muddat = matn_sorash("Muddat (masalan, 20.12.2026): ")
    if muddat is None:
        return

    yangi_id = vazifa_qoshish(fan, vazifa, muddat)
    print(f"Vazifa qo'shildi (id = {yangi_id}).")


def bajarildi_menyusi():
    """3-band: id so'rab, vazifani bajarildi deb belgilaydi."""
    if royxatni_chiqarish() == 0:
        return
    vazifa_id = son_sorash("Bajarilgan vazifa id raqami: ")
    if vazifa_id is None:
        return

    if bajarildi_belgilash(vazifa_id):
        print(f"{vazifa_id}-vazifa bajarildi deb belgilandi.")
    else:
        print(f"Xato: id = {vazifa_id} bo'lgan vazifa topilmadi.")


def ochirish_menyusi():
    """4-band: id so'rab, vazifani o'chiradi."""
    if royxatni_chiqarish() == 0:
        return
    vazifa_id = son_sorash("O'chiriladigan vazifa id raqami: ")
    if vazifa_id is None:
        return

    if vazifa_ochirish(vazifa_id):
        print(f"{vazifa_id}-vazifa o'chirildi.")
    else:
        print(f"Xato: id = {vazifa_id} bo'lgan vazifa topilmadi.")


def menyu():
    """Asosiy menyu. while True sikli bilan ishlaydi, 5 tanlanganda break bilan to'xtaydi."""
    jadval_yaratish()

    while True:
        print()
        print("=== UY VAZIFALARI DAFTARI ===")
        print("1. Vazifa qo'shish")
        print("2. Vazifalar ro'yxati")
        print("3. Bajarildi deb belgilash")
        print("4. Vazifani o'chirish")
        print("5. Chiqish")
        tanlov = input("Tanlang (1-5): ").strip()

        if tanlov == "1":
            qoshish_menyusi()
        elif tanlov == "2":
            royxatni_chiqarish()
        elif tanlov == "3":
            bajarildi_menyusi()
        elif tanlov == "4":
            ochirish_menyusi()
        elif tanlov == "5":
            print("Xayr!")
            break
        else:
            print("Xato: 1 dan 5 gacha raqam kiriting.")


if __name__ == "__main__":
    try:
        menyu()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C bosilsa yoki kiritish tugasa, dastur xabar berib to'xtaydi
        print("\nDastur to'xtatildi.")
