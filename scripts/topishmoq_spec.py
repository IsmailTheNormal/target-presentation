# -*- coding: utf-8 -*-
"""Shared lesson spec: Topishmoq Xonasi (identical content for both cohorts)."""

import html


def e(s):
    return html.escape(str(s), quote=True)


def t(uz, ru, en):
    return {"uz": uz, "ru": ru, "en": en}


def box(tag, title, text, extra=""):
    return (
        f'<div class="box"><div class="tag" data-ru="{e(tag["ru"])}" data-en="{e(tag["en"])}">{e(tag["uz"])}</div>'
        f'<h3 data-ru="{e(title["ru"])}" data-en="{e(title["en"])}">{e(title["uz"])}</h3>'
        f'<p data-ru="{e(text["ru"])}" data-en="{e(text["en"])}">{e(text["uz"])}</p>{extra}</div>'
    )


def grid(*boxes):
    return '<div class="cards-grid">' + "".join(boxes) + "</div>"


def code(src):
    return f'<pre class="code-block" style="margin-top:14px;"><code>{e(src)}</code></pre>'


def ol(*items):
    lis = "".join(
        f'<li data-ru="{e(i["ru"])}" data-en="{e(i["en"])}">{e(i["uz"])}</li>' for i in items
    )
    return f'<ol style="margin-left:20px; line-height:1.8;">{lis}</ol>'


TITLE = t("Topishmoq Xonasi: Mantiqiy Qulflar va Inventar Tizimi",
          "Комната загадок: логические замки и система инвентаря",
          "Escape Room: Logic Locks and Inventory System")

LEDE = t("AI'ga aniq prompt berib, uch xonali, uch turli qulfli va hisobot chiqaradigan "
         "to'liq ishlaydigan topishmoq o'yinini qurasiz.",
         "С помощью точных промптов для ИИ вы создадите полностью рабочую игру-головоломку "
         "с тремя комнатами, тремя типами замков и экспортом отчёта.",
         "Using precise prompts for AI, you will build a fully working puzzle game with three "
         "rooms, three lock types, and report export.")

SLIDES = [
    {
        "phase": "Nazariya|Теория|Theory", "time": "10:00–13:00",
        "eyebrow": t("KONSEPT 1 · ASOS", "КОНЦЕПТ 1 · ОСНОВА", "CONCEPT 1 · FOUNDATION"),
        "title": t("Topishmoq xonasi nima?", "Что такое комната загадок?", "What is an escape room?"),
        "lede": t("Bu — ishara, shart va harakat ketma-ketligi bilan ochiladigan interaktiv tizim.",
                  "Это интерактивная система, открываемая последовательностью подсказок, условий и действий.",
                  "An interactive system unlocked through a sequence of clues, conditions, and actions."),
        "body": grid(
            box(t("XONA", "КОМНАТА", "ROOM"),
                t("Muammo maydoni", "Пространство задачи", "Problem space"),
                t("Har xona o'z holati, qulfi va isharalariga ega. Xonalar bir-biriga bog'lanadi.",
                  "У каждой комнаты своё состояние, замок и подсказки. Комнаты связаны между собой.",
                  "Each room has its own state, lock, and clues. Rooms are linked together.")),
            box(t("ISHARA", "ПОДСКАЗКА", "CLUE"),
                t("Ma'lumot manbasi", "Источник данных", "Data source"),
                t("Ishara qulfga kiritiladigan raqam, svich holati yoki buyum nomini beradi.",
                  "Подсказка даёт цифру, состояние переключателя или название предмета для замка.",
                  "A clue provides a digit, switch state, or item name for the lock.")),
            box(t("SHART", "УСЛОВИЕ", "CONDITION"),
                t("Bajariladigan qoida", "Выполняемое правило", "Rule to satisfy"),
                t("Faqat shart to'g'ri bajarilganda qulf ochiladi va keyingi xonaga yo'l ochadi.",
                  "Замок открывается только при правильном выполнении условия, открывая доступ к следующей комнате.",
                  "The lock opens only when the condition is satisfied, granting access to the next room."))
        )
    },
    {
        "phase": "Nazariya|Теория|Theory", "time": "13:00–16:00",
        "eyebrow": t("KONSEPT 2 · QULFLAR", "КОНЦЕПТ 2 · ЗАМКИ", "CONCEPT 2 · LOCKS"),
        "title": t("Uch turli qulf", "Три типа замков", "Three lock types"),
        "lede": t("Har bir qulf boshqa mantiq turi bilan ishlaydi — bu o'yinni qiziqarli qiladi.",
                  "Каждый замок работает по своей логике — это делает игру интересной.",
                  "Each lock works on different logic — this is what makes the game engaging."),
        "body": grid(
            box(t("1-QULF", "ЗАМОК 1", "LOCK 1"),
                t("Kod qulfi", "Кодовый замок", "Code lock"),
                t("To'rtta isharadan 4 ta raqam yig'iladi. Faqat to'g'ri ketma-ketlik ochadi.",
                  "Четыре подсказки дают 4 цифры. Открывает только верная последовательность.",
                  "Four clues reveal four digits. Only the correct sequence opens it.")),
            box(t("2-QULF", "ЗАМОК 2", "LOCK 2"),
                t("Mantiqiy qulf", "Логический замок", "Logic lock"),
                t("Uch svich: A && B && !C sharti bajarilishi kerak. Noto'g'ri kombinatsiya ochmaydi.",
                  "Три переключателя: должно выполниться условие A && B && !C. Неверная комбинация не открывает.",
                  "Three switches: condition A && B && !C must hold. A wrong combination stays locked.")),
            box(t("3-QULF", "ЗАМОК 3", "LOCK 3"),
                t("Kombinatsiya qulfi", "Замок-комбинация", "Combination lock"),
                t("Inventardan ikki buyum tanlanadi. Faqat to'g'ri juftlik birlashtiriladi.",
                  "Из инвентаря выбираются два предмета. Соединяется только верная пара.",
                  "Two items are selected from inventory. Only the correct pair combines."))
        )
    },
    {
        "phase": "Nazariya|Теория|Theory", "time": "16:00–19:00",
        "eyebrow": t("KONSEPT 3 · HOLAT", "КОНЦЕПТ 3 · СОСТОЯНИЕ", "CONCEPT 3 · STATE"),
        "title": t("Holat mashinasi", "Machine of states", "State machine"),
        "lede": t("O'yin holati aniq bosqichlar bilan o'zgaradi — bu xatoliklarning oldini oladi.",
                  "Состояние игры меняется по чётким этапам — это предотвращает ошибки.",
                  "Game state changes through clear stages — this prevents errors."),
        "body": grid(
            box(t("BOSQICH 1", "ЭТАП 1", "STAGE 1"),
                t("LOCKED", "LOCKED", "LOCKED"),
                t("Qulf yopiq. Ishara hali topilmagan, kiritish bloklangan.",
                  "Замок закрыт. Подсказка ещё не найдена, ввод заблокирован.",
                  "Lock is closed. No clue found yet, input is blocked.")),
            box(t("BOSQICH 2", "ЭТАП 2", "STAGE 2"),
                t("CLUE_FOUND", "CLUE_FOUND", "CLUE_FOUND"),
                t("Ishara topildi. Endi qulfga ma'lumot kiritish mumkin.",
                  "Подсказка найдена. Теперь можно вводить данные в замок.",
                  "Clue found. Data can now be entered into the lock.")),
            box(t("BOSQICH 3", "ЭТАП 3", "STAGE 3"),
                t("UNLOCKED", "UNLOCKED", "UNLOCKED"),
                t("Shart bajarildi. Qulf ochildi va keyingi xona faollashdi.",
                  "Условие выполнено. Замок открыт, следующая комната активна.",
                  "Condition satisfied. Lock opened and the next room is active."))
        ) + code("function openLock(room, clue) {\n"
                 "  if (room.state === 'LOCKED' && clue) {\n"
                 "    room.state = 'CLUE_FOUND';\n"
                 "  }\n"
                 "  if (room.state === 'CLUE_FOUND' && check(clue)) {\n"
                 "    room.state = 'UNLOCKED';\n"
                 "  }\n"
                 "  return room.state;\n"
                 "}")
    },
    {
        "phase": "Nazariya|Теория|Theory", "time": "19:00–22:00",
        "eyebrow": t("KONSEPT 4 · YORDAM", "КОНЦЕПТ 4 · ПОДСКАЗКА", "CONCEPT 4 · HINT"),
        "title": t("Ishara va yordam tizimi", "Clues and hint System", "Clues and hint system"),
        "lede": t("Yordam bepul emas: u vaqt va yakuniy ballga ta'sir qiladi.",
                  "Подсказка не бесплатна: она влияет на время и итоговый балл.",
                  "A hint is not free: it affects time and the final score."),
        "body": grid(
            box(t("ISHARA", "ПОДСКАЗКА", "CLUE"),
                t("Ob'ekt ichidagi ma'lumot", "Данные внутри объекта", "Data inside an object"),
                t("Kitob, soat, rasm yoki vazaga bosganingizda raqam yoki buyum ko'rsatiladi.",
                  "При нажатии на книгу, часы, картину или вазу появляется цифра или предмет.",
                  "Clicking a book, clock, painting, or vase reveals a digit or item.")),
            box(t("YORDAM", "ПОДСКАЗКА-ПОМОЩЬ", "HINT"),
                t("Jarimali ko'rsatma", "Подсказка со штрафом", "Penalized guidance"),
                t("Yordam tugmasi javobni ochadi, lekin 15 soniya vaqtni kamaytiradi.",
                  "Кнопка помощи раскрывает ответ, но уменьшает время на 15 секунд.",
                  "The hint button reveals the answer but subtracts 15 seconds."))
        ) + code("function useHint() {\n"
                 "  state.hintsUsed += 1;\n"
                 "  state.timeLeft = Math.max(0, state.timeLeft - 15);\n"
                 "  showHintFor(state.currentRoom);\n"
                 "}")
    },
    {
        "phase": "Nazariya|Теория|Theory", "time": "22:00–25:00",
        "eyebrow": t("KONSEPT 5 · MA'LUMOT", "КОНЦЕПТ 5 · ДАННЫЕ", "CONCEPT 5 · DATA"),
        "title": t("Inventar va JSON modeli", "Inventory and JSON model", "Inventory and JSON model"),
        "lede": t("Butun o'yin holati bitta obyektda saqlanadi — bu hisobot eksportini osonlashtiradi.",
                  "Всё состояние игры хранится в одном объекте — это упрощает экспорт отчёта.",
                  "The entire game state lives in one object — this simplifies report export."),
        "body": code("const state = {\n"
                     "  rooms: [\n"
                     "    { id: 1, type: 'code',   state: 'LOCKED', code: '' },\n"
                     "    { id: 2, type: 'logic',  state: 'LOCKED', switches: [false,false,false] },\n"
                     "    { id: 3, type: 'combo',  state: 'LOCKED', selected: [] }\n"
                     "  ],\n"
                     "  inventory: [],\n"
                     "  timeLeft: 300, hintsUsed: 0, mistakes: 0\n"
                     "};") + grid(
            box(t("MASSIV", "МАССИВ", "ARRAY"),
                t("rooms[]", "rooms[]", "rooms[]"),
                t("Xonalar tartibi va ularning holati. 0-indeksdan boshlanadi.",
                  "Порядок комнат и их состояние. Индексация с нуля.",
                  "Room order and their state. Zero-based indexing.")),
            box(t("OBYEKT", "ОБЪЕКТ", "OBJECT"),
                t("inventory{}", "inventory{}", "inventory{}"),
                t("Topilgan buyumlar va ularning soni. Takror qo'shish oldini oladi.",
                  "Найденные предметы и их количество. Защита от дублирования.",
                  "Found items and their counts. Prevents duplication."))
        )
    },
    {
        "phase": "Nazariya|Теория|Theory", "time": "25:00–28:00",
        "eyebrow": t("KONSEPT 6 · ALGORITM", "КОНЦЕПТ 6 · АЛГОРИТМ", "CONCEPT 6 · ALGORITHM"),
        "title": t("Qulfni tekshirish algoritmi", "Lock validation algorithm", "Lock validation algorithm"),
        "lede": t("Har bir qulf o'z tekshiruv funksiyasiga ega. Natija — yangi holat.",
                  "У каждого замка своя функция проверки. Результат — новое состояние.",
                  "Each lock has its own validation function. The result is a new state."),
        "body": code("function checkCode(input, expected) {\n"
                     "  return input === expected;   // '1234'\n"
                     "}\n\n"
                     "function checkLogic(a, b, c) {\n"
                     "  return a && b && !c;         // A && B && !C\n"
                     "}\n\n"
                     "function checkCombo(items) {\n"
                     "  return items.includes('key') && items.includes('battery');\n"
                     "}") + grid(
            box(t("QADAM 1", "ШАГ 1", "STEP 1"),
                t("Kiritishni olish", "Получить ввод", "Read input"),
                t("Foydalanuvchi kod, svich yoki buyum tanlaydi.",
                  "Пользователь выбирает код, переключатель или предмет.",
                  "The user selects a code, switch, or item.")),
            box(t("QADAM 2", "ШАГ 2", "STEP 2"),
                t("Shartni tekshirish", "Проверить условие", "Validate condition"),
                t("Funksiya true yoki false qaytaradi. Xato bo'lsa mistakes++.",
                  "Функция возвращает true или false. При ошибке mistakes++.",
                  "Function returns true or false. On error mistakes++.")),
            box(t("QADAM 3", "ШАГ 3", "STEP 3"),
                t("Holatni yangilash", "Обновить состояние", "Update state"),
                t("To'g'ri bo'lsa UNLOCKED, aks holda LOCKED qolib xabar ko'rsatiladi.",
                  "При успехе UNLOCKED, иначе остаётся LOCKED и показывается сообщение.",
                  "Success sets UNLOCKED; otherwise stays LOCKED with a message."))
        )
    },
    {
        "phase": "Xavfsizlik|Безопасность|Safety", "time": "28:00–31:00",
        "eyebrow": t("KONSEPT 7 · CHEGARA", "КОНЦЕПТ 7 · ГРАНИЦЫ", "CONCEPT 7 · EDGE CASES"),
        "title": t("Chegaralar va xatolik himoyasi", "Bounds and error guards", "Bounds and error guards"),
        "lede": t("Yaxshi o'yin har qanday noto'g'ri kiritishga chidamli bo'lishi kerak.",
                  "Хорошая игра должна выдерживать любой неверный ввод.",
                  "A good game must withstand any invalid input."),
        "body": grid(
            box(t("TEKSHIRUV", "ПРОВЕРКА", "GUARD"),
                t("0-indeks xatosi", "Ошибка нулевого индекса", "Zero-index error"),
                t("rooms[3] mavjud emas — 3 ta xona uchun oxirgi indeks 2.",
                  "rooms[3] не существует — для 3 комнат последний индекс равен 2.",
                  "rooms[3] does not exist — for 3 rooms the last index is 2.")),
            box(t("LIMIT", "ЛИМИТ", "LIMIT"),
                t("Yordam va urinish chegarasi", "Лимит подсказок и попыток", "Hint and attempt limit"),
                t("Yordam 3 martadan oshmasin, urinishlar soni hisoblanadi.",
                  "Подсказок не более трёх, количество попыток учитывается.",
                  "Hints are capped at three; attempts are counted.")),
            box(t("HOLAT", "СОСТОЯНИЕ", "STATE"),
                t("Vaqt tugashi", "Истечение времени", "Time expiration"),
                t("Vaqt 0 ga yetganda o'yin tugaydi va natija saqlanadi.",
                  "При нулевом времени игра завершается и результат сохраняется.",
                  "When time reaches zero the game ends and the result is saved."))
        ) + code("if (index < 0 || index >= state.rooms.length) return;\n"
                 "if (state.hintsUsed >= 3) return;\n"
                 "if (state.timeLeft <= 0) finishGame();")
    },
    {
        "phase": "Refleksiya|Рефлексия|Reflection", "time": "31:00–36:00",
        "eyebrow": t("YO'L XARITASI · TAYYORLIK", "КАРТА УРОКА · ПОДГОТОВКА", "ROADMAP · PREPARATION"),
        "title": t("Dars yo'l xaritasi", "Lesson roadmap", "Lesson roadmap"),
        "lede": t("Bugungi nazariyani amaliyotga qanday o'tkazamiz?",
                  "Как мы применим сегодняшнюю теорию на практике?",
                  "How do we apply today's theory in practice?"),
        "body": '<div class="box"><h3>' + "" + "</h3>" + ol(
            t("Ishara va qulf turlarini takrorlash (2 min).", "Повторить подсказки и типы замков (2 мин).", "Review clues and lock types (2 min)."),
            t("Studioni ochib, 1-xonadagi kod qulfini yechish (8 min).", "Открыть студию и решить кодовый замок комнаты 1 (8 мин).", "Open the studio and solve room 1's code lock (8 min)."),
            t("2-xonada mantiqiy qulfni ochish (7 min).", "Открыть логический замок комнаты 2 (7 мин).", "Open room 2's logic lock (7 min)."),
            t("3-xonada kombinatsiya qulfini ochish (7 min).", "Открыть замок-комбинацию комнаты 3 (7 мин).", "Open room 3's combination lock (7 min)."),
            t("Hisobot eksporti va juftlikda tekshirish (6 min).", "Экспорт отчёта и проверка в парах (6 мин).", "Export report and peer review (6 min).")
        ) + "</div>"
    },
    {
        "phase": "Amaliyot|Практика|Hands-on", "time": "36:00–40:00",
        "eyebrow": t("AMALIYOT · PROMPT", "ПРАКТИКА · ПРОМПТ", "PRACTICE · PROMPT"),
        "title": t("Loyihani qurish bosqichlari", "Project build stages", "Project build stages"),
        "lede": t("Vibecoding: avval reja, keyin prompt, so'ngra tekshiruv.",
                  "Вайбкодинг: сначала план, затем промпт, потом проверка.",
                  "Vibecoding: plan first, then prompt, then verify."),
        "body": grid(
            box(t("1-BOSQICH", "ЭТАП 1", "STAGE 1"),
                t("Prompt yozish", "Написать промпт", "Write the prompt"),
                t("AI'ga 3 xona, 3 qulf, taymer va hisobot talablarini aniq yozib bering.",
                  "Четко опишите ИИ три комнаты, три замка, таймер и требования к отчёту.",
                  "Give AI a precise brief: three rooms, three locks, timer, and report requirements.")),
            box(t("2-BOSQICH", "ЭТАП 2", "STAGE 2"),
                t("Kodni tekshirish", "Проверить код", "Inspect the code"),
                t("Har bir qulfning shartini, holat o'zgarishini va indekslarni tekshiring.",
                  "Проверьте условие каждого замка, смену состояния и индексы.",
                  "Check each lock's condition, state transitions, and indices.")),
            box(t("3-BOSQICH", "ЭТАП 3", "STAGE 3"),
                t("Sinov va topshirish", "Тест и сдача", "Test and submit"),
                t("Barcha xonalarni ochib, JSON hisobotni eksport qiling.",
                  "Откройте все комнаты и экспортируйте JSON-отчёт.",
                  "Open all rooms and export the JSON report."))
        )
    }
]

QUIZ = {
    "question": t("Qaysi shart 2-xonadagi mantiqiy qulfni to'g'ri ochadi?",
                  "Какое условие правильно открывает логический замок комнаты 2?",
                  "Which condition correctly opens room 2's logic lock?"),
    "options": [
        t("A && B && !C", "A && B && !C", "A && B && !C"),
        {"uz": "A || B || C", "ru": "A || B || C", "en": "A || B || C", "correct": False},
        {"uz": "A && B && C", "ru": "A && B && C", "en": "A && B && C", "correct": False},
    ],
    "reveal": t("To'g'ri javob: A && B && !C. Birinchi ikki svich yoqilgan, uchinchisi o'chirilgan bo'lishi kerak.",
                "Правильный ответ: A && B && !C. Первые два переключателя включены, третий выключен.",
                "Correct answer: A && B && !C. The first two switches are on, the third is off.")
}
QUIZ["options"][0] = {"uz": "A && B && !C", "ru": "A && B && !C", "en": "A && B && !C", "correct": True}

PRACTICE = {
    "title": t("Katta Amaliy Arena: Uch Xonani Ochish", "Практическая арена: открыть три комнаты", "Hands-on Arena: Open Three Rooms"),
    "time_min": 25,
    "task": t("Studioda uch qulfni ham oching, hisobotni eksport qiling va juftlikda natijani tekshiring.",
              "Откройте все три замка в студии, экспортируйте отчёт и проверьте результат в паре.",
              "Open all three locks in the studio, export the report, and review results with a partner."),
    "steps": [
        t("1-xona: to'rtta isharadan kodni yig'ib, 1234 ni kiriting.", "Комната 1: соберите код из четырёх подсказок и введите 1234.", "Room 1: gather the code from four clues and enter 1234."),
        t("2-xona: A va B ni yoqing, C ni o'chiring.", "Комната 2: включите A и B, выключите C.", "Room 2: turn A and B on, leave C off."),
        t("3-xona: inventardan 'key' va 'battery' ni tanlang.", "Комната 3: выберите 'key' и 'battery' в инвентаре.", "Room 3: select 'key' and 'battery' from inventory."),
        t("Hisobotni topishmoq_hisoboti.json sifatida yuklab oling.", "Скачайте отчёт как topishmoq_hisoboti.json.", "Download the report as topishmoq_hisoboti.json."),
        t("Juftingiz bilan ballarni solishtiring (10 ballik mezon).", "Сравните баллы с напарником (10-балльный критерий).", "Compare scores with your partner (10-point rubric).")
    ],
    "app_url": "studio/index.html",
    "app_label": t("Topishmoq Xonasini Ochish →", "Открыть комнату загадок →", "Open Escape Room →")
}

HOMEWORK = {
    "tier1": t("1-Daraja (Baza, 4 ball): Uch xonaning holat mashinasini va qulf turlarini xatolarsiz takrorlash.",
               "1-й уровень (База, 4 балла): безошибочно воспроизвести машину состояний и типы замков.",
               "Tier 1 (Base, 4 pts): Accurately reproduce the state machine and lock types."),
    "tier2": t("2-Daraja (Amaliy Muhandislik, 4 ball): 4-xona qo'shing — yangi ishara yoki qulf turi bilan.",
               "2-й уровень (Инженерия, 4 балла): добавьте 4-ю комнату с новой подсказкой или типом замка.",
               "Tier 2 (Engineering, 4 pts): Add a fourth room with a new clue or lock type."),
    "tier3": t("3-Daraja (Qiyin Masala, 2 ball): Chekka holatlar — noto'g'ri kod, takror urinish, yordam limiti va hisobot eksporti.",
               "3-й уровень (Сложная задача, 2 балла): граничные случаи — неверный код, повторные попытки, лимит подсказок и экспорт отчёта.",
               "Tier 3 (Challenge, 2 pts): Edge cases — wrong code, repeated attempts, hint limit, and report export.")
}

MISSION = t("Uch xonadagi qulflarni ochib, natijani JSON hisoboti sifatida eksport qilish.",
            "Открыть замки в трёх комнатах и экспортировать результат как JSON-отчёт.",
            "Unlock the locks in three rooms and export the result as a JSON report.")

VARAQA = {
    "sec1_title": t("Holat Mashinasi va Qulf Turlari", "Машина состояний и типы замков", "State Machine and Lock Types"),
    "sec1_html": grid(
        box(t("QULF 1", "ЗАМОК 1", "LOCK 1"),
            t("Kod qulfi", "Кодовый замок", "Code lock"),
            t("Isharalar: kitob=1, soat=2, rasm=3, vaza=4. Kod: 1234.", "Подсказки: книга=1, часы=2, картина=3, ваза=4. Код: 1234.", "Clues: book=1, clock=2, painting=3, vase=4. Code: 1234.")),
        box(t("QULF 2", "ЗАМОК 2", "LOCK 2"),
            t("Mantiqiy qulf", "Логический замок", "Logic lock"),
            t("Shart: A && B && !C. Uchinchi svich o'chirilgan bo'lishi shart.", "Условие: A && B && !C. Третий переключатель должен быть выключен.", "Condition: A && B && !C. The third switch must be off."))
    ),
    "sec2_title": t("Kod Tahlili: Xatoni Toping", "Анализ кода: найдите ошибку", "Code Analysis: Find the Bug"),
    "sec2_html": '<div class="code-snippet">// ❌ Xatoni toping va to\'g\'rilang:\n'
                 'function checkLogic(a, b, c) {\n'
                 '  return a && b && c; // uchinchi svich noto\'g\'ri\n'
                 '}</div>\n'
                 '<div class="write-line"></div><div class="write-line"></div>',
    "sec3_title": t("Amaliy Laboratoriya Topshirig'i", "Практическое задание", "Hands-on Lab Assignment"),
    "sec3_html": '<div class="box"><p data-ru="Uch xonani oching, hisobot eksport qiling va natijani yozing:" '
                 'data-en="Open all three rooms, export the report, and record the result:">'
                 'Uch xonani oching, hisobot eksport qiling va natijani yozing:</p>'
                 '<div class="write-line"></div><div class="write-line"></div><div class="write-line"></div></div>'
}

VAZIFA = {
    "tasks": [
        {
            "badge": t("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"),
            "score": t("4 BALL", "4 балла", "4 points"),
            "title": t("Holat mashinasi", "Машина состояний", "State machine"),
            "desc": t("Uch holat va ular o'rtasidagi o'tishlarni yozing.",
                      "Запишите три состояния и переходы между ними.",
                      "Write three states and the transitions between them."),
            "starter_code": "const states = ['LOCKED', ?, ?];",
            "solution_html": '<pre><code>const states = ["LOCKED", "CLUE_FOUND", "UNLOCKED"];\n'
                             '// LOCKED -> CLUE_FOUND (ishara topildi)\n'
                             '// CLUE_FOUND -> UNLOCKED (shart bajarildi)</code></pre>'
        },
        {
            "badge": t("2-Topshiriq · Kod", "Задание 2 · Код", "Task 2 · Code"),
            "score": t("2 BALL", "2 балла", "2 points"),
            "title": t("Kod qulfi validatori", "Валидатор кодового замка", "Code lock validator"),
            "desc": t("Faqat to'g'ri kod uchun true qaytaruvchi funksiya yozing.",
                      "Напишите функцию, возвращающую true только для верного кода.",
                      "Write a function that returns true only for the correct code."),
            "starter_code": "function checkCode(input, expected) {\n  // kodingiz\n}",
            "solution_html": '<pre><code>function checkCode(input, expected) {\n'
                             '  return input === expected;\n'
                             '}\ncheckCode("1234", "1234"); // true</code></pre>'
        },
        {
            "badge": t("3-Topshiriq · Mantiq", "Задание 3 · Логика", "Task 3 · Logic"),
            "score": t("2 BALL", "2 балла", "2 points"),
            "title": t("Mantiqiy qulf sharti", "Условие логического замка", "Logic lock condition"),
            "desc": t("A va B yoqilgan, C o'chirilgan bo'lsa ochiladigan shartni yozing.",
                      "Запишите условие, открывающее замок при включённых A и B и выключенном C.",
                      "Write the condition that opens when A and B are on and C is off."),
            "starter_code": "function checkLogic(a, b, c) {\n  // kodingiz\n}",
            "solution_html": '<pre><code>function checkLogic(a, b, c) {\n'
                             '  return a && b && !c;\n'
                             '}</code></pre>'
        },
        {
            "badge": t("4-Topshiriq · Hisobot", "Задание 4 · Отчёт", "Task 4 · Report"),
            "score": t("2 BALL", "2 балла", "2 points"),
            "title": t("Hisobot tuzilmasi", "Структура отчёта", "Report structure"),
            "desc": t("JSON hisobotda qaysi maydonlar bo'lishi kerakligini yozing.",
                      "Запишите, какие поля должны быть в JSON-отчёте.",
                      "List which fields the JSON report must contain."),
            "starter_code": 'const report = { rooms: [], timeLeft: 0, ... };',
            "solution_html": '<pre><code>const report = {\n'
                             '  rooms: [1, 2, 3],\n'
                             '  timeLeft: 240,\n'
                             '  hintsUsed: 1,\n'
                             '  mistakes: 2,\n'
                             '  score: 9\n'
                             '};</code></pre>'
        }
    ]
}

NOTES = [
    {"title": t("Kirish va titul", "Введение", "Intro"), "say": t("Dars maqsadini va yakuniy mahsulotni e'lon qiling.", "Объявите цель урока и итоговый продукт.", "State the goal and final deliverable."), "do": t("Studioni qisqa ko'rsating.", "Кратко покажите студию.", "Briefly demo the studio.")},
    {"title": t("HW tahlili", "Разбор Д/З", "HW review"), "say": t("Noto'g'ri shart va indeks xatosini tahlil qiling.", "Разберите неверное условие и ошибку индекса.", "Review the wrong condition and index error."), "do": t("Golden solution kodini doskada yozing.", "Запишите эталонное решение на доске.", "Write the golden solution on the board.")},
    {"title": t("Topishmoq xonasi", "Комната загадок", "Escape room"), "say": t("Xona, ishara va shart tushunchalarini bog'lang.", "Свяжите понятия комнаты, подсказки и условия.", "Link room, clue, and condition."), "do": t("Misol bilan tushuntiring.", "Объясните на примере.", "Explain with an example.")},
    {"title": t("Uch qulf", "Три замка", "Three locks"), "say": t("Har qulfning mantiqini alohida tushuntiring.", "Объясните логику каждого замка отдельно.", "Explain each lock's logic separately."), "do": t("Taqqoslash jadvali tuzing.", "Составьте таблицу сравнения.", "Build a comparison table.")},
    {"title": t("Holat mashinasi", "Машина состояний", "State machine"), "say": t("LOCKED → CLUE_FOUND → UNLOCKED zanjirini ko'rsating.", "Покажите цепочку LOCKED → CLUE_FOUND → UNLOCKED.", "Show the LOCKED → CLUE_FOUND → UNLOCKED chain."), "do": t("Kodni qadamma-qadam o'qing.", "Прочитайте код по шагам.", "Read the code step by step.")},
    {"title": t("Yordam tizimi", "Система подсказок", "Hint system"), "say": t("Yordamning vaqt va ballga ta'sirini tushuntiring.", "Объясните влияние подсказки на время и балл.", "Explain the hint's effect on time and score."), "do": t("Jarima hisobini ko'rsating.", "Покажите расчёт штрафа.", "Show the penalty calculation.")},
    {"title": t("JSON modeli", "JSON-модель", "JSON model"), "say": t("rooms[] va inventory{} tuzilmasini tushuntiring.", "Объясните структуру rooms[] и inventory{}.", "Explain rooms[] and inventory{} structures."), "do": t("Ekranda obyektni ko'rsating.", "Покажите объект на экране.", "Display the object on screen.")},
    {"title": t("Tekshirish algoritmi", "Алгоритм проверки", "Validation algorithm"), "say": t("Uch tekshiruv funksiyasini solishtiring.", "Сравните три функции проверки.", "Compare the three validation functions."), "do": t("Har biriga misol keltiring.", "Приведите пример для каждой.", "Give an example for each.")},
    {"title": t("Chegara holatlari", "Граничные случаи", "Edge cases"), "say": t("0-indeks va yordam limiti xatosini ko'rsating.", "Покажите ошибку нулевого индекса и лимит подсказок.", "Show the zero-index and hint-limit errors."), "do": t("Himoya kodini yozing.", "Напишите защитный код.", "Write the guard code.")},
    {"title": t("Yo'l xaritasi", "Карта урока", "Roadmap"), "say": t("Nazariyadan amaliyotga o'tishni tushuntiring.", "Объясните переход от теории к практике.", "Explain the move from theory to practice."), "do": t("Bosqichlarni sanab bering.", "Перечислите этапы.", "List the stages.")},
    {"title": t("Qurish bosqichlari", "Этапы сборки", "Build stages"), "say": t("Prompt → tekshiruv → sinov zanjirini tushuntiring.", "Объясните цепочку промпт → проверка → тест.", "Explain the prompt → inspect → test chain."), "do": t("Yaxshi prompt namunasini ko'rsating.", "Покажите пример хорошего промпта.", "Show a good prompt example.")},
    {"title": t("Bilim testi", "Тест знаний", "Knowledge quiz"), "say": t("A && B && !C javobini birgalikda tahlil qiling.", "Разберите ответ A && B && !C вместе.", "Analyze the A && B && !C answer together."), "do": t("Fix tugmasini bosing.", "Нажмите кнопку Fix.", "Press the Fix button.")},
    {"title": t("Amaliy arena", "Практическая арена", "Hands-on arena"), "say": t("Taymerni ishga tushiring va 25 daqiqa berin.", "Запустите таймер и дайте 25 минут.", "Start the timer and give 25 minutes."), "do": t("Studioda 3 xonani oching.", "Откройте три комнаты в студии.", "Open all three rooms in the studio.")},
    {"title": t("Uy vazifasi", "Домашнее задание", "Homework"), "say": t("3 darajali rubrikani tushuntiring.", "Объясните трёхуровневый критерий.", "Explain the three-tier rubric."), "do": t("vazifa.html ni ko'rsating.", "Покажите vazifa.html.", "Show vazifa.html.")}
]


def make_spec(cohort, lesson_no, slug):
    return {
        "cohort": cohort,
        "week": 15,
        "lesson_no": lesson_no,
        "slug": slug,
        "title": TITLE,
        "lede": LEDE,
        "duration": 80,
        "hw_review": {
            "pitfall": {
                "title": t("Noto'g'ri shart va indeks xatosi", "Неверное условие и ошибка индекса", "Wrong condition and index error"),
                "desc": t("O'tgan darsda `&&` o'rniga `||` ishlatilgan va rooms[3] chaqirilgan — natija noto'g'ri.",
                          "На прошлом уроке использовали `||` вместо `&&` и вызвали rooms[3] — результат неверный.",
                          "Last lesson used `||` instead of `&&` and called rooms[3] — the result was wrong."),
                "code": "if (a || b || c) { open(rooms[3]); } // ❌ 3 ta xona: 0,1,2"
            },
            "solution": {
                "title": t("To'g'ri shart va himoyalangan indeks", "Верное условие и защищённый индекс", "Correct condition and guarded index"),
                "desc": t("Mantiq `&&` bilan, indeks esa chegaralar bilan tekshiriladi.",
                          "Логика использует `&&`, а индекс проверяется по границам.",
                          "Logic uses `&&`, and the index is checked against bounds."),
                "code": "if (a && b && !c && idx < rooms.length) open(rooms[idx]); // ✅"
            },
            "blitz": t("3 ta xona bo'lsa, oxirgi massiv indeksi necha? (Javob: 2)",
                       "Если 3 комнаты, каков последний индекс массива? (Ответ: 2)",
                       "With 3 rooms, what is the last array index? (Answer: 2)"),
            "bridge": t("Bugungi qulflar ham shart va indeks bilan ishlaydi — xatoliklar aynan shu yerda yuzaga keladi.",
                        "Замки сегодня тоже работают с условиями и индексами — ошибки возникают именно здесь.",
                        "Today's locks also rely on conditions and indices — this is where errors occur.")
        },
        "slides": SLIDES,
        "quiz": QUIZ,
        "practice": PRACTICE,
        "homework": HOMEWORK,
        "mission": MISSION,
        "varaqa": VARAQA,
        "vazifa": VAZIFA,
        "notes": NOTES
    }


LESSON_SPEC = make_spec("5-6-sinf", 35, "35-dars-topishmoq-xonasi-mantiqiy-qulflar")
