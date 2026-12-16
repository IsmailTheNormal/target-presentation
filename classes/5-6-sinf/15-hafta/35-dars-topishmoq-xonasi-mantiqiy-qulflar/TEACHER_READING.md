# O'qituvchi Uchun Metodik Qo'llanma

**Dars:** 35-dars · Topishmoq Xonasi: Mantiqiy Qulflar va Inventar Tizimi
**Kohorta:** 5–6-sinf (7–8-sinf uchun 40-dars — kontent to'liq bir xil)
**Hafta:** 15-hafta · **Davomiylik:** 80 daqiqa (2 × 40 daqiqa, juftlik blok)
**Fayl manifesti:** `prezentatsiya.html` (14 slayd) · `varaqa.html` (2 bet A4) · `vazifa.html` (4 topshiriq) · `studio/index.html` (3 xonali o'yin)

---

## 1. Pedagogik maqsad

- O'quvchilar AIga **aniq, bosqichma-bosqich prompt** berib ishlaydigan loyiha quradi (vibecoding).
- **Holat mashinasi** (`LOCKED → CLUE_FOUND → UNLOCKED`) va **shartli mantiq** (`&&`, `!`) tushunchasi shakllanadi.
- Ma'lumotlar modeli (`rooms[]`, `inventory{}`), taymer, jarima mexanikasi va hisobot eksporti o'rgatiladi.
- 2-slayd orqali o'tgan darsdagi tipik xatolar (`||` o'rniga `&&`, `rooms[3]` indeksi) tahlil qilinadi.

> Eslatma: 5–6 va 7–8 kohortalari uchun **qiyinlik va material bir xil**. Farq faqat dars raqami (35 / 40).

---

## 2. Vaqt taqsimoti (80 daqiqa)

### 1-Bosqich (40 daqiqa)
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–04 | 1 | Kirish, dars maqsadi, yakuniy mahsulot ko'rsatimi |
| 04–10 | 2 | HW tahlili: pitfall (xato kod), golden solution, 30 s blitz, ko'prik |
| 10–31 | 3–9 | Nazariya: xona/ishara/shart, 3 qulf, holat mashinasi, yordam, JSON, algoritm, chegaralar |
| 31–36 | 10 | Refleksiya va dars yo'l xaritasi |
| 36–40 | 11 | Prompt yozish bosqichlari (1-bosqich yakuni) |

### 2-Bosqich (40 daqiqa)
| Vaqt | Faoliyat |
|---|---|
| 40–45 | 12 — Bilim testi: `A && B && !C` (Fix tugmasi bilan) |
| 45–70 | 13 — Amaliy arena: studioda 3 xonani ochish, hisobot eksporti (25 min taymer) |
| 70–77 | Juftlikda peer-review: ballar va hisobotlarni solishtirish |
| 77–80 | 14 — Uy vazifasi (3 daraja, 10 ball) va dars yakuni |

---

## 3. Slaydlar arxitekturasi

1. Titul · 2. HW Review · 3. Topishmoq xonasi nima? · 4. Uch turli qulf · 5. Holat mashinasi · 6. Ishara va yordam · 7. Inventar va JSON · 8. Tekshirish algoritmi · 9. Chegara holatlar · 10. Yo'l xaritasi · 11. Qurish bosqichlari · 12. Test · 13. Arena · 14. Uy vazifasi.

Har bir slaydda `data-phase` va `data-time` mavjud; barcha matnlar UZ/RU/EN (`data-ru`/`data-en`).

---

## 4. Test javoblari kaliti

**Savol:** Qaysi shart 2-xonadagi mantiqiy qulfni to'g'ri ochadi?
- A && B && !C — ✅ **to'g'ri**
- A || B || C — ❌ (barcha svichlar yoqilganda ham ochiladi)
- A && B && C — ❌ (uchinchi svich o'chirilgan bo'lishi kerak)

**30 s blitz:** 3 ta xona bo'lsa, oxirgi massiv indeksi necha? **Javob: 2** (0, 1, 2).

---

## 5. Studiodagi ishchi yechimlar (demo uchun)

| Xona | Qadam | Javob |
|---|---|---|
| 1 — Kod | 4 ob'ektga bosish | Kitob=1, Soat=2, Rasm=3, Vaza=4 → kiritish: **1234** |
| 2 — Mantiq | Svichlarni almashtirish | A ✅, B ✅, C ❌ → `A && B && !C` |
| 3 — Kombinatsiya | Inventardan 2 buyum | **key** + **battery** |

**Ball formula:** `max(0, 10 − yordamlar − floor(xatolar / 2))`.
**Kvestlar:** 3 xonani ochish · barcha isharalarni topish · yordamsiz · xatosiz.

---

## 6. Odatiy xatolar va bartaraf etish (Remediation)

1. **`||` o'rniga `&&`** — uchinchi svich o'chirilgan bo'lsa ham qulf ochilib ketadi. *Tuzatish:* `A && B && !C` yozing; 2-slayddagi golden solutionni ko'rsating.
2. **`rooms[3]`** — 3 ta xona uchun `rooms[3]` mavjud emas (oxirgi indeks 2). *Tuzatish:* `idx >= 0 && idx < rooms.length` himoyasi.
3. **Ishara topilmay turib kod kiritish** — `LOCKED` holatida kiritish bloklangan. *Tuzatish:* avval 4 ob'ektga bosing.
4. **Yordam limiti** — 3 martadan keyin yordam ishlamaydi. *Tuzatish:* `hintsUsed >= 3` tekshiruvi va 15 s jarima.
5. **Takror buyum qo'shish** — inventarda bir buyum ikki marta paydo bo'ladi. *Tuzatish:* `indexOf` bilan dubl oldini olish.

---

## 7. Uy vazifasi (3 daraja, 10 ball)

- **1-daraja (4 ball):** holat mashinasi va qulf turlarini xatolarsiz takrorlash.
- **2-daraja (4 ball):** 4-xona qo'shish (yangi ishara yoki qulf turi).
- **3-daraja (2 ball):** chekka holatlar — noto'g'ri kod, takror urinish, yordam limiti, JSON hisoboti.

Topshirish: `vazifa.html` (avto-saqlash + "Yechimni ko'rish") yoki `varaqa.html` (A4).

---

## 8. Texnik eslatma

- Kontent `scripts/topishmoq_spec.py` orqali yaratilgan; CSS/touch/tema/dok/logo shassisi o'zgarishsiz.
- Har ikki papkada `verify_i18n.py` 4/4 fayl bo'yicha 100% o'tdi.
- Portalga `python3 build_portal.py` bilan ulangan.
