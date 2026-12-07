# O'qituvchi Uchun Metodik Qo'llanma · 38-dars

**Dars:** Kiber-Memory: Kartalar, Holat va Vaqt bilan Vibecoding
**Kohorta:** 7–8-sinf · **Hafta:** 13 · **Davomiyligi:** 40 daqiqa (Yakka dars)

## 1. Pedagogik maqsad
Katta o'yin o'rniga bitta toza mexanika: state massivi va holat mashinasi. O'quvchi 5 o'zgaruvchi bilan butun o'yinni boshqarishni o'rganadi.

## 2. Vaqt taqsimoti (prezentatsiya slaydlariga mos)
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00:00–05:00 | 1 | Titul va maqsad |
| 05:00–10:00 | 2 | Uy vazifasi: state saqlanmaganda har kadr qaytadan boshlanishi |
| 10:00–16:00 | 3 | O'yin qoidalari (8 karta, 4 juftlik) |
| 16:00–22:00 | 4 | Besh o'zgaruvchi: cards, first, second, moves, matched, timeLeft |
| 22:00–26:00 | 5 | Holat mashinasi IDLE → FIRST → SECOND → MATCH/MISS |
| 26:00–29:00 | 6 | 5 talabli prompt va `textContent` bilan XSS himoyasi |
| 29:00–32:00 | 7 | Kiber-quiz: juftlik topilganda nima o'zgaradi? |
| 32:00–37:00 | 8 | Arena: `studio/index.html` da 4 kvest |
| 37:00–40:00 | 9 | Uy vazifasi (4+4+2) |

## 3. Asosiy savollar
1. Nega `second` tekshiruvi uchinchi kartaning ochilishini to'xtatadi?
2. Juftlik topilganda qaysi o'zgaruvchilar o'zgaradi?
3. `moves` qachon oshadi — birinchi yoki ikkinchi kartada?
4. Nega matn `innerHTML` emas, `textContent` bilan chiqariladi?

## 4. Tipik xatolar va tuzatish
- Uchinchi karta ochiladi → `if (second) return;` qo'shing.
- `moves` birinchi kartada hisoblanadi → faqat ikkinchidan keyin oshiring.
- Kartalar yashirilmaydi → `setTimeout` bilan 700 ms dan keyin `flipped = false`.
- Vaqt tugamaydi → `setInterval` da `timeLeft--` va `if (timeLeft === 0)`.

## 5. Studiya bo'yicha yo'riqnoma
`studio/index.html`: kartalarni bosing, State inspektorida `first`/`second`/`moves`/`matched` o'zgarishini kuzating; 4 juftlik topib g'alaba ekranini ko'ring; «Yangi o'yin» bilan Fisher–Yates aralashtirishni sinang; 3 kvestni belgilang.
