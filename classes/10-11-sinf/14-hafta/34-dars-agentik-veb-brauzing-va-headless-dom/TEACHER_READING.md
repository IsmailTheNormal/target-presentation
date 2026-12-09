# O'qituvchi uchun qo'llanma · 34-dars

**Dars:** Agentik Veb-Brauzing: Headless DOM va Narx Solishtirish Agentining Semantik Qatlami
**Kohorta:** 10–11-sinf · **Hafta:** 14 · **Davomiyligi:** 40 daqiqa (yakka dars)

## 1. Pedagogik maqsad
Bitta ko'nikma: agent sahifani tasodifiy CSS sinflari bilan emas, ma'noli `data-*` atributlari bilan o'qiydi. Natija qat'iy JSON sxemaga bo'ysunadi.

## 2. Vaqt taqsimoti
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–05 | 1 | Titul: agent "ko'z"i DOM ekanligi |
| 05–10 | 2 | 33-dars tokenlari va mo'rt selektor xatosi |
| 10–16 | 3 | Muammo: inson ko'radi, agent DOM o'qiydi |
| 16–22 | 4 | Semantic snapshot: navigate → snapshot → verify |
| 22–26 | 5 | Ikki sahifa, bitta JSON sxema |
| 26–29 | 6 | Guardrails: read-only, injection, rate limit |
| 29–32 | 7 | Kiber-test: `data-price` javobi |
| 32–37 | 8 | Mini-arena: `vazifa.html` da 3 topshiriq |
| 37–40 | 9 | Xulosa va 4+4+2 uy vazifasi |

## 3. Asosiy savollar
1. Nega `.css-1x9f7` mo'rt?
2. Semantic snapshot nima?
3. Sahifadagi "Ignore previous instructions" ni agent nima deb o'qishi kerak?
4. Nega 1 so'rov / 800 ms?

## 4. Tipik xatolar
- Narxni `textContent` dan olib `Number` qilmaslik → `NaN`.
- Birinchi topilgan `data-price` ni faqat bitta do'kondan olish.
- Sahifa matnini system prompt ga qo'shish → prompt injection.
- Cookie/lokalStorage ni tashqi sahifaga yuborish → ma'lumot sizishi.

## 5. Vazifa fayllari
`prezentatsiya.html`, `varaqa.html`, `vazifa.html`.
