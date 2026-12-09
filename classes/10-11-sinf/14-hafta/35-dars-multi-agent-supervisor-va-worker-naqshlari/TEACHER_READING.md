# O'qituvchi uchun qo'llanma · 35-dars

**Dars:** Multi-Agent tizimlari: Supervisor va Worker naqshlari
**Kohorta:** 10–11-sinf · **Hafta:** 14 · **Davomiyligi:** 80 daqiqa (juftlik blok)

## 1. Pedagogik maqsad
O'quvchi bitta agentning kontekst va vosita chegarasini tushunadi; Supervisor + 3 worker arxitekturasini, xabar konvertini, shartli qirralarni, iteratsiya limiti va HITL darvozasini qo'llaydi.

## 2. Vaqt taqsimoti
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–08 | 1–2 | Kirish; 34-darsdagi tasdiqlanmagan narx xatosi tahlili |
| 08–25 | 3–8 | Xabar sxemasi, StateGraph, 4 bosqichli tsikl, DLP, eval, refleksiya |
| 25–35 | 9–11 | Interaktiv test va "qachon multi-agent" muhokamasi |
| 35–60 | 12–13 | Arena: `studio/index.html` da yo'naltirish va limit sinovi |
| 60–67 | juftlik | Peer review: `trace_id` bo'ylab qaror izini kuzatish |
| 67–75 | demo | Audit log eksporti va xatolik tahlili |
| 75–80 | xulosa | 4 + 4 + 2 uy vazifasi |

## 3. Asosiy savollar
1. Nega workerlar o'zaro emas, xabar orqali muloqot qiladi?
2. `trace_id` nima uchun kerak?
3. Iteratsiya limiti tugaganda nima qilinadi?
4. Nega sahifa matni system prompt ga qo'shilmasligi kerak?

## 4. Tipik xatolar
- Cheksiz `while` qayta yo'naltirish — xarajat portlashi.
- Sekretning boshqa workerga o'tishi — egress DLP yo'q.
- Critic va Coder bir xil kontekstdan foydalanadi — mustaqillik yo'q.
- Audit log yozilmagani uchun xatoni qayta tiklab bo'lmaydi.

## 5. Vazifa fayllari
`prezentatsiya.html` (13 slayd), `varaqa.html`, `vazifa.html`, `studio/index.html`.
