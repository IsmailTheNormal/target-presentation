# Loyiha Texnik Topshirig'i — "Topishmoq Xonasi" (5–6 va 7–8-sinf, Vibecoding)

> Holat: **✅ qurildi**. Ikkala kohort uchun **bir xil, to'liq dars** — farq faqat dars raqami (35 / 40) va papka yo'li.
> Muallif: Ismoiljon Usmonov · Target International School · Vibecoding.
> ⚠️ Naming: "kiber" so'zi ishlatilmaydi.

---

## 1. Umumiy ko'rinish

| | 5–6-sinf | 7–8-sinf |
|---|---|---|
| Dars nomi | Topishmoq Xonasi: Mantiqiy Qulflar va Inventar Tizimi | **bir xil** |
| Dars / hafta | 35-dars / 15-hafta | 40-dars / 15-hafta |
| Davomiylik | 80 daqiqa (juftlik) | 80 daqiqa (juftlik) |
| Slaydlar | 14 | 14 |
| Qiyinlik | **bir xil** (farqlashtirilmagan) | **bir xil** |
| Papka | `classes/5-6-sinf/15-hafta/35-dars-topishmoq-xonasi-mantiqiy-qulflar/` | `classes/7-8-sinf/15-hafta/40-dars-topishmoq-xonasi-mantiqiy-qulflar/` |

**Pedagogik maqsad:** O'quvchilar AI'ga aniq prompt berib, 3 xonali, 3 turli qulfli, taymerli va hisobot eksport qiladigan to'liq ishlaydigan topishmoq o'yinini quradi. Asosiy tushunchalar: holat mashinasi, shartli mantiq (`&&`, `!`), inventar, JSON modeli, chegaraviy holatlar.

---

## 2. Fayl tuzilmasi (har ikki papkada bir xil)

```
├── prezentatsiya.html      14 slayd, kanonik shassi
├── varaqa.html             2 bet A4
├── vazifa.html             4 ta topshiriq, LocalStorage avto-saqlash
├── TEACHER_READING.md      o'qituvchi qo'llanmasi
└── studio/index.html       interaktiv 3 xonali o'yin
```

Qurish: `scripts/topishmoq_spec.py` + `scripts/topishmoq_spec_78.py` → `python scripts/build_lesson.py <spec>` → `verify_i18n.py` → `build_portal.py`.

---

## 3. Prezentatsiya (14 slayd, ikki papkada bir xil)

| # | Sarlavha | Faza |
|---|---|---|
| 1 | Topishmoq Xonasi: Mantiqiy Qulflar va Inventar Tizimi | Kirish |
| 2 | Uy Vazifasi Tahlili va Ko'prik (pitfall: `\|\|` va `rooms[3]`; golden: `&&` + indeks himoyasi; blitz; bridge) | HW Check |
| 3 | Topishmoq xonasi nima? | Nazariya |
| 4 | Uch turli qulf | Nazariya |
| 5 | Holat mashinasi | Nazariya |
| 6 | Ishara va yordam tizimi | Nazariya |
| 7 | Inventar va JSON modeli | Nazariya |
| 8 | Qulfni tekshirish algoritmi | Nazariya |
| 9 | Chegaralar va xatolik himoyasi | Xavfsizlik |
| 10 | Dars yo'l xaritasi | Refleksiya |
| 11 | Loyihani qurish bosqichlari | Amaliyot |
| 12 | Bilim testi (`A && B && !C`) | Quiz |
| 13 | Katta Amaliy Arena (taymer 25 min) | Amaliyot |
| 14 | Uy vazifasi va 10 ballik mezon | Yakun |

---

## 4. Studio (har ikki papkada bir xil fayl)

**Holat:** `rooms[3]`, `inventory[]`, `timeLeft: 300`, `hintsUsed`, `mistakes`, `score`.

| Xona | Qulf | Yechim |
|---|---|---|
| 1 | Kod | Kitob=1, Soat=2, Rasm=3, Vaza=4 → **1234** |
| 2 | Mantiq | A va B yoqilgan, C o'chirilgan → **A && B && !C** |
| 3 | Kombinatsiya | Inventardan **key + battery** |

**Xususiyatlar:** 5 daqiqalik taymer, 3 ta yordam (har biri −15 s), 4 ta kvest, 10 ballik hisob (`10 − yordam − xatolar/2`), `localStorage` avto-saqlash, UZ/RU/EN til tugmalari, qorong'i/yorug' tema, inline SVG ikonkalar, sensorli moslash, `topishmoq_hisoboti.json` eksporti, chop etiladigan sertifikat.

---

## 5. Tekshiruv natijasi

- `verify_i18n.py` — **4/4 fayl** (prezentatsiya, varaqa, vazifa, studio) har ikki papkada 100% o'tdi.
- Shassidagi touch controller, edge-nav, floating dock, `--deck-scale`, SVG logo o'zgarishsiz qoldi.
- "kiber" so'zi yangi fayllarda yo'q.
- Portal: `build_portal.py` orqali ulandi.
