# O'qituvchi uchun qo'llanma · 39-dars

**Dars:** Aqlli dushman va Pathfinding: BFS / A* labirint dvigateli
**Kohorta:** 7–8-sinf · **Hafta:** 14 · **Davomiyligi:** 80 daqiqa (juftlik blok)

## 1. Pedagogik maqsad
O'quvchi labirintni 2D massiv va graf sifatida ko'radi; BFS navbatini qo'llaydi; A* da `f = g + h` (Manhattan) hisoblaydi va ikki algoritmning ochilgan tugunlar sonini solishtiradi.

## 2. Vaqt taqsimoti
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–08 | 1–2 | Kirish; 38-dars holat xatosi va "devorga tiqilish" muammosi |
| 08–25 | 3–8 | Graf modeli, BFS queue, A* evristika, taqqoslash, himoya, prompt |
| 25–35 | 9–11 | Refleksiya va kiber-test (BFS va A* natijasi) |
| 35–60 | 12–13 | Arena: studiyada ikki algoritmni solishtirish, 25 daqiqa |
| 60–67 | juftlik | Devor qo'shib qayta hisoblashni tekshirish |
| 67–75 | demo | Eng kam tugun ochgan juftlik natijasini namoyish etadi |
| 75–80 | xulosa | 4 + 4 + 2 uy vazifasi |

## 3. Asosiy savollar
1. Nega BFS queue ishlatadi, stack emas?
2. Qo'shni katakcha qanday aniqlanadi?
3. A* dagi `h` nima hisoblaydi?
4. `visited` bo'lmasa nima bo'ladi?

## 4. Tipik xatolar
- `shift()` o'rniga `pop()` — bu DFS bo'lib qoladi.
- Chegara tekshiruvi yo'q — massivdan tashqariga chiqish.
- `visited` yo'q — bitta katakcha ming marta tekshiriladi.
- Devor qo'shganda yo'l qayta hisoblanmaydi.

## 5. Vazifa fayllari
`prezentatsiya.html` (13 slayd), `varaqa.html`, `vazifa.html`, `studio/index.html`.
