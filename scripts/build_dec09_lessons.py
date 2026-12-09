#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""9-dekabr 2026 (Chorshanba) · Bugungi 3 kohorta JUFTLIK darslari (80 min).

5–6-sinf:  34-dars — O'zgaruvchilar sehri: tangalar, jonlar (HP) va taymer
7–8-sinf:  39-dars — Aqlli dushman va Pathfinding: BFS / A* labirint dvigateli
10–11-sinf: 35-dars — Multi-Agent tizimlari: Supervisor va Worker naqshlari

Kompilyer: scripts/build_lesson.py (universal lesson compiler).
"""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from build_lesson import compile_lesson  # noqa: E402
from build_dec08_lessons import (  # noqa: E402
    tri, e, P, CODE, UL, BOX, GRID, S, N, VTASK, VARAQA, DO_S, make_notes,
)


SPECS = []

# ==============================================================================
# 1. 5–6-SINF · 34-DARS (80 MIN) · O'ZGARUVCHILAR: TANGA, HP, TAYMER
# ==============================================================================
SPECS.append({
    "cohort": "5-6-sinf", "week": 14, "lesson_no": 34, "duration": 80,
    "slug": "34-dars-ozgaruvchilar-sehri-tanga-hp-va-taymer",
    "title": tri(
        "O'zgaruvchilar Sehri: Tangalar, Jonlar (HP) va Taymer",
        "Магия переменных: монеты, жизни (HP) и таймер",
        "The Magic of Variables: Coins, Health (HP) and a Timer"
    ),
    "lede": tri(
        "O'zgaruvchi — bu nomli quti: u sonni eslab turadi. Tanga qo'shadi, tikan ayiradi, taymer esa oxirigacha sanaydi.",
        "Переменная — это именованная коробка: она помнит число. Монета прибавляет, шипа отнимает, таймер считает до конца.",
        "A variable is a named box that remembers a number. Coins add, spikes subtract, and the timer counts down."
    ),
    "mission": tri(
        "Tanga yig'ganda hisob oshadigan, tikan teganda HP kamayadigan va vaqt tugaganda o'yin tugaydigan mini-o'yin qurish.",
        "Собрать мини-игру: монеты увеличивают счёт, шипы уменьшают HP, а по окончании времени игра завершается.",
        "Build a mini-game: coins raise the score, spikes reduce HP, and the game ends when time runs out."
    ),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: hisob har kadrda qaytadan 0 bo'ladi", "Ошибка: счёт каждый кадр снова равен 0",
                         "Pitfall: the score resets to 0 every frame"),
            "desc": tri(
                "33-darsdagi sehrli eshikda hisobni halqa ichida `let score = 0` deb yozgandik. Har kadrda quti qaytadan yaratilib, natija yo'qoladi.",
                "В уроке 33 мы писали `let score = 0` внутри цикла. Каждый кадр коробка создавалась заново и результат терялся.",
                "In Lesson 33 we wrote `let score = 0` inside the loop. Every frame recreated the box and lost the result."
            ),
            "code": "// ❌ Xato: quti halqa ichida\nfunction tick() {\n  let score = 0;      // har kadrda 0\n  score += 1;\n  draw(score);\n}\n// natija: doim 1"
        },
        "solution": {
            "title": tri("Oltin yechim: quti tashqarida, o'zgarish ichida", "Золотой стандарт: коробка снаружи, изменение внутри",
                         "Golden standard: declare outside, mutate inside"),
            "desc": tri(
                "O'zgaruvchi halqadan tashqarida bir marta yaratiladi. Halqa ichida esa faqat qiymat o'zgartiriladi — shunda hisob saqlanadi.",
                "Переменная создаётся один раз вне цикла. Внутри цикла меняется только значение — тогда счёт сохраняется.",
                "The variable is created once outside the loop. Inside, only its value changes — so the score survives."
            ),
            "code": "// ✅ To'g'ri\nlet score = 0;        // bir marta\nfunction tick() {\n  score += 1;         // faqat o'zgarish\n  draw(score);\n}\n// natija: 1, 2, 3, 4..."
        },
        "blitz": tri(
            "Savol: qaysi qator hisobni saqlaydi — `let score = 0` halqa ichidami yoki tashqarisidami? Javob: tashqarisida.",
            "Вопрос: где объявить счёт, чтобы он сохранялся — внутри цикла или снаружи? Ответ: снаружи.",
            "Quick check: where should the score be declared to survive? Answer: outside the loop."
        ),
        "bridge": tri(
            "O'tgan darsda eshik xabarni eslab qoldi. Bugun esa qahramonning o'z holatini — tanga, jon va vaqtni eslab qolishni o'rganamiz.",
            "На прошлом уроке дверь запомнила сообщение. Сегодня герой запоминает своё состояние: монеты, жизни и время.",
            "Last lesson the door remembered a message. Today the character remembers its own state: coins, health and time."
        )
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–13:00",
          ("1-MODUL · ESIZ QUTI", "МОДУЛЬ 1 · НЕПОМНЯЩАЯ КОРОБКА", "MODULE 1 · FORGETFUL BOX"),
          ("Nega tanga yig'ib ham hisob 1 dan oshmaydi?", "Почему счёт не растёт выше 1, хотя монеты собираются?",
           "Why does the score never pass 1 even though coins are collected?"),
          ("Agar quti har kadrda qaytadan yaratilsa, u oldingi sonni unutadi. O'yin esa eslashga muhtoj.",
           "Если коробка создаётся заново каждый кадр, она забывает прежнее число. А игра должна помнить.",
           "If the box is recreated every frame it forgets the previous number — but a game must remember."),
          GRID(3, [
              BOX(("Xato 1", "Ошибка 1", "Bug 1"), ("Quti ichda", "Коробка внутри", "Box inside"),
                  P("`let score = 0` halqa ichida turadi — har kadr yangi quti.",
                    "`let score = 0` внутри цикла — каждый кадр новая коробка.",
                    "`let score = 0` sits inside the loop — a new box every frame.", "p")),
              BOX(("Xato 2", "Ошибка 2", "Bug 2"), ("Natija yo'q", "Результат теряется", "Result lost"),
                  P("Tanga olganda +1 qo'shiladi, lekin keyingi kadr yana 0 dan boshlanadi.",
                    "Монета даёт +1, но следующий кадр снова начинается с 0.",
                    "A coin adds +1, but the next frame starts from 0 again.", "p")),
              BOX(("Xato 3", "Ошибка 3", "Bug 3"), ("G'alaba yo'q", "Нет победы", "No victory"),
                  P("Hisob oshmagani uchun 'Yutdingiz' ekrani hech ochilmaydi.",
                    "Счёт не растёт — и экран «Победа» никогда не открывается.",
                    "The score never grows, so the victory screen never appears.", "p")),
          ])),
        S("Konsept|Концепт|Concept", "13:00–16:00",
          ("2-MODUL · NOM QUTI", "МОДУЛЬ 2 · ИМЕНОВАННАЯ КОРОБКА", "MODULE 2 · NAMED BOX"),
          ("O'zgaruvchi — nom yozilgan quti", "Переменная — коробка с названием",
           "A variable is a box with a label"),
          ("Qutining nomi `coins`, ichidagi son esa 5. Biz nom orqali sonni topamiz, o'zgartiramiz va o'qib ko'rsatamiz.",
           "У коробки имя `coins`, а внутри число 5. По имени мы находим число, меняем его и показываем.",
           "The box is named `coins` and holds 5. We use the name to find, change and display the number."),
          GRID(3, [
              BOX(("Quti 1", "Коробка 1", "Box 1"), ("Tangalar", "Монеты", "Coins"),
                  CODE("let coins = 0;\ncoins = coins + 1;\n// 0 → 1 → 2 → 3")),
              BOX(("Quti 2", "Коробка 2", "Box 2"), ("Jonlar (HP)", "Жизни (HP)", "Health (HP)"),
                  CODE("let hp = 3;\nhp = hp - 1;\n// 3 → 2 → 1 → 0")),
              BOX(("Quti 3", "Коробка 3", "Box 3"), ("Vaqt", "Время", "Time"),
                  CODE("let timeLeft = 60;\ntimeLeft -= 1;\n// 60 → 59 → 58...")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "16:00–19:00",
          ("3-MODUL · QOSHISH VA AYIRISH", "МОДУЛЬ 3 · ПРИБАВЛЕНИЕ И ВЫЧИТАНИЕ", "MODULE 3 · ADD & SUBTRACT"),
          ("Tanga qo'shadi, tikan ayiradi, taymer kamaytiradi", "Монета прибавляет, шипа отнимает, таймер уменьшает",
           "Coins add, spikes subtract, the timer decreases"),
          ("`+= 1` va `-= 1` — uzoq yozuvning qisqa shakli. Har bir harakat bitta qutining sonini o'zgartiradi.",
           "`+= 1` и `-= 1` — короткая форма длинной записи. Каждое действие меняет число в одной коробке.",
           "`+= 1` and `-= 1` are shorthand. Each action changes the number in exactly one box."),
          GRID(3, [
              BOX(("Tanga", "Монета", "Coin"), ("Ochko oshadi", "Счёт растёт", "Score rises"),
                  CODE("if (hitCoin) {\n  coins += 10;\n  hp = hp + 0;  // o'zgarmaydi\n}")),
              BOX(("Tikan", "Шипа", "Spike"), ("Jon kamayadi", "Жизни падают", "Health drops"),
                  CODE("if (hitSpike) {\n  hp -= 1;\n  coins = coins; // o'zgarmaydi\n}")),
              BOX(("Taymer", "Таймер", "Timer"), ("Vaqt tugaydi", "Время идёт", "Time runs out"),
                  CODE("setInterval(() => {\n  timeLeft -= 1;\n}, 1000);")),
          ])),
        S("Arxitektura|Архитектура|Architecture", "19:00–22:00",
          ("4-MODUL · STATE OBYEKTI", "МОДУЛЬ 4 · ОБЪЕКТ СОСТОЯНИЯ", "MODULE 4 · STATE OBJECT"),
          ("Uchta qutini bitta holat obyektiga yig'amiz", "Три коробки собираем в один объект состояния",
           "We group the three boxes into one state object"),
          ("`game.coins`, `game.hp`, `game.timeLeft` — bitta joyda. Bu katta o'yinlarning asosi: holatni bir joyda saqlash.",
           "`game.coins`, `game.hp`, `game.timeLeft` — в одном месте. Это основа больших игр: состояние хранится централизованно.",
           "`game.coins`, `game.hp`, `game.timeLeft` — one place. Big games keep state in a single object."),
          CODE("const game = {\n  coins: 0,\n  hp: 3,\n  timeLeft: 60,\n  over: false\n};\n\nfunction collectCoin() { game.coins += 10; }\nfunction hitSpike()     { game.hp -= 1; }")),
        S("Xavfsizlik|Безопасность|Safety", "22:00–25:00",
          ("5-MODUL · CHEGARALAR", "МОДУЛЬ 5 · ГРАНИЦЫ", "MODULE 5 · BOUNDS"),
          ("Jon 0 dan pastga tushmasin, vaqt manfiy bo'lmasin", "Жизни не уходят ниже 0, время не становится отрицательным",
           "Health must never go below 0 and time must never go negative"),
          ("Chegarasiz o'zgaruvchi xato beradi: -2 jon yoki -5 soniya. Buning oldini `Math.max` bilan olamiz.",
           "Без границ переменная даёт ошибку: -2 жизни или -5 секунд. Защита — `Math.max`.",
           "Unbounded variables produce bugs: -2 health or -5 seconds. Guard them with `Math.max`."),
          GRID(3, [
              BOX(("Qoida 1", "Правило 1", "Rule 1"), ("HP past chegara", "Нижняя граница HP", "HP floor"),
                  CODE("game.hp = Math.max(0, game.hp - 1);")),
              BOX(("Qoida 2", "Правило 2", "Rule 2"), ("Vaqt chegarasi", "Граница времени", "Time floor"),
                  CODE("game.timeLeft = Math.max(0, timeLeft - 1);")),
              BOX(("Qoida 3", "Правило 3", "Rule 3"), ("Tugash sharti", "Условие конца", "End condition"),
                  CODE("if (game.hp === 0 ||\n    game.timeLeft === 0)\n  game.over = true;")),
          ])),
        S("Amaliyot|Практика|Practice", "25:00–28:00",
          ("6-MODUL · 5 QISIMLI PROMPT", "МОДУЛЬ 6 · ПРОМПТ ИЗ 5 ЧАСТЕЙ", "MODULE 6 · 5-PART PROMPT"),
          ("AI dan mini-o'yin yozdirsangiz, 5 qismni bering", "Просите ИИ написать игру — дайте 5 частей",
           "Ask AI to write the game using a 5-part prompt"),
          ("Rol, maqsad, qoidalar, namuna va cheklov — shunda AI sizga toza va sinovdan o'tadigan kod beradi.",
           "Роль, цель, правила, пример и ограничение — тогда ИИ даст чистый и проверяемый код.",
           "Role, goal, rules, example and constraint — then AI gives clean, testable code."),
          UL([
              ("Rol: «Sen o'yin mexanikasi o'qituvchisisan».", "Роль: «ты преподаватель игровой механики».", "Role: 'You are a game-mechanics teacher'."),
              ("Maqsad: tanga, HP va taymer uchun alohida o'zgaruvchilar.", "Цель: отдельные переменные для монет, HP и таймера.", "Goal: separate variables for coins, HP and timer."),
              ("Qoidalar: o'zgaruvchilar tashqarida, faqat += va -= ishlatish.", "Правила: переменные снаружи, только += и -=.", "Rules: declare outside, use only += and -=."),
              ("Namuna: `game.hp = Math.max(0, game.hp - 1)`.", "Пример: `game.hp = Math.max(0, game.hp - 1)`.", "Example: `game.hp = Math.max(0, game.hp - 1)`."),
              ("Cheklov: 20 qatordan oshmasin, izoh faqat o'zbekcha.", "Ограничение: не более 20 строк, комментарии только на узбекском.", "Constraint: under 20 lines, comments in Uzbek only."),
          ], ordered=True)),
        S("Refleksiya|Рефлексия|Reflection", "28:00–31:00",
          ("7-MODUL · XULOSA", "МОДУЛЬ 7 · ИТОГИ", "MODULE 7 · RECAP"),
          ("Quti bir marta yaratiladi, keyin faqat o'zgaradi", "Коробка создаётся один раз, потом только меняется",
           "The box is created once, then only changes"),
          ("`const` — nom o'zgarmaydi, `let` — son o'zgaradi. Holat obyekti esa hamma narsani tartibda saqlaydi.",
           "`const` — имя не меняется, `let` — число меняется. Объект состояния держит всё в порядке.",
           "`const` keeps the name fixed, `let` lets the number change. A state object keeps everything tidy."),
          GRID(2, [
              BOX(("Farq", "Различие", "Difference"), ("const va let", "const и let", "const vs let"),
                  CODE("const game = { coins: 0 }; // nom qulflangan\ngame.coins += 1;           // ichi o'zgaradi\n// game = {};  ❌ xato")),
              BOX(("Keyingi qadam", "Следующий шаг", "Next step"), ("Geym Over", "Конец игры", "Game over"),
                  P("HP 0 yoki vaqt 0 bo'lganda o'yin tugaydi. Buni studiyada o'z kodingiz bilan sinaysiz.",
                    "При HP 0 или времени 0 игра заканчивается. Проверите это в студии на своём коде.",
                    "At HP 0 or time 0 the game ends. Verify this in the studio with your own code.", "p")),
          ])),
        S("Tekshirish|Проверка|Testing", "31:00–35:00",
          ("8-MODUL · CHEKKA HOLATLAR", "МОДУЛЬ 8 · ГРАНИЧНЫЕ СЛУЧАИ", "MODULE 8 · EDGE CASES"),
          ("Uchta sinov o'yinni ishonchli qiladi", "Три теста делают игру надёжной",
           "Three checks make the game reliable"),
          ("Tangasiz, jonsiz va vaqtsiz holatlar — eng ko'p uchraydigan xatolar. Ularni oldindan sinab ko'ring.",
           "Случаи без монет, без жизней и без времени — частые ошибки. Проверьте их заранее.",
           "No coins, no health and no time are the usual bugs. Test them in advance."),
          UL([
              ("Tanga yo'q: `coins` 0 dan boshlanadi va ekranda `0` ko'rinadi.",
               "Нет монет: `coins` начинается с 0 и на экране показан `0`.",
               "No coins: `coins` starts at 0 and the screen shows `0`."),
              ("Tikan ketma-ket 4 marta tegadi: HP 0 da to'xtaydi, -1 bo'lmaydi.",
               "Шипы касаются 4 раза: HP останавливается на 0, не уходит в -1.",
               "Four spikes in a row: HP stops at 0, never becomes -1."),
              ("Vaqt 0 ga yetadi: `game.over = true` va tugma o'chadi.",
               "Время доходит до 0: `game.over = true`, кнопка отключается.",
               "Time reaches 0: `game.over = true` and the button disables."),
          ], ordered=True)),
    ],
    "quiz": {
        "question": tri(
            "Tikan ketma-ket 4 marta tegdi. HP 3 dan boshlangan. Qaysi qator to'g'ri natija beradi?",
            "Шипы задели 4 раза подряд. HP начиналось с 3. Какая строка даёт верный результат?",
            "Spikes hit 4 times in a row. HP started at 3. Which line gives the correct result?"
        ),
        "options": [
            tri("hp = hp - 1;  // natija -1", "hp = hp - 1;  // результат -1", "hp = hp - 1;  // result -1", False),
            tri("hp = Math.max(0, hp - 1);  // natija 0", "hp = Math.max(0, hp - 1);  // результат 0", "hp = Math.max(0, hp - 1);  // result 0", True),
            tri("let hp = 3;  // har kadrda yana 3", "let hp = 3;  // каждый кадр снова 3", "let hp = 3;  // 3 again every frame", False),
        ],
        "reveal": tri(
            "To'g'ri javob: B! `Math.max(0, ...)` HP ni hech qachon 0 dan pastga tushirmaydi. A xato beradi, C esa har kadrda qaytadan 3 ga tushadi.",
            "Правильный ответ: B! `Math.max(0, ...)` не даёт HP уйти ниже 0. A даёт ошибку, C сбрасывает значение каждый кадр.",
            "Correct answer: B! `Math.max(0, ...)` keeps HP at or above 0. A is a bug; C resets the value every frame."
        )
    },
    "practice": {
        "title": tri("Amaliy Arena: Tanga, HP va Taymer Studiyosi", "Практика: Студия монет, HP и таймера",
                     "Hands-on Arena: Coins, HP & Timer Studio"),
        "task": tri("Studiyada tanga yig'ing, tikanlardan qoching va vaqt tugaguncha hisobni oshiring.",
                    "В студии собирайте монеты, избегайте шипов и увеличивайте счёт до конца времени.",
                    "In the studio collect coins, avoid spikes and raise the score before time runs out."),
        "time_min": 25,
        "steps": [
            tri("State inspektorida `coins`, `hp` va `timeLeft` qiymatlarini kuzating.",
                "В инспекторе состояния наблюдайте значения `coins`, `hp` и `timeLeft`.",
                "Watch `coins`, `hp` and `timeLeft` in the state inspector."),
            tri("Tanga ustiga bosing: `coins` 10 ga oshishini tekshiring.",
                "Нажмите на монету: проверьте, что `coins` вырос на 10.",
                "Click a coin and verify `coins` increased by 10."),
            tri("Tikan ustiga bosing: HP kamayadi, lekin 0 dan pastga tushmaydi.",
                "Нажмите на шип: HP уменьшится, но не ниже 0.",
                "Click a spike: HP drops but never below 0."),
            tri("Taymerni ishga tushiring va 0 bo'lganda Geym Over ekranini ko'ring.",
                "Запустите таймер и увидьте экран «Конец игры» при 0.",
                "Start the timer and watch the game-over screen at 0."),
        ],
        "app_url": "studio/index.html",
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): `game` obyektida `coins`, `hp`, `timeLeft` ni to'g'ri e'lon qilib, tanga uchun `+= 10` yozing.",
                     "1-й уровень (4 балла): Объявите `coins`, `hp`, `timeLeft` в объекте `game` и напишите `+= 10` для монеты.",
                     "Tier 1 (4 pts): Declare `coins`, `hp`, `timeLeft` in `game` and write `+= 10` for a coin."),
        "tier2": tri("2-Daraja (4 ball): Tikan va taymer qo'shing; `Math.max` bilan chegara qo'yib, Geym Over ekranini chiqaring.",
                     "2-й уровень (4 балла): Добавьте шипы и таймер; защитите границы через `Math.max` и покажите экран конца игры.",
                     "Tier 2 (4 pts): Add spikes and a timer; clamp with `Math.max` and show a game-over screen."),
        "tier3": tri("3-Daraja (2 ball): Ketma-ket 4 tikan va 0 soniya holatini sinab, natijani `audit.json` sifatida eksport qiling.",
                     "3-й уровень (2 балла): Протестируйте 4 шипа подряд и 0 секунд, экспортируйте результат в `audit.json`.",
                     "Tier 3 (2 pts): Test four consecutive spikes and 0 seconds; export the result as `audit.json`."),
    },
    "varaqa": VARAQA(
        ("O'zgaruvchilar va Holat", "Переменные и состояние", "Variables & State"),
        P("Uchta quti (tanga, HP, taymer) qayerda yaratilishi kerak — halqa ichidami yoki tashqarisidami? Nega?",
          "Где создавать три коробки (монеты, HP, таймер) — внутри цикла или снаружи? Почему?",
          "Where should the three boxes (coins, HP, timer) be declared — inside or outside the loop? Why?", "p"),
        ("Kod Tahlili", "Анализ кода", "Code Analysis"),
        CODE("// ❌ Xatoni toping\nfunction tick() {\n  let score = 0;\n  score += 1;\n}\n// ✅ Tuzating: qutini tashqariga chiqaring\nlet score = 0;\nfunction tick() { score += 1; }"),
        ("Laboratoriya", "Лаборатория", "Lab Assignment"),
        P("`hp` va `timeLeft` uchun past chegara qo'ying; 4 tikan va 0 soniya holatida nima bo'lishini yozing.",
          "Установите нижнюю границу для `hp` и `timeLeft`; опишите, что будет при 4 шипах и 0 секундах.",
          "Add lower bounds for `hp` and `timeLeft`; describe what happens with 4 spikes and 0 seconds.", "p"),
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("Qutini to'g'ri yaratish", "Правильное создание коробки", "Declare the box correctly"),
                  ("`game` obyektida uchta o'zgaruvchining boshlang'ich qiymatini yozing.",
                   "Запишите начальные значения трёх переменных в объекте `game`.",
                   "Write the initial values of the three variables in the `game` object."),
                  "const game = {\n  // shu yerga yozing\n};",
                  CODE("const game = {\n  coins: 0,\n  hp: 3,\n  timeLeft: 60,\n  over: false\n};")),
            VTASK(("2-Topshiriq · Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("Tanga va tikan mantiqi", "Логика монет и шипов", "Coin and spike logic"),
                  ("Tanga `coins` ni 10 ga oshirsin, tikan esa `hp` ni 1 ga kamaytirsin, lekin 0 dan pastga tushmasin.",
                   "Монета прибавляет 10 к `coins`, шип отнимает 1 от `hp`, но не ниже 0.",
                   "A coin adds 10 to `coins`; a spike subtracts 1 from `hp` but never below 0."),
                  "function collectCoin() {\n  // shu yerga yozing\n}\nfunction hitSpike() {\n  // shu yerga yozing\n}",
                  CODE("function collectCoin() { game.coins += 10; }\nfunction hitSpike() {\n  game.hp = Math.max(0, game.hp - 1);\n}")),
            VTASK(("3-Topshiriq · Chaqliruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Geym Over sharti", "Условие конца игры", "Game-over condition"),
                  ("HP yoki vaqt 0 bo'lganda o'yinni to'xtatuvchi qatorni yozing.",
                   "Напишите строку, останавливающую игру, когда HP или время равны 0.",
                   "Write the line that stops the game when HP or time reaches 0."),
                  "function checkEnd() {\n  // shu yerga yozing\n}",
                  CODE("function checkEnd() {\n  if (game.hp === 0 || game.timeLeft === 0) {\n    game.over = true;\n  }\n}")),
        ]
    },
})

# ==============================================================================
# 2. 7–8-SINF · 39-DARS (80 MIN) · BFS / A* PATHFINDING
# ==============================================================================
SPECS.append({
    "cohort": "7-8-sinf", "week": 14, "lesson_no": 39, "duration": 80,
    "slug": "39-dars-aqlli-dushman-va-pathfinding-bfs-va-astar",
    "title": tri(
        "Aqlli Dushman va Pathfinding: BFS / A* Labirint Dvigateli",
        "Умный враг и Pathfinding: лабиринтный движок BFS / A*",
        "Smart Enemy & Pathfinding: BFS / A* Maze Engine"
    ),
    "lede": tri(
        "Dushman devor orasidan o'tolmaydi. U labirintni graf deb o'qiydi va eng qisqa yo'lni hisoblaydi — tasodifiy yurish emas.",
        "Враг не проходит сквозь стены. Он читает лабиринт как граф и считает кратчайший путь — а не бродит наугад.",
        "An enemy cannot walk through walls. It reads the maze as a graph and computes the shortest path — not random wandering."
    ),
    "mission": tri(
        "Devorli labirintlarda dushmanni qahramon quvadigan qilish; BFS va A* natijalarini solishtirib, ochilgan tugunlar sonini hisoblash.",
        "Заставить врага преследовать героя в лабиринте со стенами; сравнить BFS и A* по числу раскрытых узлов.",
        "Make an enemy chase the hero through walled mazes; compare BFS and A* by the number of expanded nodes."
    ),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: dushman to'g'ri chiziqqa yurib devorga tiqiladi", "Ошибка: враг идёт по прямой и упирается в стену",
                         "Pitfall: the enemy walks in a straight line into a wall"),
            "desc": tri(
                "38-darsdagi memory o'yinida holat massivini butunlay almashtirdik. Xuddi shunday xato: `dx, dy` bilan to'g'ri harakat qilsak, dushman devorda qotib qoladi.",
                "В игре 38 мы целиком заменяли массив состояния. Та же ошибка: движение через `dx, dy` застревает врага в стене.",
                "In Lesson 38 we replaced the whole state array. The same mistake here: moving with `dx, dy` leaves the enemy stuck in a wall."
            ),
            "code": "// ❌ Xato: devor tekshirilmaydi\nfunction chase() {\n  enemy.x += Math.sign(hero.x - enemy.x);\n  enemy.y += Math.sign(hero.y - enemy.y);\n}\n// natija: dushman devor ichida qotadi"
        },
        "solution": {
            "title": tri("Oltin yechim: katakchalarga bo'lib, yo'l qidirish", "Золотой стандарт: сетка и поиск пути",
                         "Golden standard: grid cells and path search"),
            "desc": tri(
                "Labirint 2D massiv. Har bir bo'sh katakcha — graf tuguni. Dushman qo'shni katakchalar bo'ylab eng qisqa yo'lni topadi.",
                "Лабиринт — это 2D-массив. Каждая пустая клетка — узел графа. Враг ищет кратчайший путь по соседним клеткам.",
                "The maze is a 2D array. Each empty cell is a graph node. The enemy finds the shortest path through neighbours."
            ),
            "code": "// ✅ To'g'ri\nconst path = bfs(grid, start, goal);\nif (path.length > 1) {\n  enemy.cell = path[1];  // keyingi qadam\n}"
        },
        "blitz": tri(
            "Savol: BFS qaysi ma'lumot tuzilmasidan foydalanadi — stack yoki queue? Javob: queue (navbat).",
            "Вопрос: какую структуру использует BFS — стек или очередь? Ответ: очередь (queue).",
            "Quick check: which data structure does BFS use — stack or queue? Answer: a queue."
        ),
        "bridge": tri(
            "O'tgan darsda holatni saqladik. Endi shu holat ustida qaror qabul qilishni — yo'l tanlashni o'rganamiz.",
            "На прошлом уроке мы сохраняли состояние. Теперь учимся принимать решение на его основе — выбирать путь.",
            "Last lesson we stored state. Now we learn to make decisions on top of it — choosing a path."
        )
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–13:00",
          ("1-MODUL · DEVOR MUAMMOSI", "МОДУЛЬ 1 · ПРОБЛЕМА СТЕНЫ", "MODULE 1 · WALL PROBLEM"),
          ("Dushman nima uchun devor oldida to'xtaydi?", "Почему враг останавливается перед стеной?",
           "Why does the enemy stop in front of a wall?"),
          ("To'g'ri yo'nalish bunday emas: qahramon narigi tomonda, lekin orada devor bor. Dushman xaritani o'qishi kerak.",
           "Прямое направление не работает: герой по ту сторону, но между ними стена. Враг должен читать карту.",
           "Direct direction fails: the hero is on the other side, but a wall blocks the way. The enemy must read the map."),
          GRID(3, [
              BOX(("Muammo 1", "Проблема 1", "Issue 1"), ("Devor", "Стена", "Wall"),
                  P("`enemy.x += sign(...)` devorni ko'rmaydi va dushman katakcha ichida qotadi.",
                    "`enemy.x += sign(...)` не видит стену — враг застревает в клетке.",
                    "`enemy.x += sign(...)` ignores walls and the enemy gets stuck.", "p")),
              BOX(("Muammo 2", "Проблема 2", "Issue 2"), ("Aylanma yo'l", "Обход", "Detour"),
                  P("Eng qisqa to'g'ri chiziq emas, balki devor atrofidagi eng qisqa yo'l kerak.",
                    "Нужна не самая короткая прямая, а кратчайший обход стены.",
                    "We need the shortest detour, not the shortest straight line.", "p")),
              BOX(("Muammo 3", "Проблема 3", "Issue 3"), ("Sikl", "Цикл", "Loop"),
                  P("Noto'g'ri qadam dushmanni bir katakchada ikki tomonga tebratib qo'yadi.",
                    "Неверный шаг заставляет врага колебаться между двумя клетками.",
                    "A wrong step makes the enemy oscillate between two cells.", "p")),
          ])),
        S("Konsept|Концепт|Concept", "13:00–16:00",
          ("2-MODUL · LABIRINT = GRAF", "МОДУЛЬ 2 · ЛАБИРИНТ = ГРАФ", "MODULE 2 · MAZE = GRAPH"),
          ("Har bir bo'sh katakcha — graf tuguni", "Каждая пустая клетка — узел графа",
           "Every empty cell is a graph node"),
          ("Tugunlarni to'rtta qo'shnisi bog'laydi: yuqori, past, chap, o'ng. Devor bo'lsa, bog'lanish yo'q.",
           "Узел связывают четыре соседа: вверх, вниз, влево, вправо. Если стена — связи нет.",
           "Four neighbours connect each node: up, down, left, right. A wall means no edge."),
          GRID(3, [
              BOX(("Tugun", "Узел", "Node"), ("Katakcha", "Клетка", "Cell"),
                  CODE("const grid = [\n  [0,0,1,0],\n  [1,0,1,0],\n  [0,0,0,0]\n];\n// 0 = yo'l, 1 = devor")),
              BOX(("Qo'shni", "Соседи", "Neighbours"), ("4 yo'nalish", "4 направления", "4 directions"),
                  CODE("const DIRS = [\n  [0,-1], [0,1],\n  [-1,0], [1,0]\n];")),
              BOX(("Cheklov", "Граница", "Bounds"), ("Maydon ichida", "Внутри поля", "Inside bounds"),
                  CODE("if (y<0 || y>=rows ||\n    x<0 || x>=cols) continue;")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "16:00–19:00",
          ("3-MODUL · BFS NAVBATI", "МОДУЛЬ 3 · ОЧЕРЕДЬ BFS", "MODULE 3 · BFS QUEUE"),
          ("BFS eng yaqin katakchalardan boshlab kengayadi", "BFS расширяется от ближайших клеток",
           "BFS expands from the nearest cells outward"),
          ("Navbat (queue) birinchi kelgan tugunni birinchi tekshiradi. `visited` to'plami siklni oldini oladi.",
           "Очередь проверяет первым тот узел, который пришёл первым. Множество `visited` защищает от циклов.",
           "A queue checks the first arriving node first. A `visited` set prevents loops."),
          CODE("function bfs(grid, start, goal) {\n  const q = [start], seen = new Set([key(start)]);\n  const parent = new Map();\n  while (q.length) {\n    const cur = q.shift();          // FIFO\n    if (same(cur, goal)) return restore(parent, cur);\n    for (const n of neighbours(cur)) {\n      if (seen.has(key(n))) continue;\n      seen.add(key(n));\n      parent.set(key(n), cur);\n      q.push(n);\n    }\n  }\n  return [];\n}")),
        S("Takomillashtirish|Совершенствование|Improvement", "19:00–22:00",
          ("4-MODUL · A* HEVRISTIKASI", "МОДУЛЬ 4 · ЭВРИСТИКА A*", "MODULE 4 · A* HEURISTIC"),
          ("A* maqsadga yaqin katakchani birinchi tanlaydi", "A* выбирает сначала клетку ближе к цели",
           "A* picks the cell closer to the goal first"),
          ("`f = g + h`: g — boshlang'ichdan uzoqlik, h — maqsadgacha taxminiy masofa (Manhattan).",
           "`f = g + h`: g — расстояние от старта, h — оценка до цели (Манхэттен).",
           "`f = g + h`: g is distance from start, h is the estimated distance to goal (Manhattan)."),
          GRID(3, [
              BOX(("g", "g", "g"), ("Bosib o'tilgan yo'l", "Пройденный путь", "Steps taken"),
                  CODE("g = parent.g + 1;\n// har qadam +1")),
              BOX(("h", "h", "h"), ("Manhattan masofasi", "Манхэттенское расстояние", "Manhattan distance"),
                  CODE("h = Math.abs(x-gx) +\n    Math.abs(y-gy);")),
              BOX(("f", "f", "f"), ("Tanlov balli", "Оценка выбора", "Priority score"),
                  CODE("f = g + h;\n// eng kichik f birinchi")),
          ])),
        S("Taqqoslash|Сравнение|Comparison", "22:00–25:00",
          ("5-MODUL · IKKI ALGORITM", "МОДУЛЬ 5 · ДВА АЛГОРИТМА", "MODULE 5 · TWO ALGORITHMS"),
          ("Ikkisi ham eng qisqa yo'lni topadi — farq tezlikda", "Оба находят кратчайший путь — разница в скорости",
           "Both find the shortest path — the difference is speed"),
          ("BFS hamma yo'nalishga teng kengayadi. A* esa maqsad tomonga intiladi va kamroq katakchani ochadi.",
           "BFS расширяется во все стороны одинаково. A* стремится к цели и раскрывает меньше клеток.",
           "BFS expands evenly in all directions. A* aims at the goal and expands fewer cells."),
          GRID(2, [
              BOX(("BFS", "BFS", "BFS"), ("Keng, lekin sodda", "Широко, но просто", "Broad but simple"),
                  UL([("Har doim eng qisqa yo'l.", "Всегда кратчайший путь.", "Always the shortest path."),
                      ("Ko'p katakcha tekshiriladi.", "Проверяется много клеток.", "Many cells are checked."),
                      ("Navbat — oddiy massiv.", "Очередь — простой массив.", "Queue is a simple array.")]), "accent"),
              BOX(("A*", "A*", "A*"), ("Maqsadli va tez", "Целевой и быстрый", "Goal-directed and fast"),
                  UL([("Hevristika yo'lni yo'naltiradi.", "Эвристика направляет поиск.", "Heuristic guides the search."),
                      ("Kam katakcha ochiladi.", "Раскрывается меньше клеток.", "Fewer cells expanded."),
                      ("Priority queue kerak.", "Нужна priority queue.", "Needs a priority queue.")]), "green"),
          ])),
        S("Xavfsizlik|Безопасность|Safety", "25:00–28:00",
          ("6-MODUL · HIMOYA QATLAMLARI", "МОДУЛЬ 6 · СЛОИ ЗАЩИТЫ", "MODULE 6 · SAFETY GUARDS"),
          ("Uchta himoya dushmanni tuzoqqa tushirmaydi", "Три защиты не дают врагу застрять",
           "Three guards keep the enemy out of traps"),
          ("Chegaradan chiqish, sikl va juda uzun yo'l — labirint dvigatelining eng ko'p uchraydigan muammolari.",
           "Выход за границы, циклы и слишком длинный путь — частые проблемы движка лабиринта.",
           "Out-of-bounds access, loops and excessively long paths are common maze-engine bugs."),
          GRID(3, [
              BOX(("Qoida 1", "Правило 1", "Rule 1"), ("Chegarani tekshir", "Проверь границы", "Check bounds"),
                  CODE("if (ny<0||ny>=R||nx<0||nx>=C)\n  continue;")),
              BOX(("Qoida 2", "Правило 2", "Rule 2"), ("Visited to'plami", "Множество visited", "Visited set"),
                  CODE("if (seen.has(k)) continue;\nseen.add(k);")),
              BOX(("Qoida 3", "Правило 3", "Rule 3"), ("Qadam limiti", "Лимит шагов", "Step limit"),
                  CODE("if (steps > 200) return [];\n// siklga qarshi sigorta")),
          ])),
        S("Amaliyot|Практика|Practice", "28:00–31:00",
          ("7-MODUL · 5 QISIMLI PROMPT", "МОДУЛЬ 7 · ПРОМПТ ИЗ 5 ЧАСТЕЙ", "MODULE 7 · 5-PART PROMPT"),
          ("AI dan pathfinding yozdirsangiz, 5 qismni bering", "Просите ИИ написать поиск пути — дайте 5 частей",
           "Ask AI for pathfinding code using a 5-part prompt"),
          ("Rol, maqsad, qoidalar, namuna va cheklov — shunda algoritm to'g'ri va o'lchanadigan bo'ladi.",
           "Роль, цель, правила, пример и ограничение — тогда алгоритм будет верным и измеряемым.",
           "Role, goal, rules, example and constraint — then the algorithm is correct and measurable."),
          UL([
              ("Rol: «Sen o'yin AI muhandisisisan».", "Роль: «ты инженер игрового ИИ».", "Role: 'You are a game AI engineer'."),
              ("Maqsad: devorli katakchali labirint eng qisqa yo'lni topish.", "Цель: кратчайший путь в сетке со стенами.", "Goal: shortest path through a walled grid."),
              ("Qoidalar: faqat 4 qo'shni, visited va chegara tekshiruvi.", "Правила: только 4 соседа, visited и проверка границ.", "Rules: 4 neighbours only, visited and bounds checks."),
              ("Namuna: `f = g + Math.abs(dx) + Math.abs(dy)`.", "Пример: `f = g + Math.abs(dx) + Math.abs(dy)`.", "Example: `f = g + Math.abs(dx) + Math.abs(dy)`."),
              ("Cheklov: 200 qadamdan ortiq bo'lsa, bo'sh massiv qaytarish.", "Ограничение: больше 200 шагов — вернуть пустой массив.", "Constraint: return an empty array past 200 steps."),
          ], ordered=True)),
        S("Refleksiya|Рефлексия|Reflection", "31:00–35:00",
          ("8-MODUL · XULOSA", "МОДУЛЬ 8 · ИТОГИ", "MODULE 8 · RECAP"),
          ("Dushman endi devorni ko'radi va yo'l tanlaydi", "Враг теперь видит стену и выбирает путь",
           "The enemy now sees walls and chooses a path"),
          ("Holat — bu xarita, algoritm esa qaror. Ikkisi birgalikda aqlli dushman yaratadi.",
           "Состояние — это карта, алгоритм — решение. Вместе они создают умного врага.",
           "State is the map; the algorithm is the decision. Together they create a smart enemy."),
          GRID(2, [
              BOX(("Eslab qoling", "Запомните", "Remember"),
                  ("BFS = queue, A* = g + h", "BFS = очередь, A* = g + h", "BFS = queue, A* = g + h"),
                  P("BFS navbat bilan kengayadi, A* esa evristika bilan maqsadga intiladi. Ikkisi ham `visited` talab qiladi.",
                    "BFS расширяется очередью, A* стремится к цели через эвристику. Оба требуют `visited`.",
                    "BFS expands with a queue; A* aims at the goal via heuristic. Both require `visited`.", "p")),
              BOX(("Keyingi qadam", "Следующий шаг", "Next step"),
                  ("Patrul → Quvish", "Патруль → Погоня", "Patrol → Chase"),
                  P("Dushman avval patrul qiladi, qahramonni ko'rgach quvishga o'tadi — buni studiyada sinaysiz.",
                    "Сначала враг патрулирует, увидев героя — переходит к погоне. Проверите это в студии.",
                    "The enemy patrols first, then switches to chase when it spots the hero. Test it in the studio.", "p")),
          ])),
    ],
    "quiz": {
        "question": tri(
            "Labirint 20×20. BFS 210 katakchani ochdi, A* — 38 tasini. Ikkisi ham bir xil yo'l topdi. Nima to'g'ri?",
            "Лабиринт 20×20. BFS раскрыл 210 клеток, A* — 38. Оба нашли одинаковый путь. Что верно?",
            "A 20×20 maze: BFS expanded 210 cells, A* expanded 38. Both found the same path. What is correct?"
        ),
        "options": [
            tri("A* noto'g'ri yo'l topdi — qisqa bo'lishi shart emas", "A* нашёл неверный путь — он должен быть кратчайшим", "A* found a wrong path — it must be shortest", False),
            tri("Ikkisi ham eng qisqa; A* hevristika tufayli kamroq katakcha ochdi", "Оба пути кратчайшие; A* раскрыл меньше клеток благодаря эвристике", "Both are shortest; A* expanded fewer cells thanks to the heuristic", True),
            tri("BFS doimo A* dan tezroq", "BFS всегда быстрее A*", "BFS is always faster than A*", False),
        ],
        "reveal": tri(
            "To'g'ri javob: B! Manhattan hevristika maqsad tomonga yo'naltiradi, shuning uchun A* kamroq tugun tekshiradi — lekin yo'l eng qisqa bo'lib qoladi.",
            "Правильный ответ: B! Манхэттенская эвристика направляет поиск к цели, поэтому A* проверяет меньше узлов, но путь остаётся кратчайшим.",
            "Correct answer: B! The Manhattan heuristic steers the search toward the goal, so A* checks fewer nodes while the path stays shortest."
        )
    },
    "practice": {
        "title": tri("Amaliy Arena: Pathfinding Labirint Arena", "Практика: Арена поиска пути", "Hands-on Arena: Pathfinding Maze Arena"),
        "task": tri("Turli labirintlarda BFS va A* ni ishga tushiring, ochilgan tugunlar sonini solishtiring.",
                    "Запустите BFS и A* в разных лабиринтах и сравните число раскрытых узлов.",
                    "Run BFS and A* on different mazes and compare the expanded-node counts."),
        "time_min": 25,
        "steps": [
            tri("Labirintni tanlang va dushman boshlang'ich katakchasini belgilang.",
                "Выберите лабиринт и отметьте стартовую клетку врага.",
                "Pick a maze and mark the enemy's starting cell."),
            tri("BFS ni ishga tushirib, yo'l uzunligi va ochilgan tugunlarni yozing.",
                "Запустите BFS и запишите длину пути и число раскрытых узлов.",
                "Run BFS and record the path length and expanded nodes."),
            tri("A* ga o'tib, natijani solishtiring: yo'l bir xil, tugunlar kamroq.",
                "Переключитесь на A* и сравните: путь тот же, узлов меньше.",
                "Switch to A* and compare: same path, fewer nodes."),
            tri("Devor qo'shib, algoritmning qayta yo'l topishini tekshiring.",
                "Добавьте стену и проверьте, что алгоритм находит путь заново.",
                "Add a wall and verify the algorithm recomputes the path."),
        ],
        "app_url": "studio/index.html",
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): `bfs(grid, start, goal)` funksiyasini navbat va `visited` bilan xatolarsiz yozing.",
                     "1-й уровень (4 балла): Безошибочно напишите `bfs(grid, start, goal)` с очередью и `visited`.",
                     "Tier 1 (4 pts): Write `bfs(grid, start, goal)` with a queue and `visited`, error-free."),
        "tier2": tri("2-Daraja (4 ball): A* uchun `f = g + h` (Manhattan) qo'shing va ochilgan tugunlar sonini hisoblang.",
                     "2-й уровень (4 балла): Добавьте `f = g + h` (Манхэттен) для A* и посчитайте раскрытые узлы.",
                     "Tier 2 (4 pts): Add `f = g + h` (Manhattan) for A* and count expanded nodes."),
        "tier3": tri("3-Daraja (2 ball): Chegara, sikl va 200 qadamlik limitni qo'shing; yo'l yo'q bo'lganda bo'sh massiv qaytaring.",
                     "3-й уровень (2 балла): Добавьте проверку границ, циклов и лимит 200 шагов; при отсутствии пути верните пустой массив.",
                     "Tier 3 (2 pts): Add bounds, loop and 200-step guards; return an empty array when no path exists."),
    },
    "varaqa": VARAQA(
        ("Graf va Qidiruv", "Граф и поиск", "Graphs & Search"),
        P("Labirintni grafga aylantiring: tugun, qo'shni va devor nima? BFS navbatining birinchi qadami qaysi katakcha?",
          "Преобразуйте лабиринт в граф: что такое узел, сосед и стена? Какая клетка первая в очереди BFS?",
          "Turn the maze into a graph: what are the node, neighbour and wall? Which cell is first in the BFS queue?", "p"),
        ("Kod Tahlili", "Анализ кода", "Code Analysis"),
        CODE("// ❌ Xatoni toping: siklga qarshi himoya yo'q\nfunction bfs(grid, s, g) {\n  const q = [s];\n  while (q.length) {\n    const cur = q.shift();\n    for (const n of neighbours(cur))\n      q.push(n);   // ❌ visited yo'q\n  }\n}"),
        ("Laboratoriya", "Лаборатория", "Lab Assignment"),
        P("A* da `h` ni Manhattan bilan hisoblang. BFS va A* ning ochilgan tugunlar sonini jadvalga yozing.",
          "В A* вычислите `h` по Манхэттену. Запишите число раскрытых узлов BFS и A* в таблицу.",
          "In A*, compute `h` using Manhattan distance. Record the expanded-node counts for BFS and A* in a table.", "p"),
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("BFS navbati", "Очередь BFS", "The BFS queue"),
                  ("`q.shift()` bilan birinchi tugunni olib, uning qo'shnilarini navbatga qo'shuvchi kod yozing.",
                   "Напишите код, который берёт первый узел через `q.shift()` и добавляет соседей в очередь.",
                   "Write code that takes the first node with `q.shift()` and pushes its neighbours into the queue."),
                  "while (q.length) {\n  const cur = q.shift();\n  // shu yerga yozing\n}",
                  CODE("while (q.length) {\n  const cur = q.shift();\n  if (same(cur, goal)) return restore(cur);\n  for (const n of neighbours(cur)) q.push(n);\n}")),
            VTASK(("2-Topshiriq · Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("A* evristikasi", "Эвристика A*", "A* heuristic"),
                  ("`f = g + h` ni Manhattan masofasi bilan hisoblovchi funksiyani yozing.",
                   "Напишите функцию, считающую `f = g + h` с Манхэттенским расстоянием.",
                   "Write a function computing `f = g + h` using Manhattan distance."),
                  "function score(node, goal, g) {\n  // shu yerga yozing\n}",
                  CODE("function score(node, goal, g) {\n  const h = Math.abs(node.x - goal.x) +\n            Math.abs(node.y - goal.y);\n  return g + h;\n}")),
            VTASK(("3-Topshiriq · Chaqliruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Chegara va sikl himoyasi", "Границы и защита от циклов", "Bounds and loop guard"),
                  ("Katakcha chegaradan chiqmasligi va siklga tushmasligi uchun ikkita qator qo'shing.",
                   "Добавьте две строки, чтобы клетка не выходила за границы и не попадала в цикл.",
                   "Add two lines so the cell stays in bounds and never loops."),
                  "for (const n of neighbours(cur)) {\n  // shu yerga yozing\n}",
                  CODE("for (const n of neighbours(cur)) {\n  if (n.y<0||n.y>=R||n.x<0||n.x>=C) continue;\n  if (seen.has(key(n))) continue;\n  seen.add(key(n)); q.push(n);\n}")),
        ]
    },
})

# ==============================================================================
# 3. 10–11-SINF · 35-DARS (80 MIN) · MULTI-AGENT SUPERVISOR / WORKER
# ==============================================================================
SPECS.append({
    "cohort": "10-11-sinf", "week": 14, "lesson_no": 35, "duration": 80,
    "slug": "35-dars-multi-agent-supervisor-va-worker-naqshlari",
    "title": tri(
        "Multi-Agent Tizimlari: Supervisor va Worker Naqshlari",
        "Мультиагентные системы: шаблоны Supervisor и Worker",
        "Multi-Agent Systems: Supervisor & Worker Patterns"
    ),
    "lede": tri(
        "Bitta agent hamma vositani birga ushlaganda kontekst oynasi to'lib, qaror aralashadi. Vazifani ixtisoslashgan workerlarga bo'ling.",
        "Когда один агент держит все инструменты, окно контекста заполняется, а решения смешиваются. Разделите задачу между специалистами.",
        "When one agent holds every tool, the context window fills and decisions blur. Split the task among specialized workers."
    ),
    "mission": tri(
        "Researcher, Coder va Critic workerlarini boshqaruvchi Supervisor qurish; xabar sxemasi, iteratsiya chegarasi va audit log qo'shish.",
        "Построить Supervisor для воркеров Researcher, Coder и Critic; добавить схему сообщений, лимит итераций и журнал аудита.",
        "Build a Supervisor for Researcher, Coder and Critic workers; add a message schema, iteration limit and audit log."
    ),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: agent birinchi topilgan narxni tasdiqlamasdan qaytardi", "Ошибка: агент вернул первую найденную цену без проверки",
                         "Pitfall: the agent returned the first price without verification"),
            "desc": tri(
                "34-darsda agent `data-price` ni o'qidi, lekin ikkinchi manba bilan solishtirmadi va sxemani tekshirmadi. Natija noto'g'ri bo'lishi mumkin.",
                "В уроке 34 агент прочитал `data-price`, но не сравнил со вторым источником и не проверил схему. Результат мог быть неверным.",
                "In Lesson 34 the agent read `data-price` but never cross-checked a second source or validated the schema."
            ),
            "code": "// ❌ Xato: tasdiqlash yo'q\nconst price = page.query('[data-price]');\nreturn { price };  // manba bitta, sxema yo'q"
        },
        "solution": {
            "title": tri("Oltin yechim: mustaqil Critic qatlami", "Золотой стандарт: независимый слой Critic",
                         "Golden standard: an independent Critic layer"),
            "desc": tri(
                "Ishchi natijani alohida agent tekshiradi: ikki manba, qat'iy JSON sxema va qaror izi. Xatolik qaytariladi, agent qayta urinadi.",
                "Отдельный агент проверяет результат: два источника, строгая JSON-схема и след решения. Ошибка возвращается, агент повторяет.",
                "A separate agent verifies the result: two sources, a strict JSON schema and a decision trace. Errors trigger a retry."
            ),
            "code": "// ✅ To'g'ri\nconst verdict = await critic.review({\n  claim, sources: [a, b], schema: PRICE_SCHEMA\n});\nif (!verdict.ok) return supervisor.retry(verdict.feedback);"
        },
        "blitz": tri(
            "Savol: workerning xabarida qaysi maydonlar bo'lishi shart? Javob: `id`, `from`, `to`, `type`, `payload`, `trace_id`.",
            "Вопрос: какие поля обязательны в сообщении воркера? Ответ: `id`, `from`, `to`, `type`, `payload`, `trace_id`.",
            "Quick check: which fields must a worker message contain? Answer: `id`, `from`, `to`, `type`, `payload`, `trace_id`."
        ),
        "bridge": tri(
            "O'tgan darsda agent sahifani o'qidi. Bugun esa bir nechta agentning o'zaro ishlashini — vazifani taqsimlashni quramaniz.",
            "На прошлом уроке агент читал страницу. Сегодня мы строим взаимодействие нескольких агентов — распределение задач.",
            "Last lesson one agent read a page. Today we build coordination between several agents — task distribution."
        )
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–13:00",
          ("1-MODUL · BITTA AGENT CHEGARASI", "МОДУЛЬ 1 · ПРЕДЕЛ ОДНОГО АГЕНТА", "MODULE 1 · SINGLE-AGENT LIMIT"),
          ("Nega bitta agent hamma ishni qila olmaydi?", "Почему один агент не справляется со всем?",
           "Why can't one agent do everything?"),
          ("Kontekst oynasi to'lib ketadi, vositalar aralashadi va xatoni o'zi topa olmaydi. Bu freelance loyihada ham shunday.",
           "Окно контекста заполняется, инструменты смешиваются, а ошибку агент не находит. То же и во фриланс-проекте.",
           "The context window fills, tools blur together and the agent cannot catch its own error. The same happens in freelance work."),
          GRID(3, [
              BOX(("Chegara 1", "Предел 1", "Limit 1"), ("Kontekst", "Контекст", "Context"),
                  P("Uzun hujjat + kod + loglar bir oynaga sig'maydi; agent oxirgi qismlarni unutadi.",
                    "Длинный документ, код и логи не помещаются в одно окно; агент забывает последние части.",
                    "A long document, code and logs overflow one window; the agent forgets the tail.", "p")),
              BOX(("Chegara 2", "Предел 2", "Limit 2"), ("Vosita aralashuvi", "Смешение инструментов", "Tool confusion"),
                  P("15 ta vosita ichida agent noto'g'ri chaqiruv tanlaydi — ayniqsa narx va ma'lumot olishda.",
                    "Среди 15 инструментов агент выбирает неверный вызов — особенно при получении цены.",
                    "With 15 tools the agent picks the wrong call — especially when fetching prices.", "p")),
              BOX(("Chegara 3", "Предел 3", "Limit 3"), ("O'zini tekshirish", "Самопроверка", "Self-review"),
                  P("Agent o'z javobini ko'r-ko'rona tasdiqlaydi. Mustaqil tekshiruv kerak.",
                    "Агент подтверждает свой ответ вслепую. Нужна независимая проверка.",
                    "An agent blindly confirms its own answer. Independent verification is needed.", "p")),
          ])),
        S("Konsept|Концепт|Concept", "13:00–16:00",
          ("2-MODUL · SUPERVISOR VA WORKER", "МОДУЛЬ 2 · SUPERVISOR И WORKER", "MODULE 2 · SUPERVISOR & WORKER"),
          ("Supervisor boshqaradi, worker bajaradi", "Supervisor управляет, worker выполняет",
           "The supervisor coordinates; workers execute"),
          ("Bu korporativ tuzilma: direktor vazifa beradi, mutaxassis bajaradi, auditor tekshiradi. Har birining o'z roli bor.",
           "Это корпоративная структура: директор ставит задачу, специалист выполняет, аудитор проверяет. У каждого своя роль.",
           "It mirrors an organisation: a director assigns, a specialist executes, an auditor verifies. Each has one role."),
          GRID(3, [
              BOX(("Supervisor", "Supervisor", "Supervisor"), ("Yo'naltiradi", "Направляет", "Routes"),
                  P("Vazifani bo'ladi, keyingi workerni tanlaydi, iteratsiyani hisoblaydi va yakuniy qarorni chiqaradi.",
                    "Делит задачу, выбирает следующего воркера, считает итерации и принимает финальное решение.",
                    "Splits the task, picks the next worker, counts iterations and produces the final decision.", "p")),
              BOX(("Worker", "Worker", "Worker"), ("Bajaradi", "Выполняет", "Executes"),
                  P("Researcher ma'lumot yig'adi, Coder kod yozadi, Critic esa natijani tekshiradi.",
                    "Researcher собирает данные, Coder пишет код, Critic проверяет результат.",
                    "Researcher gathers data, Coder writes code, Critic verifies the result.", "p")),
              BOX(("Xabar", "Сообщение", "Message"), ("Bog'laydi", "Связывает", "Connects"),
                  P("Workerlar bir-biri bilan emas, xabarlar orqali muloqot qiladi — bu bog'liqlikni kamaytiradi.",
                    "Воркеры общаются не напрямую, а через сообщения — это снижает связанность.",
                    "Workers communicate via messages, not directly — this reduces coupling.", "p")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "16:00–19:00",
          ("3-MODUL · XABAR KONVERTI", "МОДУЛЬ 3 · КОНВЕРТ СООБЩЕНИЯ", "MODULE 3 · MESSAGE ENVELOPE"),
          ("Har bir xabar — tirik uchun tuzilgan konvert", "Каждое сообщение — структурированный конверт",
           "Every message is a structured envelope"),
          ("`trace_id` orqali butun zanjir kuzatiladi. `type` esa qaysi worker keyingi bosqich ekanligini bildiradi.",
           "Через `trace_id` отслеживается вся цепочка. Поле `type` показывает, какой воркер следующий.",
           "`trace_id` tracks the whole chain; `type` tells which worker goes next."),
          CODE("const msg = {\n  id: 'm-007',\n  from: 'researcher',\n  to: 'coder',\n  type: 'EVIDENCE_READY',\n  payload: { sources: ['store-a', 'store-b'] },\n  trace_id: 'trace-42',\n  ts: 1760000000000\n};\n// ⚠️ payload faqat tekshirilgan ma'lumot")),
        S("Arxitektura|Архитектура|Architecture", "19:00–22:00",
          ("4-MODUL · LANGGRAPH STATEGRAPH", "МОДУЛЬ 4 · LANGGRAPH STATEGRAPH", "MODULE 4 · LANGGRAPH STATEGRAPH"),
          ("Graf tugunlari — workerlar, qirralari — qarorlar", "Узлы графа — воркеры, рёбра — решения",
           "Graph nodes are workers; edges are decisions"),
          ("`StateGraph` umumiy holatni saqlaydi. Shartli qirra (`conditional edge`) natijaga qarab keyingi workerni tanlaydi.",
           "`StateGraph` хранит общее состояние. Условное ребро выбирает следующего воркера по результату.",
           "`StateGraph` holds shared state. A conditional edge picks the next worker based on the result."),
          CODE("const graph = new StateGraph({ channels: state });\ngraph.addNode('research', researchWorker);\ngraph.addNode('code', coderWorker);\ngraph.addNode('critic', criticWorker);\ngraph.addEdge('research', 'code');\ngraph.addConditionalEdges('critic', route);\ngraph.compile({ checkpointer: memory });")),
        S("Ishlash|Работа|Workflow", "22:00–25:00",
          ("5-MODUL · TO'RT BOSQICHLI TSIKL", "МОДУЛЬ 5 · ЦИКЛ ИЗ 4 ШАГОВ", "MODULE 5 · FOUR-STEP CYCLE"),
          ("Researcher → Coder → Critic → Supervisor qarori", "Researcher → Coder → Critic → решение Supervisor",
           "Researcher → Coder → Critic → Supervisor decision"),
          ("Critic rad etsa, Supervisor qayta yo'naltiradi. Human-in-the-Loop esa pul yoki ma'lumot yuborish oldin tasdiqlaydi.",
           "Если Critic отверг, Supervisor перенаправляет. Human-in-the-Loop подтверждает перед отправкой денег или данных.",
           "If Critic rejects, the supervisor reroutes. Human-in-the-loop approves before money or data is sent."),
          GRID(2, [
              BOX(("Avtomatik tsikl", "Автоматический цикл", "Automatic loop"),
                  ("3 iteratsiyagacha", "До 3 итераций", "Up to 3 iterations"),
                  UL([("Researcher ikki manbadan dalil oladi.", "Researcher собирает доказательства из двух источников.", "Researcher gathers evidence from two sources."),
                      ("Coder yechim yozadi.", "Coder пишет решение.", "Coder writes the solution."),
                      ("Critic sxemani tekshiradi.", "Critic проверяет схему.", "Critic validates the schema.")]), "accent"),
              BOX(("HITL darvoza", "Ворота HITL", "HITL gate"),
                  ("Inson tasdiqlashi", "Подтверждение человека", "Human approval"),
                  UL([("Yakuniy javob faqat tasdiqlangandan keyin.", "Финальный ответ — только после подтверждения.", "Final answer only after approval."),
                      ("Xatarli harakat to'xtatiladi.", "Опасное действие останавливается.", "Risky actions are paused."),
                      ("Qaror izi logga yoziladi.", "След решения пишется в журнал.", "Decision trace is logged.")]), "green"),
          ])),
        S("Xavfsizlik|Безопасность|Safety", "25:00–28:00",
          ("6-MODUL · ISHONCH CHEGARALARI", "МОДУЛЬ 6 · ГРАНИЦЫ ДОВЕРИЯ", "MODULE 6 · TRUST BOUNDARIES"),
          ("Workerlar bir-biriga ishonmaydi — va bu to'g'ri", "Воркеры не доверяют друг другу — и это правильно",
           "Workers don't trust each other — and that's correct"),
          ("Cheksiz tsikl, maxfiy kalitning boshqa workerga tushishi va sahifa matnidan kelgan ko'rsatma — uchta asosiy xavf.",
           "Бесконечный цикл, утечка секрета другому воркеру и инструкция из текста страницы — три главных риска.",
           "Infinite loops, secret leakage between workers and instructions from page text are the three main risks."),
          GRID(3, [
              BOX(("Himoya 1", "Защита 1", "Guard 1"), ("Iteratsiya limiti", "Лимит итераций", "Iteration limit"),
                  CODE("if (state.steps >= 3)\n  return { status: 'STOP' };")),
              BOX(("Himoya 2", "Защита 2", "Guard 2"), ("Egress DLP", "Egress DLP", "Egress DLP"),
                  CODE("if (/sk-|ghp_|AKIA/.test(payload))\n  throw new Error('secret leaked');")),
              BOX(("Himoya 3", "Защита 3", "Guard 3"), ("Injection izolyatsiyasi", "Изоляция инъекций", "Injection isolation"),
                  CODE("// sahifa matni hech qachon\nsystem prompt ga qo'shilmaydi\nsourceText = untrustedData;")),
          ])),
        S("Evals|Оценка|Evals", "28:00–31:00",
          ("7-MODUL · KUZATUVCHANLIK", "МОДУЛЬ 7 · НАБЛЮДАЕМОСТЬ", "MODULE 7 · OBSERVABILITY"),
          ("Multi-agent tizim o'lchamasdan ishonchsiz", "Мультиагентная система без метрик ненадёжна",
           "A multi-agent system without metrics is unreliable"),
          ("Har bir xabar logga yoziladi. Metrikalar: aniqlik, iteratsiya soni, xarajat va kechikish (latency).",
           "Каждое сообщение пишется в журнал. Метрики: точность, число итераций, стоимость и задержка.",
           "Every message is logged. Metrics: accuracy, iterations, cost and latency."),
          GRID(3, [
              BOX(("Aniqlik", "Точность", "Accuracy"), ("Tekshiruv natijasi", "Результат проверки", "Verdict rate"),
                  CODE("pass_rate =\n  verified / total_claims")),
              BOX(("Xarajat", "Стоимость", "Cost"), ("Token va qadam", "Токены и шаги", "Tokens and steps"),
                  CODE("cost = tokens * price\n      + steps * overhead")),
              BOX(("Trace", "Трассировка", "Trace"), ("Qaror izi", "След решения", "Decision trail"),
                  CODE("log.push({ trace_id,\n  from, to, type, verdict })")),
          ])),
        S("Refleksiya|Рефлексия|Reflection", "31:00–35:00",
          ("8-MODUL · QACHON ISHLATISH", "МОДУЛЬ 8 · КОГДА ПРИМЕНЯТЬ", "MODULE 8 · WHEN TO USE"),
          ("Har doim multi-agent kerak emas", "Мультиагент нужен не всегда", "Multi-agent is not always needed"),
          ("Oddiy vazifada bitta agent yetarli. Murakkab, ko'p manbali va tekshiruv talab qiladigan ishda — Supervisor jamoasi.",
           "Для простой задачи хватит одного агента. Для сложной, с несколькими источниками и проверкой — команда Supervisor.",
           "A simple task needs one agent. For complex, multi-source work requiring verification — a supervisor team."),
          GRID(2, [
              BOX(("Bitta agent", "Один агент", "Single agent"), ("Oddiy va arzon", "Просто и дёшево", "Simple and cheap"),
                  UL([("Bitta maqsad, bitta vosita.", "Одна цель, один инструмент.", "One goal, one tool."),
                      ("Qisqa kontekst.", "Короткий контекст.", "Short context."),
                      ("Tez javob.", "Быстрый ответ.", "Fast answer.")]), "accent"),
              BOX(("Multi-agent", "Мультиагент", "Multi-agent"), ("Murakkab va ishonchli", "Сложно и надёжно", "Complex and reliable"),
                  UL([("Mustaqil tekshiruv bor.", "Есть независимая проверка.", "Independent verification."),
                      ("Vazifalar bo'lingan.", "Задачи разделены.", "Tasks are split."),
                      ("Xarajat va iz qo'shiladi.", "Добавляются стоимость и след.", "Adds cost and trace.")]), "green"),
          ])),
    ],
    "quiz": {
        "question": tri(
            "Supervisor 4-marta qayta yo'naltirdi, lekin Critic hali ham rad etyapti. Tizim nima qilishi kerak?",
            "Supervisor перенаправил 4 раза, но Critic всё ещё отклоняет. Что должна сделать система?",
            "The supervisor rerouted 4 times but Critic still rejects. What should the system do?"
        ),
        "options": [
            tri("Cheksiz qayta yo'naltirish", "Бесконечно перенаправлять", "Keep rerouting forever", False),
            tri("To'xtatish, HITL ga o'tkazish va sababni loglash", "Остановиться, передать HITL и записать причину", "Stop, escalate to HITL and log the reason", True),
            tri("Critic ning javobini o'zgartirish", "Изменить ответ Critic", "Override the Critic's verdict", False),
        ],
        "reveal": tri(
            "To'g'ri javob: B! Iteratsiya limiti (masalan 3) tugagach, tizim to'xtaydi, qarorni insonga beradi va `trace_id` bilan sababni yozadi.",
            "Правильный ответ: B! По достижении лимита итераций (например 3) система останавливается, передаёт решение человеку и логирует причину с `trace_id`.",
            "Correct answer: B! Once the iteration limit (e.g. 3) is reached, the system stops, escalates to a human and logs the reason with `trace_id`."
        )
    },
    "practice": {
        "title": tri("Amaliy Arena: Multi-Agent Orkestrator", "Практика: Оркестратор мультиагентов", "Hands-on Arena: Multi-Agent Orchestrator"),
        "task": tri("Studiyada xabarlarni yo'naltiring, iteratsiya limitini sinang va audit logni eksport qiling.",
                    "В студии маршрутизируйте сообщения, проверьте лимит итераций и экспортируйте журнал аудита.",
                    "In the studio route messages, test the iteration limit and export the audit log."),
        "time_min": 25,
        "steps": [
            tri("Ishni boshlang: Supervisor Researcher ga vazifa beradi.",
                "Запустите задачу: Supervisor передаёт её Researcher.",
                "Start the task: the Supervisor assigns it to Researcher."),
            tri("Xabar konvertida `trace_id` va `type` maydonlarini tekshiring.",
                "Проверьте поля `trace_id` и `type` в конверте сообщения.",
                "Check the `trace_id` and `type` fields in the message envelope."),
            tri("Critic rad etganda qayta yo'naltirishni kuzating va 3 iteratsiyada to'xtashini tasdiqlang.",
                "Наблюдайте повторную маршрутизацию после отказа Critic и подтвердите остановку на 3-й итерации.",
                "Watch the reroute after Critic rejects and confirm the stop at 3 iterations."),
            tri("Audit logni JSON sifatida eksport qiling.",
                "Экспортируйте журнал аудита в JSON.",
                "Export the audit log as JSON."),
        ],
        "app_url": "studio/index.html",
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): To'rt bosqichli xabar sxemasini (`id`, `from`, `to`, `type`, `payload`, `trace_id`) to'g'ri yozing.",
                     "1-й уровень (4 балла): Верно напишите схему сообщения из 4 шагов (`id`, `from`, `to`, `type`, `payload`, `trace_id`).",
                     "Tier 1 (4 pts): Write the message schema (`id`, `from`, `to`, `type`, `payload`, `trace_id`) correctly."),
        "tier2": tri("2-Daraja (4 ball): `addConditionalEdges` va 3 iteratsiyalik loop guard qo'shib, rad etishda qayta yo'naltiring.",
                     "2-й уровень (4 балла): Добавьте `addConditionalEdges` и защиту от 3 итераций; при отказе перенаправляйте.",
                     "Tier 2 (4 pts): Add `addConditionalEdges` and a 3-iteration loop guard; reroute on rejection."),
        "tier3": tri("3-Daraja (2 ball): Egress DLP regexi va HITL darvozasini qo'shing; audit logni JSON ga eksport qiling.",
                     "3-й уровень (2 балла): Добавьте egress DLP regex и ворота HITL; экспортируйте журнал в JSON.",
                     "Tier 3 (2 pts): Add an egress DLP regex and HITL gate; export the audit log to JSON."),
    },
    "varaqa": VARAQA(
        ("Arxitektura va Xabarlar", "Архитектура и сообщения", "Architecture & Messages"),
        P("Supervisor, Researcher, Coder va Critic o'rtasidagi xabar oqimini chizing. `trace_id` qayerda paydo bo'ladi?",
          "Нарисуйте поток сообщений между Supervisor, Researcher, Coder и Critic. Где возникает `trace_id`?",
          "Sketch the message flow between Supervisor, Researcher, Coder and Critic. Where does `trace_id` appear?", "p"),
        ("Kod Tahlili", "Анализ кода", "Code Analysis"),
        P("Yuqoridagi xabar sxemasida qaysi maydon yo'q? Nega `payload` ni tekshirish shart?",
          "Какого поля нет в схеме сообщения выше? Почему нужно проверять `payload`?",
          "Which field is missing from the message schema above? Why must `payload` be validated?", "p"),
        ("Laboratoriya", "Лаборатория", "Lab Assignment"),
        P("3 iteratsiyadan keyin HITL ga o'tuvchi shart va egress DLP regexini yozing.",
          "Напишите условие перехода к HITL после 3 итераций и regex egress DLP.",
          "Write the condition to escalate to HITL after 3 iterations and an egress DLP regex.", "p"),
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("Xabar konverti", "Конверт сообщения", "Message envelope"),
                  ("Worker xabarining barcha majburiy maydonlarini yozing.",
                   "Запишите все обязательные поля сообщения воркера.",
                   "Write all required fields of a worker message."),
                  "const msg = {\n  // shu yerga yozing\n};",
                  CODE("const msg = {\n  id: 'm-007', from: 'researcher',\n  to: 'coder', type: 'EVIDENCE_READY',\n  payload: { sources: [] },\n  trace_id: 'trace-42', ts: Date.now()\n};")),
            VTASK(("2-Topshiriq · Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("Tsikl va yo'naltirish", "Цикл и маршрутизация", "Loop and routing"),
                  ("Critic rad etganda qayta yo'naltiradigan, 3 iteratsiyada to'xtaydigan kod yozing.",
                   "Напишите код, который перенаправляет при отказе Critic и останавливается на 3-й итерации.",
                   "Write code that reroutes on Critic rejection and stops at 3 iterations."),
                  "function route(state) {\n  // shu yerga yozing\n}",
                  CODE("function route(state) {\n  if (state.steps >= 3) return 'HITL';\n  return state.verdict.ok ? 'FINAL' : 'CODER';\n}")),
            VTASK(("3-Topshiriq · Chaqliruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Egress DLP himoyasi", "Защита egress DLP", "Egress DLP guard"),
                  ("Payload dagi maxfiy kalitlarni ushlab, HITL ga yuboruvchi qatorni yozing.",
                   "Напишите строку, перехватывающую секреты в payload и передающую их в HITL.",
                   "Write the line that catches secrets in the payload and escalates to HITL."),
                  "function guard(payload) {\n  // shu yerga yozing\n}",
                  CODE("function guard(payload) {\n  if (/sk-|ghp_|AKIA/.test(JSON.stringify(payload)))\n    return { status: 'HITL', reason: 'secret leaked' };\n  return { status: 'OK' };\n}")),
        ]
    },
})


TEACHER_GUIDES = {
    "34-dars-ozgaruvchilar-sehri-tanga-hp-va-taymer": """# O'qituvchi uchun qo'llanma · 34-dars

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
""",
    "39-dars-aqlli-dushman-va-pathfinding-bfs-va-astar": """# O'qituvchi uchun qo'llanma · 39-dars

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
""",
    "35-dars-multi-agent-supervisor-va-worker-naqshlari": """# O'qituvchi uchun qo'llanma · 35-dars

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
""",
}


def finalize(spec):
    spec["notes"] = make_notes(spec)
    return spec


if __name__ == "__main__":
    for spec in SPECS:
        folder = compile_lesson(finalize(spec))
        guide = TEACHER_GUIDES.get(spec["slug"])
        if guide:
            with open(os.path.join(folder, "TEACHER_READING.md"), "w", encoding="utf-8") as f:
                f.write(guide)
            print(f"  ✓ Wrote topic-specific TEACHER_READING.md")
