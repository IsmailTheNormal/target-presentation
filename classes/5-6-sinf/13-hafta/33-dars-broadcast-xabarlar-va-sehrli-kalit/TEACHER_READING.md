# O'qituvchi uchun qo'llanma · 33-dars

**Dars:** Xabarlar va Hodisalar (Broadcast): Qahramonlar Muloqoti va Sehrli Kalit
**Kohorta:** 5–6-sinf · **Hafta:** 13 · **Davomiyligi:** 80 daqiqa (juftlik blok)

## 1. Pedagogik maqsad
Bolalar qahramonlarning bir-biriga to'g'ridan-to'g'ri aralashishi o'rniga, xabar (CustomEvent) almashishini o'rganadi. Asosiy ko'nikma — `dispatchEvent` va `addEventListener` juftligi.

## 2. Vaqt taqsimoti
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–08 | 1–2 | Kirish; 32-dars mini-o'yinidagi "bitta katta funksiya" xatosi tahlili |
| 08–25 | 3–8 | Muammo, pochta analogiyasi, mexanizm, uch qatlam va xavfsizlik qoidalari |
| 25–35 | 9–11 | 5 qisimli prompt va refleksiya; kiber-test |
| 35–65 | 12–13 | Amaliy arena: kalit + eshik + xabar. Taymer 25 daqiqa |
| 65–72 | juftlik | Peer review: xabar nomini o'zgartirib sinash |
| 72–80 | demo | 2 ta juftlik ekranda namoyish; 4+4+2 uy vazifasi |

## 3. Asosiy savollar
1. Xabarni kim yuboradi, kim oladi?
2. `detail` nima uchun kerak?
3. Nega to'g'ridan-to'g'ri `door.classList...` yomon?
4. Tinglovchini qanday o'chirasiz?

## 4. Tipik xatolar
- Xabar nomidagi bosh harf (`Magic_Key` vs `magic:key`) — mos kelmaydi.
- `detail` tekshirilmagan — har qanday kalit eshikni ochadi.
- `addEventListener` har bosishda qayta qo'shiladi — bir necha marta ishlaydi.
- `innerHTML` bilan natija chiqarish — XSS xavfi; `textContent` ishlating.

## 5. Vazifa fayllari
`prezentatsiya.html`, `varaqa.html` (A4, 2 bet), `vazifa.html` (3 kvest, LocalStorage avto-saqlash).
