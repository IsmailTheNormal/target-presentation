# O'qituvchi uchun qo'llanma · 34-dars

**Dars:** O'zgaruvchilar sehri: tangalar, jonlar (HP) va taymer
**Kohorta:** 5–6-sinf · **Hafta:** 14 · **Davomiyligi:** 80 daqiqa (juftlik blok)

## 1. Pedagogik maqsad
Bola o'zgaruvchini "nomli quti" sifatida tushunadi: u sonni eslab turadi. Asosiy ko'nikma — o'zgaruvchini halqadan **tashqarida** e'lon qilib, ichida faqat `+=` / `-=` bilan o'zgartirish va `Math.max` bilan chegara qo'yish.

## 2. Vaqt taqsimoti (1-bosqich 40 min + 2-bosqich 40 min)
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–08 | 1–2 | Kirish; 33-darsdagi "hisob har kadrda 0" xatosi chuqur tahlili |
| 08–25 | 3–8 | Nomli quti, += / -=, state obyekti, chegaralar, 5 qismli prompt, refleksiya |
| 25–35 | 9–11 | Chekka holatlar va interaktiv kiber-test |
| 35–60 | 12–13 | Arena: `studio/index.html` da mini-o'yin, taymer 25 daqiqa |
| 60–67 | juftlik | Peer review: 4 tikan va 0 soniya holatini sinash |
| 67–75 | demo | 2 ta juftlik ekranda natijani ko'rsatadi |
| 75–80 | xulosa | 4 + 4 + 2 uy vazifasi va refleksiya |

## 3. Asosiy savollar
1. Quti halqa ichida bo'lsa, hisob nima uchun yo'qoladi?
2. `const game` bilan `game.coins += 1` bir-biriga zidmi? (Yo'q — nom qulflangan, ichi o'zgaradi.)
3. HP -1 bo'lib qolmasligi uchun nima yozamiz?
4. Geym Over qachon e'lon qilinadi?

## 4. Tipik xatolar
- `let score = 0` ni halqa ichiga qo'yish — hisob doim 1.
- `hp = hp - 1` chegarasiz — manfiy jon.
- Tanga va tikan bir xil qutini o'zgartirib yuborish.
- Natijani `innerHTML` bilan chiqarish — XSS; `textContent` ishlating.

## 5. Vazifa fayllari
`prezentatsiya.html` (13 slayd), `varaqa.html` (A4, 2 bet), `vazifa.html` (3 kvest, LocalStorage), `studio/index.html`.
