# O'qituvchi Uchun Metodik Qo'llanma · 37-dars

**Dars:** PWA Asoslari: Service Worker va Offline Kesh
**Kohorta:** 9-sinf · **Hafta:** 13 · **Davomiyligi:** 40 daqiqa (Yakka dars)

## 1. Pedagogik maqsad
Bitta ko'nikma: ilovani tarmoqsiz ham ishlashga o'rgatish. Manifest, Service Worker hayot tsikli va to'g'ri kesh strategiyasi.

## 2. Vaqt taqsimoti (prezentatsiya slaydlariga mos)
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00:00–05:00 | 1 | Titul va maqsad |
| 05:00–10:00 | 2 | Uy vazifasi: submit-only tekshiruv va tarmoqqa bog'liqlik |
| 10:00–16:00 | 3 | Metro / zaif Wi-Fi muammosi |
| 16:00–22:00 | 4 | PWA ning 3 ustuni |
| 22:00–26:00 | 5 | Kesh strategiyalari taqqoslash |
| 26:00–29:00 | 6 | Minimal `register` va `sw.js` kodi |
| 29:00–32:00 | 7 | Kiber-quiz: app shell uchun Cache First |
| 32:00–37:00 | 8 | Arena: `studio/index.html` da hayot tsikli va offline testi |
| 37:00–40:00 | 9 | Uy vazifasi (4+4+2) |

## 3. Asosiy savollar
1. PWA ning uch ustuni qaysilar? (manifest, Service Worker, HTTPS)
2. Service Worker qaysi hodisada o'rnatiladi? (`install`)
3. App shell uchun qaysi strategiya? Nega Cache First?
4. Nega ishlab chiqarishda HTTPS shart?

## 4. Tipik xatolar va tuzatish
- `http://` da registration ishlamaydi → lokalhost yoki HTTPS ishlatish.
- `waitUntil` o'rniga oddiy chaqiruv → kesh tugallanmay qoladi.
- API ni Cache First bilan keshga olish → eski narxlar ko'rinadi; Network First tanlang.
- Fallback sahifasiz qoldirish → tarmoq va kesh bo'lmaganda bo'sh ekran.

## 5. Studiya bo'yicha yo'riqnoma
`studio/index.html`: «Keyingi» bilan install → activate → fetch ni bajaring; tarmoq kalitini o'chirib, Cache First ni tanlang va so'rov yuboring — javob keshdan kelishi kerak; ilova nomini o'zgartirib manifest JSON ni tekshiring; 3 kvestni belgilang.
