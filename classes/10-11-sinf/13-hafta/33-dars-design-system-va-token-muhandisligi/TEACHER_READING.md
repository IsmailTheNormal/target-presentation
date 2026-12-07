# O'qituvchi Uchun Metodik Qo'llanma · 33-dars

**Dars:** Design System Muhandisligi: Tokenlar, Komponentlar va AI bilan Sifat Nazorati
**Kohorta:** 10–11-sinf · **Hafta:** 13 · **Davomiyligi:** 80 daqiqa (Juftlik blok)

## 1. Pedagogik maqsad
O'quvchilar rang va o'lchamlarni kodga tarqatish o'rniga yagona token qatlamidan boshqarishni o'rganadi. Natija: Primitive → Semantic → Component zanjiri, ikki tema, WCAG AA tekshiruvi va 5 qisimli AI prompti.

## 2. Vaqt taqsimoti (prezentatsiya slaydlariga mos)
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00:00–04:00 | 1 | Titul, 10 ballik mezon |
| 04:00–10:00 | 2 | Uy vazifasi: `#7c3aed` 40 joyda takrorlangan xato, `var()` yechimi, blitz |
| 10:00–40:00 | 3–11 | Muammo, token iyerarxiyasi, komponent API, tema/kontrast, a11y, prompt, sifat darvozalari, juftlik nazorati (35–38), demo (38–40) |
| 40:00–50:00 | 12 | Kiber-quiz: semantik token + `var()` |
| 50:00–75:00 | 13 | 25 daqiqalik Arena: `studio/index.html` da 3 komponent, dark mode, 4.5:1, eksport |
| 75:00–80:00 | 14 | 3 darajali uy vazifasi (4+4+2) |

## 3. Asosiy savollar
1. Primitive, Semantic va Component qatlamlarining farqi nimada?
2. Nega `#7c3aed` ni komponent ichiga yozish dark mode ni buzadi?
3. WCAG AA uchun kontrast chegarasi qancha? (4.5:1)
4. 5 qisimli promptning qismlari qaysilar?

## 4. Tipik xatolar va tuzatish
- **Hardcoded rang:** CSS da `#` yoki `px` qoldiq → token-lint bilan ushlanadi.
- **Fokus yo'qolishi:** `outline: none` → `:focus-visible` bilan almashtiring.
- **Kichik sensor maydoni:** 44×44 px dan kichik tugmalar smartboard da bosilmaydi.
- **Kontrast:** och kulrang matn → fon bilan nisbatni hisoblang, 4.5:1 dan past bo'lsa qoraytiring.

## 5. Studiya bo'yicha yo'riqnoma
`studio/index.html`: accent rangini o'zgartiring → barcha komponentlar yangilanadi; Tema tugmasi bilan dark mode ni tekshiring; kontrast ko'rsatkichi 4.5:1 dan oshishi shart; CSS eksportini nusxalab juftingizga yuboring; 4 kvestni belgilab 10 ball oling.
