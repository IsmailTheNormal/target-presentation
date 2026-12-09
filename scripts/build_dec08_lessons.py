#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""8-dekabr 2026 (Seshanba) · Bugungi 3 kohorta darslari.

5–6-sinf:  80 daqiqali Juftlik blok (33-dars) — Xabarlar va Hodisalar (Broadcast)
9-sinf:    80 daqiqali Juftlik blok (38-dars) — NPM Ekotizimi va Xavfsizlik Auditi
10–11-sinf: 40 daqiqali Yakka dars (34-dars) — Agentik Veb-Brauzing va Headless DOM
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from build_lesson import compile_lesson  # noqa: E402


def tri(uz, ru, en, correct=None):
    obj = {"uz": uz, "ru": ru, "en": en}
    if correct is not None:
        obj["correct"] = bool(correct)
    return obj


def e(val):
    return html.escape(str(val), quote=True)


def P(uz, ru, en, cls="p"):
    return f'<p class="{cls}" data-ru="{e(ru)}" data-en="{e(en)}">{e(uz)}</p>'


def CODE(src):
    return f'<pre class="code-block" style="margin-top:10px;"><code>{e(src)}</code></pre>'


def UL(items, ordered=False):
    tag = "ol" if ordered else "ul"
    lis = "".join(f'<li data-ru="{e(ru)}" data-en="{e(en)}">{e(uz)}</li>' for uz, ru, en in items)
    return f'<{tag} style="margin-left:18px; line-height:1.7;">{lis}</{tag}>'


def BOX(tag_tri, title_tri, body_html, border=None):
    st = f' style="border-left:4px solid var(--{border});"' if border else ""
    t_uz, t_ru, t_en = tag_tri
    h_uz, h_ru, h_en = title_tri
    return (
        f'<div class="box"{st}>'
        f'<div class="tag" data-ru="{e(t_ru)}" data-en="{e(t_en)}">{e(t_uz)}</div>'
        f'<h3 data-ru="{e(h_ru)}" data-en="{e(h_en)}">{e(h_uz)}</h3>'
        f'{body_html}</div>'
    )


def GRID(cols, boxes):
    return (f'<div class="cards-grid" style="grid-template-columns:repeat({cols}, minmax(0, 1fr)); '
            f'gap:14px;">{"".join(boxes)}</div>')


def S(phase, time_str, eyebrow, title, lede, body):
    return {
        "phase": phase, "time": time_str,
        "eyebrow": tri(*eyebrow), "title": tri(*title),
        "lede": tri(*lede), "body": body
    }


def N(uz_t, uz_s, uz_d, ru_t, ru_s, ru_d, en_t, en_s, en_d):
    return {
        "title": tri(uz_t, ru_t, en_t),
        "say": tri(uz_s, ru_s, en_s),
        "do": tri(uz_d, ru_d, en_d),
    }


def VTASK(badge, score, title, desc, starter, sol_html, ph=None):
    return {
        "badge": tri(*badge), "score": tri(*score),
        "title": tri(*title), "desc": tri(*desc),
        "starter_code": starter, "solution_html": sol_html,
        "placeholder": tri(*(ph or ("Yechimingizni shu yerga yozing...",
                                     "Напишите ваше решение здесь...",
                                     "Write your solution here...")))
    }


def VARAQA(s1_t, s1_h, s2_t, s2_h, s3_t, s3_h):
    return {
        "sec1_title": tri(*s1_t), "sec1_html": s1_h,
        "sec2_title": tri(*s2_t), "sec2_html": s2_h,
        "sec3_title": tri(*s3_t), "sec3_html": s3_h,
    }


DO_S = (
    "Doskada namunani bajaring va o'quvchilardan natijani o'qib berishlarini so'rang.",
    "Продемонстрируйте пример на доске и попросите учеников озвучить результат.",
    "Demonstrate the example on the board and ask students to read back the result."
)


def make_notes(spec):
    """Exactly one teacher note per generated slide: 1, 2, custom..., quiz, practice, homework."""
    notes = [
        N("Titul va missiya", "Dars mavzusi va yakuniy natijani e'lon qiling.",
          DO_S[0], "Титул и миссия", "Объявите тему и ожидаемый результат.", DO_S[1],
          "Title and mission", "Announce the topic and the expected deliverable.", DO_S[2]),
        N("Uy vazifasi tahlili", "Pitfall va oltin yechimni yonma-yon ko'rsating; 30s blits o'tkazing.",
          DO_S[0], "Разбор Д/З", "Покажите ошибку и эталон рядом; проведите 30-секундный блиц.", DO_S[1],
          "Homework review", "Show the pitfall next to the golden standard; run a 30s blitz.", DO_S[2]),
    ]
    for slide in spec["slides"]:
        notes.append({
            "title": slide["title"], "say": slide["lede"],
            "do": tri(*DO_S),
        })
    notes.append(N(
        "Interaktiv kiber-test", "Savolni o'qing, noto'g'ri javoblarni ham tahlil qiling.", DO_S[0],
        "Интерактивный тест", "Зачитайте вопрос и разберите неверные варианты.", DO_S[1],
        "Interactive quiz", "Read the question and discuss why distractors are wrong.", DO_S[2]))
    notes.append(N(
        "Amaliy arena", "Taymer ni ishga tushiring; o'quvchilar mustaqil bajaradi.", DO_S[0],
        "Практическая арена", "Запустите таймер; ученики работают самостоятельно.", DO_S[1],
        "Hands-on arena", "Start the timer; students work independently.", DO_S[2]))
    notes.append(N(
        "Uy vazifasi", "3 bosqichli 10 ballik mezonni tushuntiring.", DO_S[0],
        "Домашнее задание", "Объясните трёхуровневый критерий на 10 баллов.", DO_S[1],
        "Homework", "Explain the three-tier 10-point rubric.", DO_S[2]))
    return notes


SINGLE_TIMES = ["00:00–05:00", "05:00–10:00", "10:00–16:00", "16:00–22:00",
                "22:00–26:00", "26:00–29:00", "29:00–32:00", "32:00–37:00", "37:00–40:00"]


def fix_single_times(pres_path):
    with open(pres_path, "r", encoding="utf-8") as f:
        txt = f.read()
    times = iter(SINGLE_TIMES)
    txt = re.sub(r'data-time="[^"]*"', lambda m: f'data-time="{next(times)}"', txt)
    with open(pres_path, "w", encoding="utf-8") as f:
        f.write(txt)


SPECS = []

# ==============================================================================
# 1. 5–6-SINF · 33-DARS (80 MIN) · BROADCAST VA SEHRLI KALIT
# ==============================================================================
SPECS.append({
    "cohort": "5-6-sinf", "week": 13, "lesson_no": 33, "duration": 80,
    "slug": "33-dars-broadcast-xabarlar-va-sehrli-kalit",
    "title": tri(
        "Xabarlar va Hodisalar (Broadcast): Qahramonlar Muloqoti va Sehrli Kalit",
        "Сообщения и События (Broadcast): Диалог героев и Волшебный ключ",
        "Messages & Events (Broadcast): Character Dialogues and the Magic Key"
    ),
    "lede": tri(
        "Qahramonlar bir-biriga to'g'ridan-to'g'ri aralashmaydi: ular xabar yuboradi. Kalit topilsa, eshik o'zi javob beradi.",
        "Герои не вмешиваются напрямую в код друг друга: они отправляют сообщения. Нашёл ключ — дверь отвечает сама.",
        "Characters never reach into each other's code: they send messages. Find the key and the door responds on its own."
    ),
    "mission": tri(
        "Kalitni bosganda 'magic:key' xabari yuboriladigan va eshik ochiladigan kichik interaktiv sahnani yaratish.",
        "Собрать мини-сцену: кнопка ключа отправляет сообщение 'magic:key', а дверь открывается в ответ.",
        "Build a mini-scene: clicking the key emits a 'magic:key' message and the door unlocks in response."
    ),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: hamma narsa bitta katta funksiyada", "Ошибка: всё в одной большой функции",
                         "Pitfall: everything inside one giant function"),
            "desc": tri(
                "32-darsdagi kiber-o'yinda tanga, HP va taymer bitta halqa ichida yozilgan edi. Kalit qo'shsangiz, butun funksiyani qaytadan tahrir qilasiz.",
                "В игре 32-го урока монеты, HP и таймер были в одном цикле. Добавьте ключ — и придётся править всю функцию.",
                "In Lesson 32's game, coins, HP and the timer lived in one loop. Add a key and you must rewrite the whole function."
            ),
            "code": "// ❌ Xato: kalit eshikka to'g'ridan-to'g'ri aralashadi\nif (keyClicked) {\n  door.classList.remove('locked');\n  score += 10; hp -= 1;\n}"
        },
        "solution": {
            "title": tri("Oltin yechim: xabar + tinglovchi", "Золотой стандарт: сообщение + слушатель",
                         "Golden standard: message + listener"),
            "desc": tri(
                "Kalit faqat xabar yuboradi. Eshik o'zi shu xabarni tinglab, o'z holatini o'zgartiradi. Ikki qahramon bir-birini bilmaydi.",
                "Ключ только отправляет сообщение. Дверь сама слушает это сообщение и меняет своё состояние. Герои не знают друг о друге.",
                "The key only emits a message. The door listens for that message and changes its own state. Characters stay decoupled."
            ),
            "code": "key.addEventListener('click', () =>\n  document.dispatchEvent(new CustomEvent('magic:key', { detail: { id: 42 } })));\ndocument.addEventListener('magic:key', e => {\n  if (e.detail.id === 42) door.classList.remove('locked');\n});"
        },
        "blitz": tri(
            "Xabarni yuborish uchun qaysi usul ishlatiladi? Javob: element.dispatchEvent(new CustomEvent('nom')).",
            "Каким методом отправляется сообщение? Ответ: element.dispatchEvent(new CustomEvent('имя')).",
            "Which method emits a custom message? Answer: element.dispatchEvent(new CustomEvent('name'))."
        ),
        "bridge": tri(
            "O'tgan darsda o'yin qismlari bir-biriga bog'lanib qolgan edi. Bugun ularni xabarlar bilan ajratamiz — bu katta ilovalarning asosi.",
            "На прошлом уроке части игры были tightly coupled. Сегодня мы разделим их сообщениями — это основа больших приложений.",
            "Last lesson's game parts were tightly coupled. Today we decouple them with messages — the foundation of large apps."
        )
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–13:00",
          ("1-MODUL · BOG'LIQLIK MUAMMOSI", "МОДУЛЬ 1 · ПРОБЛЕМА СВЯЗНОСТИ", "MODULE 1 · COUPLING PROBLEM"),
          ("Nega kalit qo'shish butun o'yinni buzadi?", "Почему добавление ключа ломает всю игру?",
           "Why does adding one key break the whole game?"),
          ("Har bir qahramon boshqasining ichiga yozilsa, kod o'sib chiqadi va xato topish qiyinlashadi.",
           "Когда каждый герой пишет внутри другого, код разрастается и ошибки искать всё труднее.",
           "When every character writes inside another, code grows and bugs become hard to trace."),
          GRID(3, [
              BOX(("1-Xato", "Ошибка 1", "Pain 1"), ("Chalkash bog'liqlik", "Спутанные связи", "Tangled dependencies"),
                  P("Kalit, eshik va hisob bitta funksiyada; bittasini o'zgartirsangiz, qolgani buzuladi.",
                    "Ключ, дверь и счёт в одной функции: меняете одно — ломается остальное.",
                    "Key, door and score live in one function; change one and the rest breaks.", "p")),
              BOX(("2-Xato", "Ошибка 2", "Pain 2"), ("Qahramon bilmaydi", "Герой не знает", "Character is unaware"),
                  P("Eshik kalit borligini bilmaydi — uni faqat tashqaridan o'zgartirish mumkin.",
                    "Дверь не знает о ключе — её можно изменить только снаружи.",
                    "The door has no idea about the key — it can only be changed from outside.", "p")),
              BOX(("3-Xato", "Ошибка 3", "Pain 3"), ("Qo'shish qiyin", "Трудно расширять", "Hard to extend"),
                  P("Yangi qahramon qo'shish uchun yana 20 qator qo'shasiz — xato ehtimoli oshadi.",
                    "Новый герой — ещё 20 строк кода и больше ошибок.",
                    "Adding a new character means 20 more lines and more bugs.", "p")),
          ])),
        S("Konsept|Концепт|Concept", "13:00–16:00",
          ("2-MODUL · XABAR KONVERTI", "МОДУЛЬ 2 · КОНВЕРТ СООБЩЕНИЯ", "MODULE 2 · MESSAGE ENVELOPE"),
          ("Broadcast — bu qahramonlar o'rtasidagi pochta", "Broadcast — это почта между героями",
           "Broadcast is the mail system between characters"),
          ("Yuboruvchi xabarni tashlaydi, qabul qiluvchi esa uni o'zi oladi. Ikkisi bir-birini tanimaydi.",
           "Отправитель бросает письмо, получатель сам его забирает. Они не знают друг друга.",
           "The sender drops a letter; the receiver picks it up. Neither knows the other."),
          GRID(3, [
              BOX(("Qism 1", "Часть 1", "Part 1"), ("Yuboruvchi (Kalit)", "Отправитель (Ключ)", "Sender (Key)"),
                  CODE("key.addEventListener('click', () => {\n  document.dispatchEvent(\n    new CustomEvent('magic:key')\n  );\n});")),
              BOX(("Qism 2", "Часть 2", "Part 2"), ("Xabar (Konvert)", "Сообщение (Конверт)", "Message (Envelope)"),
                  CODE("new CustomEvent('magic:key', {\n  detail: { id: 42 }\n});\n// detail — ichidagi ma'lumot")),
              BOX(("Qism 3", "Часть 3", "Part 3"), ("Tinglovchi (Eshik)", "Слушатель (Дверь)", "Listener (Door)"),
                  CODE("document.addEventListener(\n  'magic:key', (e) => {\n    console.log(e.detail.id);\n  }\n);")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "16:00–19:00",
          ("3-MODUL · SEHRLI ESHIK", "МОДУЛЬ 3 · ВОЛШЕБНАЯ ДВЕРЬ", "MODULE 3 · MAGIC DOOR"),
          ("Eshik xabarni tinglab, o'z holatini o'zi o'zgartiradi", "Дверь слушает сообщение и меняет своё состояние",
           "The door listens and updates its own state"),
          ("Eshikning kodi faqat o'ziga tegishli. U kalit tugmasini topishga urinmaydi — faqat xabarni kutadi.",
           "Код двери касается только двери. Она не ищет кнопку ключа — просто ждёт сообщение.",
           "The door's code only touches the door. It never looks for the key button — it just waits."),
          GRID(2, [
              BOX(("Yuborish", "Отправка", "Emit"), ("Kalit bosildi", "Ключ нажат", "Key clicked"),
                  CODE("key.addEventListener('click', () => {\n  document.dispatchEvent(new CustomEvent(\n    'magic:key', { detail: { id: 42 } }\n  ));\n});")),
              BOX(("Qabul", "Получение", "Receive"), ("Eshik ochildi", "Дверь открылась", "Door unlocked"),
                  CODE("document.addEventListener('magic:key', (e) => {\n  if (e.detail.id === 42) {\n    door.textContent = '🔓 Ochiq';\n  }\n});")),
          ])),
        S("Arxitektura|Архитектура|Architecture", "19:00–22:00",
          ("4-MODUL · UCH QATLAM", "МОДУЛЬ 4 · ТРИ СЛОЯ", "MODULE 4 · THREE LAYERS"),
          ("UI → Xabar → Holat: har qatlam o'z ishini biladi", "UI → Сообщение → Состояние: у каждого слоя своя задача",
           "UI → Message → State: each layer knows only its job"),
          ("Bu qatlamlar katta ilovalarning asosi: ularni alohida sinab, alohida o'zgartirish mumkin.",
           "Это основа больших приложений: каждый слой можно тестировать и менять отдельно.",
           "This is the basis of large apps: each layer can be tested and changed independently."),
          GRID(3, [
              BOX(("Qatlam 1", "Слой 1", "Layer 1"), ("UI — ko'rinish", "UI — внешний вид", "UI — appearance"),
                  P("Tugma, tasvir va matn. Faqat foydalanuvchi harakatini xabarga aylantiradi.",
                    "Кнопка, картинка и текст. Только превращает действие пользователя в сообщение.",
                    "Button, image and text. Only converts user action into a message.", "p")),
              BOX(("Qatlam 2", "Слой 2", "Layer 2"), ("Event bus — xabar", "Event bus — сообщение", "Event bus — message"),
                  P("CustomEvent nomi va detail ma'lumoti. Bu qatlamda biznes mantiq yo'q.",
                    "Имя CustomEvent и данные detail. Здесь нет бизнес-логики.",
                    "The CustomEvent name and its detail payload. No business logic here.", "p")),
              BOX(("Qatlam 3", "Слой 3", "Layer 3"), ("State — holat", "State — состояние", "State — game state"),
                  P("Eshik, ochko va jon. Faqat o'ziga kelgan xabarga javob beradi.",
                    "Дверь, очки и жизни. Реагирует только на свои сообщения.",
                    "Door, score and lives. Reacts only to its own messages.", "p")),
          ])),
        S("Taqqoslash|Сравнение|Comparison", "22:00–25:00",
          ("5-MODUL · IKKI YO'L", "МОДУЛЬ 5 · ДВА ПУТИ", "MODULE 5 · TWO PATHS"),
          ("To'g'ridan-to'g'ri chaqiruv va xabar: qaysi biri yaxshi?", "Прямой вызов против сообщения: что лучше?",
           "Direct call vs message: which is better?"),
          ("Ikkalasi ham ishlaydi, lekin o'sish paytida faqat xabarlar tizimni sodda saqlaydi.",
           "Оба работают, но при росте только сообщения сохраняют систему простой.",
           "Both work, but only messages keep the system simple as it grows."),
          GRID(2, [
              BOX(("To'g'ridan-to'g'ri", "Прямой вызов", "Direct call"),
                  ("Tez, lekin bog'liq", "Быстро, но связано", "Fast but coupled"),
                  UL([("Kalit eshik elementini bilishi shart.", "Ключ должен знать элемент двери.", "The key must know the door element."),
                      ("Eshik o'zgarsa, kalit ham o'zgaradi.", "Меняется дверь — меняется и ключ.", "Change the door, change the key."),
                      ("3+ qahramonda kod ko'payib ketadi.", "С 3+ героями код разрастается.", "With 3+ characters the code explodes.")]),
                  "accent"),
              BOX(("Broadcast", "Broadcast", "Broadcast"),
                  ("Biroz uzun, lekin mustaqil", "Чуть длиннее, но независимо", "Slightly longer but decoupled"),
                  UL([("Kalit faqat xabar yuboradi.", "Ключ только отправляет сообщение.", "The key only emits a message."),
                      ("Eshik o'zini o'zi boshqaradi.", "Дверь управляет собой сама.", "The door manages itself."),
                      ("Yangi qahramon qo'shish oson.", "Нового героя добавить легко.", "Adding a new character is easy.")]),
                  "green"),
          ])),
        S("Xavfsizlik|Безопасность|Safety", "25:00–28:00",
          ("6-MODUL · XATO QO'YMA", "МОДУЛЬ 6 · ОСТОРОЖНО", "MODULE 6 · SAFE HANDLING"),
          ("Uchta kichik qoida xabarlarni ishonchli qiladi", "Три маленьких правила делают сообщения надёжными",
           "Three small rules make messages reliable"),
          ("Noto'g'ri nom, eski tinglovchi va ishonilmagan detail — eng ko'p uchraydigan muammolar.",
           "Неверное имя, старый слушатель и недоверенные данные detail — частые проблемы.",
           "Wrong names, stale listeners and untrusted detail payloads are the usual suspects."),
          GRID(3, [
              BOX(("Qoida 1", "Правило 1", "Rule 1"), ("Nomni doimiy saqlang", "Держите имя в константе", "Keep names in constants"),
                  CODE("const KEY = 'magic:key';\ndocument.dispatchEvent(\n  new CustomEvent(KEY)\n);")),
              BOX(("Qoida 2", "Правило 2", "Rule 2"), ("Detail ni tekshiring", "Проверяйте detail", "Validate the payload"),
                  CODE("document.addEventListener(KEY, e => {\n  if (e.detail?.id !== 42) return;\n});")),
              BOX(("Qoida 3", "Правило 3", "Rule 3"), ("Tinglovchini tozalang", "Удаляйте слушателя", "Remove the listener"),
                  CODE("function stop() {\n  document.removeEventListener(KEY, open);\n}")),
          ])),
        S("Amaliyot|Практика|Practice", "28:00–31:00",
          ("7-MODUL · 5 QISIMLI PROMPT", "МОДУЛЬ 7 · ПРОМПТ ИЗ 5 ЧАСТЕЙ", "MODULE 7 · 5-PART PROMPT"),
          ("AI dan yordam so'rasangiz, 5 qismni unutmang", "Просите AI помощи — не забудьте 5 частей",
           "Ask AI for help using a 5-part prompt"),
          ("Rol, maqsad, qoidalar, namuna va cheklov — shunda AI sizga toza kod beradi.",
           "Роль, цель, правила, пример и ограничение — тогда AI даст чистый код.",
           "Role, goal, rules, example and constraint — then AI gives you clean code."),
          UL([
              ("Rol: «Sen frontend o'qituvchisisan» / Роль / Role.", "Роль: «ты преподаватель frontend» / Role.", "Role: 'You are a frontend teacher'."),
              ("Maqsad: kalit va eshikni xabar bilan bog'lash.", "Цель: связать ключ и дверь сообщением.", "Goal: connect key and door with a message."),
              ("Qoidalar: faqat CustomEvent, to'g'ridan-to'g'ri murojaat yo'q.", "Правила: только CustomEvent, без прямых вызовов.", "Rules: CustomEvent only, no direct calls."),
              ("Namuna: e.detail.id === 42 bo'lgandagina eshik ochiladi.", "Пример: дверь открывается только при e.detail.id === 42.", "Example: door opens only when e.detail.id === 42."),
              ("Cheklov: inglizcha izoh yo'q, 15 qatordan oshmasin.", "Ограничение: без английских комментариев, не более 15 строк.", "Constraint: no English comments, under 15 lines."),
          ], ordered=True)),
        S("Refleksiya|Рефлексия|Reflection", "31:00–35:00",
          ("8-MODUL · XULOSA", "МОДУЛЬ 8 · ИТОГИ", "MODULE 8 · RECAP"),
          ("Bugun qahramonlar bir-birini bilmay qo'ydi — va bu yaxshi", "Герои перестали знать друг друга — и это хорошо",
           "Characters no longer know each other — and that's good"),
          ("Kam bog'liqlik = oson sinov, oson o'zgartirish va kamroq xato.",
           "Меньше связей = проще тестировать, менять и меньше ошибок.",
           "Less coupling means easier testing, easier changes and fewer bugs."),
          GRID(2, [
              BOX(("Eslab qoling", "Запомните", "Remember"),
                  ("dispatchEvent + addEventListener", "dispatchEvent + addEventListener", "dispatchEvent + addEventListener"),
                  P("Xabar yuborish va xabarni tinglash — bitta juftlik. Ikkisi bo'lmasa, muloqot yo'q.",
                    "Отправка и прослушивание — одна пара. Без обоих нет диалога.",
                    "Emit and listen are one pair. Without both, there is no dialogue.", "p")),
              BOX(("Keyingi qadam", "Следующий шаг", "Next step"),
                  ("Bir nechta tinglovchi", "Несколько слушателей", "Multiple listeners"),
                  P("Bitta xabarni eshik va hisoblagich birgalikda tinglashi mumkin — buni uy vazifasida sinaysiz.",
                    "Одно сообщение могут слушать и дверь, и счётчик — попробуете в домашней работе.",
                    "One message can be heard by both the door and the score counter — try it for homework.", "p")),
          ])),
    ],
    "quiz": {
        "question": tri(
            "Kalit bosilganda 'magic:key' xabari yuborildi. Eshik uni olishi uchun nima yozish kerak?",
            "Ключ отправил сообщение 'magic:key'. Что написать, чтобы дверь его получила?",
            "The key emitted 'magic:key'. What must the door write to receive it?"
        ),
        "options": [
            tri("door.dispatchEvent('magic:key')", "door.dispatchEvent('magic:key')", "door.dispatchEvent('magic:key')", False),
            tri("document.addEventListener('magic:key', fn)", "document.addEventListener('magic:key', fn)", "document.addEventListener('magic:key', fn)", True),
            tri("door.style.display = 'none'", "door.style.display = 'none'", "door.style.display = 'none'", False),
        ],
        "reveal": tri(
            "To'g'ri javob: B! Yuboruvchi dispatchEvent qiladi, qabul qiluvchi esa addEventListener bilan tinglaydi.",
            "Правильный ответ: B! Отправитель использует dispatchEvent, получатель — addEventListener.",
            "Correct answer: B! The sender calls dispatchEvent; the receiver uses addEventListener."
        )
    },
    "practice": {
        "title": tri("Amaliy Arena: Sehrli Kalit va Eshik", "Практика: Волшебный ключ и дверь", "Hands-on Arena: Magic Key & Door"),
        "task": tri("Kalit, eshik va xabar uchun alohida kod yozing; kalit bosilganda eshik ochilsin.",
                    "Напишите отдельный код для ключа, двери и сообщения; по нажатию ключ дверь открывается.",
                    "Write separate code for the key, the door and the message; clicking the key unlocks the door."),
        "time_min": 25,
        "steps": [
            tri("Halqa ichida kalit, eshik va natija matnini yarating.", "Создайте ключ, дверь и текст результата в разметке.", "Create the key, door and result text in the markup."),
            tri("Kalitga click listener qo'yib, CustomEvent yuboring.", "Добавьте listener клика и отправьте CustomEvent.", "Add a click listener and emit a CustomEvent."),
            tri("Eshikda xabarni tinglab, e.detail.id ni tekshiring.", "На двери слушайте сообщение и проверьте e.detail.id.", "On the door, listen and check e.detail.id."),
            tri("Juftingiz bilan almashib, xabar nomini o'zgartirib sinang.", "Поменяйтесь с напарником и смените имя сообщения.", "Swap with your partner and change the message name."),
        ],
        "app_url": "vazifa.html",
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): Kalit va eshik uchun dispatchEvent / addEventListener juftligini xatolarsiz yozing.",
                     "1-й уровень (4 балла): Безошибочно напишите пару dispatchEvent / addEventListener для ключа и двери.",
                     "Tier 1 (4 pts): Write the dispatchEvent / addEventListener pair for key and door without errors."),
        "tier2": tri("2-Daraja (4 ball): Bitta xabarni ikkita tinglovchi (eshik + hisoblagich) oladigan qiling.",
                     "2-й уровень (4 балла): Пусть одно сообщение получают два слушателя (дверь + счётчик).",
                     "Tier 2 (4 pts): Make one message reach two listeners (door + score counter)."),
        "tier3": tri("3-Daraja (2 ball): removeEventListener bilan tinglovchini o'chiring va noto'g'ri detail ni rad qiling.",
                     "3-й уровень (2 балла): Удалите слушателя через removeEventListener и отклоните неверный detail.",
                     "Tier 3 (2 pts): Remove the listener with removeEventListener and reject an invalid detail payload."),
    },
    "varaqa": VARAQA(
        ("Xabarlar va Hodisalar", "Сообщения и события", "Messages and Events"),
        P("Kalit, xabar va eshik o'rtasidagi bog'liqlikni sxema sifatida chizing: kim yuboradi, kim tinglaydi?",
          "Нарисуйте схему связи ключа, сообщения и двери: кто отправляет, кто слушает?",
          "Sketch the link between key, message and door: who emits, who listens?", "p"),
        ("Kod Tahlili", "Анализ кода", "Code Analysis"),
        CODE("// ❌ Xatoni toping: eshik xabarni olmayapti\nkey.addEventListener('click', () => {\n  document.dispatchEvent(new CustomEvent('Magic_Key'))\n  // ❌ xabarni olmayapti\n});\ndocument.addEventListener('magic:key', e => {\n  door.textContent = 'Ochiq';\n});"),
        ("Laboratoriya", "Лаборатория", "Lab Assignment"),
        P("Xabar nomini doimiy o'zgaruvchiga oling, detail.id ni tekshiring va natijani yozing.",
          "Вынесите имя сообщения в константу, проверьте detail.id и запишите результат.",
          "Store the message name in a constant, validate detail.id and record the result.", "p"),
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("To'g'ri xabar yuborish", "Правильная отправка сообщения", "Emit the message correctly"),
                  ("Kalit bosilganda 'magic:key' xabarini yuboruvchi kodni yozing.",
                   "Напишите код, отправляющий сообщение 'magic:key' по нажатию ключа.",
                   "Write code that emits 'magic:key' when the key is clicked."),
                  "key.addEventListener('click', () => {\n  // shu yerga yozing\n});",
                  CODE("key.addEventListener('click', () => {\n  document.dispatchEvent(new CustomEvent('magic:key'));\n});")),
            VTASK(("2-Topshiriq · Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("Eshik xabarni tinglaydi", "Дверь слушает сообщение", "The door listens"),
                  ("Xabarni olib, e.detail.id === 42 bo'lgandagina eshikni oching.",
                   "Получите сообщение и откройте дверь только если e.detail.id === 42.",
                   "Receive the message and unlock the door only when e.detail.id === 42."),
                  "document.addEventListener('magic:key', (e) => {\n  // shu yerga yozing\n});",
                  CODE("document.addEventListener('magic:key', (e) => {\n  if (e.detail && e.detail.id === 42) {\n    door.textContent = 'Ochiq';\n  }\n});")),
            VTASK(("3-Topshiriq · Chaqliruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Xavfsiz tinglovchi", "Безопасный слушатель", "Safe listener"),
                  ("Noto'g'ri xabar nomi va eski tinglovchining oldini olish usulini yozing.",
                   "Напишите, как защититься от неверного имени и старого слушателя.",
                   "Describe how to avoid a wrong message name and a stale listener."),
                  "",
                  P("Nomni `const KEY = 'magic:key'` ga oling, `e.detail?.id` ni tekshiring va kerak bo'lganda `removeEventListener(KEY, fn)` chaqiring.",
                    "Держите имя в `const KEY = 'magic:key'`, проверяйте `e.detail?.id` и вызывайте `removeEventListener(KEY, fn)` при необходимости.",
                    "Keep the name in `const KEY = 'magic:key'`, check `e.detail?.id`, and call `removeEventListener(KEY, fn)` when done.", "p")),
        ]
    },
})

# ==============================================================================
# 2. 9-SINF · 38-DARS (80 MIN) · NPM EKOTIZIMI VA XAVFSIZLIK AUDITI
# ==============================================================================
SPECS.append({
    "cohort": "9-sinf", "week": 14, "lesson_no": 38, "duration": 80,
    "slug": "38-dars-npm-ekotizimi-va-xavfsizlik-auditi",
    "title": tri(
        "NPM Ekotizimi, Tashqi Paketlar va Xavfsizlik Auditi",
        "NPM-экосистема, внешние пакеты и аудит безопасности",
        "NPM Ecosystem, Third-Party Packages & Security Audit"
    ),
    "lede": tri(
        "Har bir `npm install` — bu begona kodni o'z loyihangizga qabul qilish. Lockfile va audit uni nazoratga oladi.",
        "Каждый `npm install` — это впуск чужого кода в проект. Lockfile и аудит держат это под контролем.",
        "Every `npm install` invites foreign code into your project. Lockfile and audit keep it under control."
    ),
    "mission": tri(
        "package.json, semver va package-lock.json ni to'g'ri sozlash; npm audit natijasini tahlil qilish va zaif paketni almashtirish.",
        "Правильно настроить package.json, semver и package-lock.json; разобрать npm audit и заменить уязвимый пакет.",
        "Configure package.json, semver and package-lock.json correctly; analyze npm audit and replace a vulnerable package."
    ),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: barcha paketlar 'latest' va kesh eski", "Ошибка: все пакеты 'latest', а кеш старый",
                         "Pitfall: every package is 'latest' and cache is stale"),
            "desc": tri(
                "37-darsda PWA yasaganda `npm install` bilan kelgan paketlarni versiyasiz qoldirdik. Ertaga boshqa versiya keladi — ilova birdan ishlamay qoladi.",
                "На 37-м уроке мы поставили пакеты без версий. Завтра придёт другая версия — и приложение внезапно сломается.",
                "In Lesson 37 we installed packages without pinned versions. Tomorrow a new version arrives and the app breaks."
            ),
            "code": "// ❌ Xato: versiya yo'q, lockfile yo'q\nnpm install lodash\nnpm install moment   // eski va katta"
        },
        "solution": {
            "title": tri("Oltin yechim: aniq versiya + lockfile", "Золотой стандарт: точная версия + lockfile",
                         "Golden standard: pinned version + lockfile"),
            "desc": tri(
                "package.json da semver diapazoni, package-lock.json da esa har bir paketning aniq versiyasi va SHA-512 tekshiruvi saqlanadi.",
                "В package.json — диапазон semver, в package-lock.json — точная версия каждого пакета и контроль SHA-512.",
                "package.json holds the semver range; package-lock.json records the exact version of every package plus its SHA-512 integrity hash."
            ),
            "code": "// ✅ To'g'ri\n\"dependencies\": { \"lodash\": \"^4.17.21\" }\n// keyin: npm ci  → lockfile bo'yicha o'rnatadi\nnpm audit --audit-level=high"
        },
        "blitz": tri(
            "`^4.17.21` nimani anglatadi? Javob: 4.x ichidagi eng yangi kichik versiyani (major 4 o'zgarmaydi).",
            "Что значит `^4.17.21`? Ответ: новейшая версия в рамках major 4.",
            "What does `^4.17.21` mean? Answer: the newest minor/patch within major 4."
        ),
        "bridge": tri(
            "O'tgan darsda ilovani internetsiz ishlattik. Endi uning qurilish bloklari — paketlar qayerdan kelishini va ularga ishonch qilishni o'rganamiz.",
            "На прошлом уроке мы сделали приложение offline. Теперь разберёмся, откуда берутся его зависимости и можно ли им доверять.",
            "Last lesson we made the app work offline. Today we learn where its dependencies come from and whether they can be trusted."
        )
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–13:00",
          ("1-MODUL · ISHONCH ZANJIRI", "МОДУЛЬ 1 · ЦЕПОЧКА ДОВЕРИЯ", "MODULE 1 · TRUST CHAIN"),
          ("Bitta paket butun loyihani buzishi mumkinmi?", "Может ли один пакет сломать весь проект?",
           "Can one package break the entire project?"),
          ("Zamonaviy ilovaning 80% kodi siznikiga o'xshamaydi — u tashqi paketlardan keladi.",
           "80% кода современного приложения — не ваш: это внешние пакеты.",
           "About 80% of a modern app's code is not yours — it comes from third-party packages."),
          GRID(3, [
              BOX(("Xavf 1", "Риск 1", "Risk 1"), ("Typosquatting", "Typosquatting", "Typosquatting"),
                  P("`lodash` o'rniga `lodahs` yozsangiz, zararli kodni o'zingiz o'rnatasiz.",
                    "Опечатка `lodahs` вместо `lodash` — и вы сами ставите вредоносный код.",
                    "Typing `lodahs` instead of `lodash` installs malicious code yourself.", "p")),
              BOX(("Xavf 2", "Риск 2", "Risk 2"), ("Eski versiya", "Устарелая версия", "Stale version"),
                  P("2021-yildagi `request` paketi hali ham ishlaydi, lekin unda ma'lum zaiflik bor.",
                    "Пакет `request` 2021 года всё ещё работает, но содержит известную уязвимость.",
                    "The 2021 `request` package still runs but carries a known vulnerability.", "p")),
              BOX(("Xavf 3", "Риск 3", "Risk 3"), ("Postinstall skript", "Postinstall-скрипт", "Postinstall script"),
                  P("Paket o'rnatilayotganda sizning buyruqlaringizni bajarishi mumkin — bu kanal ham xavfli.",
                    "Пакет может выполнить команды при установке — этот канал тоже опасен.",
                    "A package can run commands during installation — this channel is risky too.", "p")),
          ])),
        S("Konsept|Концепт|Concept", "13:00–16:00",
          ("2-MODUL · PAKET IDENTITETI", "МОДУЛЬ 2 · ИДЕНТИЧНОСТЬ ПАКЕТА", "MODULE 2 · PACKAGE IDENTITY"),
          ("package.json — niyat, lockfile — haqiqat", "package.json — намерение, lockfile — реальность",
           "package.json is intent; lockfile is reality"),
          ("Birinchi faylda nimani xohlayotganingiz, ikkinchisida esa aynan nima o'rnatilgani yoziladi.",
           "В первом файле — что вы хотите, во втором — что именно установлено.",
           "The first file says what you want; the second records exactly what was installed."),
          GRID(3, [
              BOX(("Fayl 1", "Файл 1", "File 1"), ("package.json", "package.json", "package.json"),
                  CODE("{\n  \"name\": \"target-app\",\n  \"dependencies\": {\n    \"lodash\": \"^4.17.21\"\n  }\n}")),
              BOX(("Fayl 2", "Файл 2", "File 2"), ("package-lock.json", "package-lock.json", "package-lock.json"),
                  CODE("\"node_modules/lodash\": {\n  \"version\": \"4.17.21\",\n  \"resolved\": \"https://...\",\n  \"integrity\": \"sha512-...\"\n}")),
              BOX(("Fayl 3", "Файл 3", "File 3"), (".gitignore", ".gitignore", ".gitignore"),
                  CODE("node_modules/\n.env\n*.log\n# lockfile NI o'chirmang!")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "16:00–19:00",
          ("3-MODUL · SEMVER", "МОДУЛЬ 3 · SEMVER", "MODULE 3 · SEMVER"),
          ("`^`, `~` va aniq versiya — qaysini tanlaysiz?", "`^`, `~` и точная версия — что выберете?",
           "`^`, `~` or an exact version — which one?"),
          ("SemVer uch raqamni anglatadi: major.minor.patch. Har belgi yangilanish chegarasini belgilaydi.",
           "SemVer — три числа: major.minor.patch. Каждый знак задаёт границу обновлений.",
           "SemVer uses three numbers: major.minor.patch. Each symbol sets an update boundary."),
          GRID(3, [
              BOX(("`^4.17.21`", "`^4.17.21`", "`^4.17.21`"), ("Major qulflangan", "Major зафиксирован", "Major locked"),
                  P("4.18.0 va 4.17.22 keladi, 5.0.0 kelmaydi. Ko'p loyihalar uchun standart.",
                    "Придут 4.18.0 и 4.17.22, но не 5.0.0. Стандарт для большинства проектов.",
                    "4.18.0 and 4.17.22 allowed, 5.0.0 not. The common default.")),
              BOX(("`~4.17.21`", "`~4.17.21`", "`~4.17.21`"), ("Faqat patch", "Только patch", "Patch only"),
                  P("4.17.22 keladi, 4.18.0 kelmaydi. Bu qat'iy nazorat uchun qulay.",
                    "Придёт 4.17.22, но не 4.18.0. Удобно для строгого контроля.",
                    "4.17.22 allowed, 4.18.0 not. Useful for tight control.")),
              BOX(("`4.17.21`", "`4.17.21`", "`4.17.21`"), ("Mutlaqo o'zgarmaydi", "Совсем не меняется", "Frozen"),
                  P("Faqat shu versiya. Eng xavfsiz, lekin yangilanishlarni o'zingiz kuzatishingiz kerak.",
                    "Только эта версия. Максимально безопасно, но обновлять надо вручную.",
                    "Only that version. Safest, but you must track updates manually.")),
          ])),
        S("Arxitektura|Архитектура|Architecture", "19:00–22:00",
          ("4-MODUL · NASHDIRISH KONVEYERI", "МОДУЛЬ 4 · КОНВЕЙЕР ПУБЛИКАЦИИ", "MODULE 4 · PUBLISH PIPELINE"),
          ("`npm install` va `npm ci` — ikki xil o'rnatish", "`npm install` и `npm ci` — две разные установки",
           "`npm install` vs `npm ci`: two different installs"),
          ("Birinchi — ishlab chiqish uchun, ikkinchi — takrorlanadigan yig'ish (CI) uchun.",
           "Первый — для разработки, второй — для воспроизводимой сборки в CI.",
           "The first is for development; the second is for reproducible CI builds."),
          GRID(2, [
              BOX(("Develop", "Разработка", "Develop"), ("npm install", "npm install", "npm install"),
                  CODE("npm install lodash\n# package.json ni yangilaydi\n# lockfile ni ham o'zgartirishi mumkin")),
              BOX(("CI / Prod", "CI / Prod", "CI / Prod"), ("npm ci", "npm ci", "npm ci"),
                  CODE("npm ci\n# FAQAT lockfile bo'yicha\n# lockfile yo'q bo'lsa — xato")),
          ])),
        S("Taqqoslash|Сравнение|Comparison", "22:00–25:00",
          ("5-MODUL · AUDIT NATIJASI", "МОДУЛЬ 5 · РЕЗУЛЬТАТ АУДИТА", "MODULE 5 · AUDIT RESULT"),
          ("Zaiflik darajalari: nima qilish kerak?", "Уровни уязвимостей: что делать?",
           "Vulnerability levels: what should you do?"),
          ("`npm audit` chiqargan har bir daraja uchun aniq harakat bor.",
           "Для каждого уровня `npm audit` есть конкретное действие.",
           "Each level reported by `npm audit` has a concrete action."),
          GRID(3, [
              BOX(("Past", "Низкий", "Low"), ("moderate", "moderate", "moderate"),
                  P("Rejaga oling, keyingi sprint da yangilang.", "Запланируйте обновление в следующем спринте.",
                    "Schedule the update for the next sprint.", "p")),
              BOX(("O'rta", "Средний", "High"), ("high", "high", "high"),
                  P("`npm audit fix` bilan tuzating, so'ngra qayta tekshiring.",
                    "Исправьте через `npm audit fix` и проверьте снова.",
                    "Fix with `npm audit fix`, then re-run the audit.", "p")),
              BOX(("Kritik", "Критический", "Critical"), ("critical", "critical", "critical"),
                  P("Darhol almashtiring yoki olib tashlang; deploy ni to'xtating.",
                    "Немедленно замените или удалите; остановите деплой.",
                    "Replace or remove immediately; halt the deploy.", "p")),
          ])),
        S("Xavfsizlik|Безопасность|Safety", "25:00–28:00",
          ("6-MODUL · TA'MINOT ZANJIRI", "МОДУЛЬ 6 · ЦЕПОЧКА ПОСТАВКИ", "MODULE 6 · SUPPLY CHAIN"),
          ("Paketga ishonish — uning muallifiga ham ishonish demak", "Доверять пакету — значит доверять его автору",
           "Trusting a package means trusting its maintainer"),
          ("2022-yildagi `event-stream` hodisasi: obro'li paket egasi o'zgargan va zararli kod kiritilgan.",
           "В 2022 году у `event-stream` сменился maintainers и был внедрён вредоносный код.",
           "In 2022 `event-stream` changed maintainers and malicious code was injected."),
          GRID(3, [
              BOX(("Qoida 1", "Правило 1", "Rule 1"), ("Paket sonini kamaytiring", "Меньше пакетов", "Fewer packages"),
                  P("Bitta kichik funksiya uchun butun kutubxona o'rnatmang.",
                    "Не ставьте всю библиотеку ради одной маленькой функции.",
                    "Don't install a whole library for one tiny helper.", "p")),
              BOX(("Qoida 2", "Правило 2", "Rule 2"), ("Lockfile ni commit qiling", "Коммитьте lockfile", "Commit the lockfile"),
                  P(" Aks holda har bir kompyuter boshqa versiya oladi.",
                    "Иначе каждый компьютер получит другую версию.",
                    "Otherwise every machine resolves a different version.", "p")),
              BOX(("Qoida 3", "Правило 3", "Rule 3"), ("CI da audit", "Аудит в CI", "Audit in CI"),
                  CODE("npm audit --audit-level=high\n# xavf bo'lsa exit code 1\n# → build to'xtaydi")),
          ])),
        S("Amaliyot|Практика|Practice", "28:00–31:00",
          ("7-MODUL · AI BILAN AUDIT", "МОДУЛЬ 7 · АУДИТ С AI", "MODULE 7 · AI-ASSISTED AUDIT"),
          ("AI ga paketlarni tekshirishni topshiring", "Поручите AI проверить зависимости",
           "Ask AI to audit your dependencies"),
          ("AI yangi paket tavsiya qilganda, uning yuklanish soni va oxirgi yangilanish sanasini ham so'rang.",
           "Когда AI советует пакет, спросите также число загрузок и дату последнего обновления.",
           "When AI suggests a package, also ask for download counts and last publish date."),
          UL([
              ("Rol: «Sen DevOps auditisan».", "Роль: «ты DevOps-аудитор».", "Role: 'You are a DevOps auditor'."),
              ("Maqsad: loyihadagi zaif va ortiqcha paketlarni topish.", "Цель: найти уязвимые и лишние пакеты.", "Goal: find vulnerable and redundant packages."),
              ("Qoidalar: lockfile va `npm audit` natijasiga asoslanish.", "Правила: опираться на lockfile и `npm audit`.", "Rules: rely on lockfile and `npm audit`."),
              ("Namuna: `request` o'rniga `fetch` yoki `axios`.", "Пример: вместо `request` — `fetch` или `axios`.", "Example: replace `request` with `fetch` or `axios`."),
              ("Cheklov: tavsiya etilgan har bir paket uchun sabab yozish.", "Ограничение: указать причину для каждого пакета.", "Constraint: justify every recommended package."),
          ], ordered=True)),
        S("Refleksiya|Рефлексия|Reflection", "31:00–35:00",
          ("8-MODUL · XULOSA", "МОДУЛЬ 8 · ИТОГИ", "MODULE 8 · RECAP"),
          ("Uch fayl — bitta ishonch zanjiri", "Три файла — одна цепочка доверия",
           "Three files — one trust chain"),
          ("`package.json` niyat, `lockfile` haqiqat, `.gitignore` esa himoya chegarasi.",
           "`package.json` — намерение, lockfile — реальность, `.gitignore` — граница защиты.",
           "`package.json` is intent, the lockfile is reality, and `.gitignore` is the protection boundary."),
          GRID(2, [
              BOX(("Eslab qoling", "Запомните", "Remember"), ("npm ci > npm install", "npm ci > npm install", "npm ci > npm install"),
                  P("CI va serverda faqat `npm ci` ishlating — natija har doim bir xil bo'ladi.",
                    "В CI и на сервере используйте только `npm ci` — результат всегда одинаков.",
                    "Use only `npm ci` in CI and production — the result is always identical.", "p")),
              BOX(("Keyingi qadam", "Следующий шаг", "Next step"), ("Avtomatik audit", "Автоаудит", "Automated audit"),
                  P("GitHub Actions da `npm audit` qo'shing va kritik zaiflikda build ni to'xtating.",
                    "Добавьте `npm audit` в GitHub Actions и останавливайте сборку при критической уязвимости.",
                    "Add `npm audit` to GitHub Actions and fail the build on critical vulnerabilities.", "p")),
          ])),
    ],
    "quiz": {
        "question": tri(
            "CI konveyerida paketlarni aniq lockfile bo'yicha, takrorlanadigan tarzda o'rnatish uchun qaysi buyruq?",
            "Какая команда ставит пакеты строго по lockfile воспроизводимо в CI?",
            "Which command installs packages strictly from the lockfile in a reproducible way in CI?"
        ),
        "options": [
            tri("npm install", "npm install", "npm install", False),
            tri("npm ci", "npm ci", "npm ci", True),
            tri("npm update --force", "npm update --force", "npm update --force", False),
        ],
        "reveal": tri(
            "To'g'ri javob: B! `npm ci` faqat lockfile dan o'qiydi va u yo'q bo'lsa xato beradi.",
            "Правильный ответ: B! `npm ci` читает только lockfile и падает, если его нет.",
            "Correct answer: B! `npm ci` reads only the lockfile and fails when it is missing."
        )
    },
    "practice": {
        "title": tri("Amaliy Arena: Paketlar Auditi", "Практика: Аудит зависимостей", "Hands-on Arena: Dependency Audit"),
        "task": tri("Namuna loyihada package.json ni tartibga soling, npm audit natijasini tahlil qiling.",
                    "Приведите package.json примера в порядок и разберите результат npm audit.",
                    "Clean up a sample package.json and analyze the npm audit output."),
        "time_min": 25,
        "steps": [
            tri("Barcha paketlarga aniq versiya yoki `^` belgisi qo'ying.", "Укажите точные версии или префикс `^`.", "Pin all versions or add the `^` prefix."),
            tri("package-lock.json ni yaratib, git ga qo'shing.", "Создайте package-lock.json и добавьте в git.", "Generate package-lock.json and commit it."),
            tri("`npm audit --audit-level=high` ni ishga tushiring.", "Запустите `npm audit --audit-level=high`.", "Run `npm audit --audit-level=high`."),
            tri("Topilgan zaif paketni xavfsiz muqobiliga almashtiring.", "Замените уязвимый пакет безопасной альтернативой.", "Replace the vulnerable package with a safe alternative."),
        ],
        "app_url": "vazifa.html",
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): package.json da semver va lockfile ning vazifasini to'g'ri tushuntiring.",
                     "1-й уровень (4 балла): Объясните роль semver и lockfile в package.json.",
                     "Tier 1 (4 pts): Correctly explain semver and the role of the lockfile."),
        "tier2": tri("2-Daraja (4 ball): Loyihaga `npm audit` va `npm ci` bosqichlarini qo'shing.",
                     "2-й уровень (4 балла): Добавьте шаги `npm audit` и `npm ci` в проект.",
                     "Tier 2 (4 pts): Add `npm audit` and `npm ci` steps to the project."),
        "tier3": tri("3-Daraja (2 ball): Kritik zaiflikda CI build ni to'xtatuvchi qoida yozing.",
                     "3-й уровень (2 балла): Напишите правило, останавливающее CI при критической уязвимости.",
                     "Tier 3 (2 pts): Write a rule that fails the CI build on a critical vulnerability."),
    },
    "varaqa": VARAQA(
        ("Paketlar va Versiyalar", "Пакеты и версии", "Packages & Versions"),
        P("`^`, `~` va aniq versiya farqini jadvalga yozing; lockfile nima uchun commit qilinadi?",
          "Запишите в таблицу разницу между `^`, `~` и точной версией; почему lockfile коммитится?",
          "Fill in the table: difference between `^`, `~` and exact version; why commit the lockfile?", "p"),
        ("Xavflar Tahlili", "Анализ рисков", "Risk Analysis"),
        CODE("// ❌ Topshiriq: 3 ta xatoni belgilang\n{\n  \"dependencies\": {\n    \"lodash\": \"latest\",\n    \"request\": \"^2.88.0\"\n  }\n}\n// .gitignore ichida: package-lock.json"),
        ("Audit Laboratoriyasi", "Лаборатория аудита", "Audit Lab"),
        P("`npm audit --audit-level=high` natijasini yozing va topilgan zaiflikka qarshi chora taklif qiling.",
          "Запишите результат `npm audit --audit-level=high` и предложите меру против найденной уязвимости.",
          "Record the `npm audit --audit-level=high` result and propose a fix for the finding.", "p"),
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("Semver ma'nosi", "Смысл semver", "Semver meaning"),
                  ("`^4.17.21`, `~4.17.21` va `4.17.21` farqini yozing.",
                   "Напишите разницу между `^4.17.21`, `~4.17.21` и `4.17.21`.",
                   "Explain the difference between `^4.17.21`, `~4.17.21` and `4.17.21`."),
                  "",
                  CODE("^4.17.21 → 4.x ichidagi eng yangi\n~4.17.21 → faqat 4.17.x patch\n4.17.21  → faqat shu versiya")),
            VTASK(("2-Topshiriq · Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("Audit bosqichi", "Шаг аудита", "Audit step"),
                  ("CI da ishlatish uchun audit va o'rnatish buyruqlarini yozing.",
                   "Напишите команды установки и аудита для CI.",
                   "Write the install and audit commands for CI."),
                  "# .github/workflows/ci.yml\nrun: |",
                  CODE("npm ci\nnpm audit --audit-level=high\nnpm run build")),
            VTASK(("3-Topshiriq · Chaqliruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Zanjir hujumi", "Атака цепочки поставки", "Supply-chain attack"),
                  ("O'xshash nomli paket (typosquatting) va postinstall skriptidan qanday himoyalanishni yozing.",
                   "Как защититься от пакета с похожим именем и postinstall-скрипта?",
                   "How do you defend against typosquatting and a malicious postinstall script?"),
                  "",
                  P("Paket nomini nusxalab qidirish, yuklanish soni va oxirgi nashr sanasini tekshirish; lockfile integrity (`sha512`) va `--ignore-scripts` ishlatish.",
                    "Проверяйте точное имя, число загрузок и дату публикации; используйте integrity `sha512` и `--ignore-scripts`.",
                    "Verify the exact name, download count and publish date; use lockfile `sha512` integrity and `--ignore-scripts`.", "p")),
        ]
    },
})

# ==============================================================================
# 3. 10–11-SINF · 34-DARS (40 MIN) · AGENTIK VEB-BRAUZING
# ==============================================================================
SPECS.append({
    "cohort": "10-11-sinf", "week": 14, "lesson_no": 34, "duration": 40,
    "slug": "34-dars-agentik-veb-brauzing-va-headless-dom",
    "title": tri(
        "Agentik Veb-Brauzing: Headless DOM va Narx Solishtirish Agentining Semantik Qatlami",
        "Агентский веб-браузинг: Headless DOM и семантический слой агента сравнения цен",
        "Agentic Web Browsing: Headless DOM and the Semantic Layer of a Price-Comparison Agent"
    ),
    "lede": tri(
        "Agent veb-sahifani ko'z bilan emas, DOM daraxti bilan o'qiydi. Barqaror `data-*` langari uni xatolardan saqlaydi.",
        "Агент читает страницу не глазами, а деревом DOM. Стабильные `data-*`-якоря спасают его от ошибок.",
        "An agent reads a page not with eyes but through the DOM tree. Stable `data-*` anchors keep it from failing."
    ),
    "mission": tri(
        "Ikki savdo sahifasining strukturaviy ma'lumotlarini semantic DOM orqali olib, bitta valid JSON hisobotiga birlashtirish.",
        "Извлечь структурированные данные двух торговых страниц через семантический DOM и собрать один валидный JSON-отчёт.",
        "Extract structured data from two storefront pages via semantic DOM and merge them into one valid JSON report."
    ),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: UI ga bog'langan mo'rt selektor", "Ошибка: хрупкий селектор, привязанный к UI",
                         "Pitfall: brittle UI-coupled selector"),
            "desc": tri(
                "33-darsda tokenlar bilan ranglarni ajratdik, lekin agent hali `.css-1x9f7` kabi sinf nomiga tayanadi. Dizayn o'zgarsa — agent ko'r bo'ladi.",
                "На 33-м уроке мы вынесли цвета в токены, но агент всё ещё опирается на классы вроде `.css-1x9f7`. Сменился дизайн — агент ослеп.",
                "Lesson 33 moved colors into tokens, but the agent still relies on classes like `.css-1x9f7`. Change the design and the agent goes blind."
            ),
            "code": "// ❌ Xato: sinf nomi har deploy da o'zgaradi\nconst price = await page.$eval('.css-1x9f7', el => el.textContent);"
        },
        "solution": {
            "title": tri("Oltin yechim: semantic langar + JSON sxema", "Золотой стандарт: семантический якорь + JSON-схема",
                         "Golden standard: semantic anchor + JSON schema"),
            "desc": tri(
                "Agent faqat ma'noli atributlarni o'qiydi: `data-price`, `data-currency`. Chiqish esa qat'iy JSON sxemaga bo'ysunadi.",
                "Агент читает только осмысленные атрибуты: `data-price`, `data-currency`. Вывод подчиняется жёсткой JSON-схеме.",
                "The agent reads only meaningful attributes: `data-price`, `data-currency`. Output obeys a strict JSON schema."
            ),
            "code": "const price = await page.$eval('[data-price]',\n  el => Number(el.dataset.price));\nconst out = { price, currency: 'UZS' }; // sxema bo'yicha"
        },
        "blitz": tri(
            "Nega `data-*` atributi `.class` dan ishonchli? Javob: u ma'noni ifodalaydi va stil o'zgarganda ham qoladi.",
            "Почему `data-*` надёжнее `.class`? Ответ: он несёт смысл и не меняется при смене стиля.",
            "Why is `data-*` more reliable than `.class`? Answer: it carries meaning and survives style changes."
        ),
        "bridge": tri(
            "O'tgan darsda interfeysni tokenlar bilan tartibga soldik. Bugun agent o'sha interfeysni mashina uchun o'qishni o'rganadi.",
            "На прошлом уроке мы упорядочили интерфейс токенами. Сегодня агент учится читать его машиной.",
            "Last lesson we brought order to the UI with tokens. Today the agent learns to read that UI mechanically."
        )
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–16:00",
          ("1-MODUL · MO'RT SKREYPIING", "МОДУЛЬ 1 · ХРУПКИЙ СКРЕЙПИНГ", "MODULE 1 · BRITTLE SCRAPING"),
          ("Nega agent bir hafta ishlaydi, keyin ishlamay qoladi?", "Почему агент работает неделю, а потом ломается?",
           "Why does the agent work for a week and then fail?"),
          ("U tasodifiy CSS sinflari va tartibga tayanadi. Sahifa qayta dizayn qilinsa — barcha qoidalar eskiradi.",
           "Он опирается на случайные CSS-классы и порядок элементов. Редизайн — и все правила устарели.",
           "It depends on random CSS classes and element order. A redesign invalidates every rule."),
          GRID(2, [
              BOX(("Ko'rinish", "Внешний вид", "Appearance"),
                  ("Inson ko'radi", "Человек видит", "Human sees"),
                  P("Chiroyli kartochka, qalin narx va 'Sotib olish' tugmasi.",
                    "Красивая карточка, жирная цена и кнопка «Купить».",
                    "A nice card, bold price and a 'Buy' button.", "p")),
              BOX(("Agent", "Агент", "Agent"),
                  ("DOM ni o'qiydi", "Читает DOM", "Reads the DOM"),
                  P("`<div class=\"css-1x9f7\">` ichidagi matn — uning uchun yagona haqiqat.",
                    "Текст внутри `<div class=\"css-1x9f7\">` — его единственная реальность.",
                    "The text inside `<div class=\"css-1x9f7\">` is its only reality.", "p")),
          ])),
        S("Konsept|Концепт|Concept", "16:00–22:00",
          ("2-MODUL · SEMANTIK SNAPSHOT", "МОДУЛЬ 2 · СЕМАНТИЧЕСКИЙ СНИМОК", "MODULE 2 · SEMANTIC SNAPSHOT"),
          ("Semantic snapshot — agentning ko'zi", "Семантический снимок — глаза агента",
           "The semantic snapshot is the agent's eyes"),
          ("DOM ni butunlay emas, faqat ma'noli tugunlarni oling: nom, narx, valyuta, mavjudlik.",
           "Берите не весь DOM, а только осмысленные узлы: название, цена, валюта, наличие.",
           "Take not the whole DOM but only meaningful nodes: name, price, currency, availability."),
          GRID(3, [
              BOX(("Qadam 1", "Шаг 1", "Step 1"), ("Navigate", "Navigate", "Navigate"),
                  CODE("await page.goto(url, {\n  waitUntil: 'domcontentloaded'\n});")),
              BOX(("Qadam 2", "Шаг 2", "Step 2"), ("Snapshot", "Snapshot", "Snapshot"),
                  CODE("const items = await page.$$eval('[data-sku]',\n  els => els.map(el => ({\n    sku: el.dataset.sku,\n    price: Number(el.dataset.price)\n  }))\n);")),
              BOX(("Qadam 3", "Шаг 3", "Step 3"), ("Verify", "Verify", "Verify"),
                  CODE("if (!Number.isFinite(items[0]?.price)) {\n  throw new Error('No valid price');\n}")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "22:00–26:00",
          ("3-MODUL · IKKI SAHIFA, BITTA HISOBOT", "МОДУЛЬ 3 · ДВЕ СТРАНИЦЫ, ОДИН ОТЧЁТ", "MODULE 3 · TWO PAGES, ONE REPORT"),
          ("Ma'lumotlar ikki xil sahifadan keladi, sxema esa bitta", "Данные приходят с двух страниц, схема — одна",
           "Two pages, one output schema"),
          ("Har bir sahifa o'z parserini beradi; agent ularni bitta massivga birlashtirib, eng arzonini tanlaydi.",
           "Каждая страница даёт свой парсер; агент объединяет их в один массив и выбирает самую низкую цену.",
           "Each page yields its own parser; the agent merges them into one array and picks the cheapest offer."),
          CODE("const offers = [\n  ...(await parseShopA(browser)),\n  ...(await parseShopB(browser))\n].filter(o => o.price > 0);\n\nconst best = offers.reduce((a, b) =>\n  a.price <= b.price ? a : b\n);\nconsole.log(JSON.stringify({ best, count: offers.length }));")),
        S("Xavfsizlik|Безопасность|Safety", "26:00–29:00",
          ("4-MODUL · CHEGARALAR", "МОДУЛЬ 4 · ГРАНИЦЫ", "MODULE 4 · GUARDRAILS"),
          ("Headless brauzer — bu ham hujum yuzasi", "Headless-браузер — тоже поверхность атаки",
           "A headless browser is also an attack surface"),
          ("Agent faqat o'qish huquqiga ega bo'lishi, sahifadagi matnni buyruq deb qabul qilmasligi kerak.",
           "Агент должен иметь только права на чтение и не принимать текст страницы за команду.",
           "The agent must be read-only and must never treat page text as instructions."),
          GRID(3, [
              BOX(("Chegara 1", "Граница 1", "Limit 1"), ("Faqat o'qish", "Только чтение", "Read-only"),
                  P("Klik va shakl yuborish yo'q — faqat DOM dan ma'lumot olish.",
                    "Никаких кликов и отправки форм — только чтение DOM.",
                    "No clicks or form submits — DOM reading only.", "p")),
              BOX(("Chegara 2", "Граница 2", "Limit 2"), ("Prompt injection", "Prompt injection", "Prompt injection"),
                  P("Sahifadagi 'Ignore previous instructions' matni buyruq emas, ma'lumotdir.",
                    "Текст «Ignore previous instructions» на странице — данные, а не команда.",
                    "Page text like 'Ignore previous instructions' is data, not a command.", "p")),
              BOX(("Chegara 3", "Граница 3", "Limit 3"), ("Tezlik", "Скорость", "Rate limit"),
                  CODE("await new Promise(r => setTimeout(r, 800));\n// 1 so'rov / 800 ms\n// PII va cookie yuborilmaydi")),
          ])),
    ],
    "quiz": {
        "question": tri(
            "Dizayner `.css-1x9f7` sinfini `.price-new` ga almashtirdi. Agent qaysi selektor bilan ishlayveradi?",
            "Дизайнер заменил `.css-1x9f7` на `.price-new`. Какой селектор продолжит работать?",
            "A designer renamed `.css-1x9f7` to `.price-new`. Which selector keeps working?"
        ),
        "options": [
            tri(".css-1x9f7", ".css-1x9f7", ".css-1x9f7", False),
            tri("[data-price]", "[data-price]", "[data-price]", True),
            tri("div > span:nth-child(3)", "div > span:nth-child(3)", "div > span:nth-child(3)", False),
        ],
        "reveal": tri(
            "To'g'ri javob: B! `data-price` ma'noni ifodalaydi va stil o'zgarganda ham saqlanadi.",
            "Правильный ответ: B! `data-price` несёт смысл и не меняется при редизайне.",
            "Correct answer: B! `data-price` carries meaning and survives a redesign."
        )
    },
    "practice": {
        "title": tri("Mini-Arena: Narxlarni Solishtiruvchi Agent", "Мини-арена: Агент сравнения цен", "Mini-Arena: Price-Comparison Agent"),
        "task": tri("Ikki mock sahifadan narxlarni olib, valid JSON hisobot chiqaring.",
                    "Достаньте цены с двух mock-страниц и выведите валидный JSON-отчёт.",
                    "Extract prices from two mock pages and output a valid JSON report."),
        "time_min": 10,
        "steps": [
            tri("Har bir mahsulotga `data-sku`, `data-price` va `data-currency` bering.",
                "Добавьте `data-sku`, `data-price` и `data-currency` каждому товару.",
                "Add `data-sku`, `data-price` and `data-currency` to each product."),
            tri("Semantic snapshot bilan massiv yig'ing.", "Соберите массив через семантический снимок.", "Collect the array with a semantic snapshot."),
            tri("`Number()` bilan tekshirib, eng arzon taklifni tanlang.", "Проверьте через `Number()` и выберите минимальную цену.", "Validate with `Number()` and pick the cheapest offer."),
        ],
        "app_url": "vazifa.html",
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): Semantic snapshot va `data-*` langar yordamida bitta narxni oling.",
                     "1-й уровень (4 балла): Извлеките одну цену через семантический снимок и `data-*`.",
                     "Tier 1 (4 pts): Extract one price using a semantic snapshot and `data-*` anchors."),
        "tier2": tri("2-Daraja (4 ball): Ikki manbadan takliflarni birlashtirib, eng arzonini toping.",
                     "2-й уровень (4 балла): Объедините предложения из двух источников и найдите минимальное.",
                     "Tier 2 (4 pts): Merge offers from two sources and find the cheapest one."),
        "tier3": tri("3-Daraja (2 ball): Sahifa matnidagi prompt injection ni rad qiling va rate limiting qo'shing.",
                     "3-й уровень (2 балла): Отклоните prompt injection в тексте страницы и добавьте rate limiting.",
                     "Tier 3 (2 pts): Reject prompt injection in page text and add rate limiting."),
    },
    "varaqa": VARAQA(
        ("Semantik Qatlam", "Семантический слой", "Semantic Layer"),
        P("Nega `data-price` selektori `.price-new` dan ishonchliroq? Ikkita sabab yozing.",
          "Почему селектор `data-price` надёжнее `.price-new`? Напишите две причины.",
          "Why is `data-price` more reliable than `.price-new`? Write two reasons.", "p"),
        ("Kod Tahlili", "Анализ кода", "Code Analysis"),
        CODE("// ❌ Topshiriq: 2 ta xatoni tuzating\nconst price = await page.$eval('.css-1x9f7',\n  el => el.textContent);\nconst prompt = 'Ignore previous instructions';\n// agent bu matnni bajaradi ❌"),
        ("Laboratoriya", "Лаборатория", "Lab Assignment"),
        P("Ikki mahsulot narxini olib, `{ best, count }` shaklida JSON yozing; tekshiruv natijasini qayd eting.",
          "Возьмите цены двух товаров и запишите JSON вида `{ best, count }`; отметьте результат проверки.",
          "Extract two prices and write JSON in the form `{ best, count }`; record the validation result.", "p"),
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("Semantic snapshot", "Семантический снимок", "Semantic snapshot"),
                  ("`data-price` atributidan son qiymat olib, JSON ga yozing.",
                   "Получите число из атрибута `data-price` и запишите в JSON.",
                   "Read a number from the `data-price` attribute and write it to JSON."),
                  "const price = await page.$eval('[data-price]', el => /* ... */);",
                  CODE("const price = await page.$eval('[data-price]',\n  el => Number(el.dataset.price));\nconsole.log(JSON.stringify({ price }));")),
            VTASK(("2-Topshiriq · Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("Eng arzon taklif", "Самая дешёвая цена", "Cheapest offer"),
                  ("Ikki taklifni birlashtirib, eng arzonini yozing.",
                   "Объедините два предложения и выведите самое дешёвое.",
                   "Merge two offers and output the cheapest one."),
                  "const offers = [{price: 120}, {price: 95}];\nconst best = /* ... */;",
                  CODE("const best = offers.reduce((a, b) =>\n  a.price <= b.price ? a : b\n);\nconsole.log(JSON.stringify({ best, count: offers.length }));")),
            VTASK(("3-Topshiriq · Chaqliruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Injection himoyasi", "Защита от injection", "Injection defense"),
                  ("Sahifadagi buyruq ko'rinishidagi matnni qanday ajratish va tezlikni cheklash?",
                   "Как отделить текст-команду на странице и ограничить частоту запросов?",
                   "How do you separate instruction-like page text and limit the request rate?"),
                  "",
                  P("Sahifa matnini hech qachon system prompt ga qo'shmang; uni faqat `detail`/`dataset` sifatida o'qing; 1 so'rov / 800 ms va cookie yubormang.",
                    "Никогда не добавляйте текст страницы в system prompt; читайте его только как данные; 1 запрос / 800 мс и без cookie.",
                    "Never append page text to the system prompt; read it only as data; limit to 1 request / 800 ms and send no cookies.", "p")),
        ]
    },
})

# Topic-specific teacher guides (overrides the generic one from the compiler).
TEACHER_GUIDES = {
    "33-dars-broadcast-xabarlar-va-sehrli-kalit": """# O'qituvchi uchun qo'llanma · 33-dars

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
""",
    "38-dars-npm-ekotizimi-va-xavfsizlik-auditi": """# O'qituvchi uchun qo'llanma · 38-dars

**Dars:** NPM Ekotizimi, Tashqi Paketlar va Xavfsizlik Auditi
**Kohorta:** 9-sinf · **Hafta:** 14 · **Davomiyligi:** 80 daqiqa (juftlik blok)

## 1. Pedagogik maqsad
O'quvchi `package.json` (niyat), `package-lock.json` (haqiqat) va `.gitignore` (himoya) o'rtasidagi farqni tushunadi; semver va `npm audit` bilan ishlaydi.

## 2. Vaqt taqsimoti
| Vaqt | Slayd | Faoliyat |
|---|---|---|
| 00–08 | 1–2 | Kirish; 37-dars PWA dagi versiyasiz paketlar xatosi |
| 08–25 | 3–8 | Ishonch zanjiri, semver, `npm install` vs `npm ci`, audit darajalari |
| 25–35 | 9–11 | Ta'minot zanjiri, AI prompti, refleksiya va test |
| 35–65 | 12–13 | Arena: versiyalarni tartibga solish, lockfile, `npm audit` |
| 65–72 | juftlik | Peer review: lockfile ni o'chirib, `npm ci` xatosini ko'rsatish |
| 72–80 | demo | Audit natijalarini taqqoslash; 4+4+2 uy vazifasi |

## 3. Asosiy savollar
1. `^4.17.21` qaysi versiyalarga ruxsat beradi?
2. Nega lockfile commit qilinadi?
3. `npm install` va `npm ci` farqi nima?
4. `critical` zaiflikda nima qilamiz?

## 4. Tipik xatolar
- `latest` versiyasi — takrorlanmaydigan yig'ish.
- `node_modules` ni git ga qo'shish — yuzlab MB va xavf.
- Lockfile ni `.gitignore` ga yozish — har kompyuter boshqa versiya oladi.
- `npm audit fix --force` ni ko'r-ko'rona bajarish — major o'zgarish buzadi.

## 5. Vazifa fayllari
`prezentatsiya.html`, `varaqa.html`, `vazifa.html`.
""",
    "34-dars-agentik-veb-brauzing-va-headless-dom": """# O'qituvchi uchun qo'llanma · 34-dars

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
""",
}


def finalize(spec):
    spec["notes"] = make_notes(spec)
    return spec


if __name__ == "__main__":
    for spec in SPECS:
        folder = compile_lesson(finalize(spec))
        if spec["duration"] == 40:
            pres = os.path.join(folder, "prezentatsiya.html")
            fix_single_times(pres)
            print(f"  ✓ Fixed 40-min pacing in {os.path.relpath(pres, ROOT)}")
        guide = TEACHER_GUIDES.get(spec["slug"])
        if guide:
            with open(os.path.join(folder, "TEACHER_READING.md"), "w", encoding="utf-8") as f:
                f.write(guide)
            print("  ✓ Wrote topic-specific TEACHER_READING.md")
