#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""7-dekabr 2026 (Dushanba) · Bugungi 3 kohorta darslari.

10–11-sinf: 80 daqiqali Juftlik blok (33-dars) — Design System muhandisligi
9-sinf:     40 daqiqali Yakka dars (37-dars) — PWA va Service Worker
7–8-sinf:   40 daqiqali Yakka dars (38-dars) — Kiber-Memory va State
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


def P(uz, ru, en, cls="lede"):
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
    return f'<div class="cards-grid" style="grid-template-columns:repeat({cols}, minmax(0, 1fr)); gap:14px;">{"".join(boxes)}</div>'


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


def VARAQA(s1_t, s1_h, s2_t, s2_h, s3_t, s3_h):
    return {
        "sec1_title": tri(*s1_t), "sec1_html": s1_h,
        "sec2_title": tri(*s2_t), "sec2_html": s2_h,
        "sec3_title": tri(*s3_t), "sec3_html": s3_h,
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


SINGLE_TIMES = ["00:00–05:00", "05:00–10:00", "10:00–16:00", "16:00–22:00",
                "22:00–26:00", "26:00–29:00", "29:00–32:00", "32:00–37:00", "37:00–40:00"]


def fix_single_times(pres_path):
    """Compiler default 40-min timings are off; apply the canonical 5/20/10/5 roadmap."""
    with open(pres_path, "r", encoding="utf-8") as f:
        txt = f.read()
    times = iter(SINGLE_TIMES)
    def repl(m):
        return f'data-time="{next(times)}"'
    txt = re.sub(r'data-time="[^"]*"', repl, txt)
    with open(pres_path, "w", encoding="utf-8") as f:
        f.write(txt)


SPECS = []

# ==============================================================================
# 1. 10–11-SINF · 33-DARS (80 MIN) · DESIGN SYSTEM MUHANDISLIGI
# ==============================================================================
SPECS.append({
    "cohort": "10-11-sinf", "week": 13, "lesson_no": 33, "duration": 80,
    "slug": "33-dars-design-system-va-token-muhandisligi",
    "title": tri(
        "Design System Muhandisligi: Tokenlar, Komponentlar va AI bilan Sifat Nazorati",
        "Инженерия дизайн-системы: Токены, Компоненты и AI-контроль качества",
        "Design System Engineering: Tokens, Components & AI-Assisted QA"
    ),
    "lede": tri(
        "Rang va o'lchamlarni kodga tarqatish o'rniga yagona token qatlamidan boshqaring: tema, kontrast va komponentlar bitta manbaga bo'ysunadi.",
        "Вместо разбросанных по коду цветов и размеров — единый слой токенов: тема, контраст и компоненты управляются из одного источника.",
        "Instead of scattering colors and sizes through code, govern them from one token layer: theme, contrast, and components obey a single source."
    ),
    "mission": tri(
        "Token-driven komponent kutubxonasini quring: 3 ta komponent, dark mode, WCAG AA kontrast tekshiruvi va 5 qisimli AI prompti.",
        "Соберите библиотеку компонентов на токенах: 3 компонента, тёмная тема, проверка контраста WCAG AA и промпт из 5 частей.",
        "Build a token-driven component library: 3 components, dark mode, WCAG AA contrast check, and a 5-part AI prompt."
    ),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: ranglar komponent ichida qattiq kodlangan",
                         "Ошибка: цвета жёстко заданы внутри компонентов",
                         "Pitfall: colors hardcoded inside each component"),
            "desc": tri(
                "32-darsda AI API konveyerini yasadik, lekin UI da `#7c3aed` va `14px` har bir faylda takrorlangan. Tema o'zgarganda 40 joyda tahrir qilishga to'g'ri keladi.",
                "На 32-м уроке мы собрали AI-конвейер, но в UI `#7c3aed` и `14px` повторялись в каждом файле. При смене темы править приходится 40 мест.",
                "In Lesson 32 we built the AI pipeline, but `#7c3aed` and `14px` were repeated in every file. Switching themes meant editing 40 places."
            ),
            "code": "/* ❌ Xato: har komponentda qattiq qiymat */\n.card { background: #7c3aed; padding: 14px; }\n.btn  { background: #7c3aed; padding: 14px; }"
        },
        "solution": {
            "title": tri("Oltin yechim: semantik token + var()",
                         "Золотой стандарт: семантический токен + var()",
                         "Golden standard: semantic token + var()"),
            "desc": tri(
                "Rang bir joyda e'lon qilinadi, komponentlar esa faqat ma'noli tokenlarga murojaat qiladi. Tema o'zgarsa bitta qator o'zgaradi.",
                "Цвет объявляется один раз, компоненты ссылаются на семантический токен. Смена темы — правка одной строки.",
                "Color is declared once; components reference a semantic token. A theme switch becomes a one-line change."
            ),
            "code": ":root { --accent: #7c3aed; --pad-card: 14px; }\n.card, .btn { background: var(--accent); padding: var(--pad-card); }\n[data-theme=\"dark\"] { --accent: #a78bfa; }"
        },
        "blitz": tri(
            "CSS o'zgaruvchisini e'lon qilish va o'qish sintaksisini ayting? Javob: `--nom: qiymat;` va `var(--nom)`.",
            "Как объявить и прочитать CSS-переменную? Ответ: `--name: value;` и `var(--name)`.",
            "How do you declare and read a CSS custom property? Answer: `--name: value;` and `var(--name)`."
        ),
        "bridge": tri(
            "O'tgan darsda ma'lumot konveyerini qurdik. Bugun uning ustiga quriladigan interfeysni ham shunday tartibli qilamiz — tokenlar bilan.",
            "На прошлом уроке мы построили конвейер данных. Сегодня так же упорядочим интерфейс над ним — через токены.",
            "Last lesson we engineered the data pipeline. Today we bring the same discipline to the UI layer — with tokens."
        )
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–13:00",
          ("1-MODUL · O'LCHAM MUVOFIQLIGI", "МОДУЛЬ 1 · МАСШТАБ", "MODULE 1 · SCALING PAIN"),
          ("Nega har yangi ekranda interfeys boshqacha ko'rinadi?",
           "Почему каждый новый экран выглядит иначе?",
           "Why does every new screen look slightly different?"),
          ("Kichik loyihada 20 rang yaxshi ishlaydi. 200 komponentda esa izchillik yo'qoladi va tema buziladi.",
           "В маленьком проекте 20 цветов работают. На 200 компонентах согласованность рушится и тема ломается.",
           "Twenty colors work in a small app. At 200 components, consistency collapses and the theme breaks."),
          GRID(3, [
              BOX(("1-Xato", "Ошибка 1", "Pain 1"), ("Takrorlangan qiymatlar", "Дублирование значений", "Duplicated values"),
                  P("`#7c3aed` 40 faylda takrorlanadi; bitta o'zgartirish 40 tahrir demak.",
                    "`#7c3aed` встречается в 40 файлах: одно изменение — 40 правок.",
                    "`#7c3aed` repeats in 40 files; one change means 40 edits.", "p")),
              BOX(("2-Xato", "Ошибка 2", "Pain 2"), ("Tema buzilishi", "Поломка темы", "Theme breakage"),
                  P("Dark mode qo'shganda oq fondli kartalar qoladi, matn ko'rinmay qoladi.",
                    "При добавлении тёмной темы карточки остаются белыми, текст не читается.",
                    "Adding dark mode leaves white cards behind and text becomes unreadable.", "p")),
              BOX(("3-Xato", "Ошибка 3", "Pain 3"), ("Jamoa kelishmovchiligi", "Разнобой в команде", "Team drift"),
                  P("Har dizayner o'zicha `12px` yoki `14px` ishlatadi — mahsulot bir butun bo'lmay qoladi.",
                    "Каждый дизайнер выбирает свои `12px` или `14px` — продукт перестаёт быть цельным.",
                    "Each designer picks their own `12px` or `14px` — the product stops feeling unified.", "p")),
          ])),
        S("Arxitektura|Архитектура|Architecture", "13:00–16:00",
          ("2-MODUL · TOKEN IYERARXIYASI", "МОДУЛЬ 2 · ИЕРАРХИЯ ТОКЕНОВ", "MODULE 2 · TOKEN HIERARCHY"),
          ("Uch qatlamli token tuzilmas: Primitive → Semantic → Component",
           "Трёхслойная система токенов: Primitive → Semantic → Component",
           "Three token layers: Primitive → Semantic → Component"),
          ("Token — bu qiymatga nom berish. Qatlamlar qiymatni ma'noga, ma'noni esa komponentga bog'laydi.",
           "Токен — это имя для значения. Слои связывают значение со смыслом, а смысл — с компонентом.",
           "A token is a name for a value. Layers connect raw value to meaning, and meaning to a component."),
          GRID(3, [
              BOX(("Qatlam 1", "Слой 1", "Layer 1"), ("Primitive", "Primitive", "Primitive"),
                  CODE("--violet-600: #7c3aed;\n--space-4: 14px;\n--radius-md: 12px;")),
              BOX(("Qatlam 2", "Слой 2", "Layer 2"), ("Semantic", "Semantic", "Semantic"),
                  CODE("--accent: var(--violet-600);\n--pad-card: var(--space-4);\n--surface: #ffffff;")),
              BOX(("Qatlam 3", "Слой 3", "Layer 3"), ("Component", "Component", "Component"),
                  CODE(".card {\n  background: var(--surface);\n  padding: var(--pad-card);\n}")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "16:00–19:00",
          ("3-MODUL · KOMPONENT API", "МОДУЛЬ 3 · API КОМПОНЕНТА", "MODULE 3 · COMPONENT API"),
          ("Komponent — bu kichik, oldindan aytib bo'ladigan quti",
           "Компонент — маленький предсказуемый блок",
           "A component is a small, predictable box"),
          ("Yagona mas'uliyat: komponent faqat o'z ko'rinishiga javob beradi, ma'lumotni tashqaridan oladi.",
           "Единственная ответственность: компонент отвечает только за свой вид и получает данные снаружи.",
           "Single responsibility: a component owns only its appearance and receives data from outside."),
          GRID(2, [
              BOX(("Yaxshi", "Хорошо", "Good"), ("Props va variantlar", "Props и варианты", "Props & variants"),
                  CODE("function Badge({ label, tone = 'neutral' }) {\n  return `<span class=\"badge badge--${tone}\">${label}</span>`;\n}")),
              BOX(("Yomon", "Плохо", "Bad"), ("Ichki biznes mantiq", "Бизнес-логика внутри", "Internal business logic"),
                  CODE("function Badge({ user }) {\n  // ❌ ichida API chaqiruv va hisob-kitob\n  const v = fetch('/api/' + user.id);\n}")),
          ])),
        S("Tizim|Система|System", "19:00–22:00",
          ("4-MODUL · TEMA VA KONTRAST", "МОДУЛЬ 4 · ТЕМА И КОНТРАСТ", "MODULE 4 · THEME & CONTRAST"),
          ("Dark mode — bu ikkinchi dizayn emas, tokenlarning ikkinchi to'plami",
           "Тёмная тема — не второй дизайн, а второй набор токенов",
           "Dark mode is not a second design — it is a second token set"),
          ("Struktura o'zgarmaydi; faqat semantik qiymatlar almashadi. WCAG AA uchun matn/fon kontrasti kamida 4.5:1.",
           "Структура не меняется — меняются только семантические значения. Для WCAG AA контраст текста и фона ≥ 4.5:1.",
           "Structure stays fixed; only semantic values change. WCAG AA requires at least 4.5:1 text-to-background contrast."),
          GRID(2, [
              BOX(("Mexanizm", "Механизм", "Mechanism"), ("Tema almashinuvi", "Переключение темы", "Theme switch"),
                  CODE(":root { --surface: #ffffff; --ink: #0f172a; }\n[data-theme=\"dark\"] {\n  --surface: #0b1120;\n  --ink: #e2e8f0;\n}")),
              BOX(("Tekshiruv", "Проверка", "Verification"), ("Kontrast hisobi", "Расчёт контраста", "Contrast math"),
                  CODE("const L = (c) => { /* sRGB → luminance */ };\nconst ratio = (L1, L2) =>\n  (Math.max(L1,L2) + 0.05) / (Math.min(L1,L2) + 0.05);\n// AA: ratio >= 4.5")),
          ])),
        S("Xavfsizlik|Безопасность|Safety", "22:00–25:00",
          ("5-MODUL · FOYDALANUVCHANLIK", "МОДУЛЬ 5 · ДОСТУПНОСТЬ", "MODULE 5 · ACCESSIBILITY"),
          ("Chiroyli interfeys — hamma uchun ishlashi kerak",
           "Красивый интерфейс должен работать для всех",
           "A beautiful interface must work for everyone"),
          ("Noto'g'ri rang kontrasti, kichik bosish maydoni va klaviatura fokusining yo'qligi eng ko'p uchraydigan kamchiliklar.",
           "Недостаточный контраст, слишком маленькая область нажатия и отсутствие фокуса клавиатуры — самые частые дефекты.",
           "Weak contrast, tiny hit targets, and missing keyboard focus are the most common defects."),
          UL([
              ("Klaviatura: barcha tugmalar Tab bilan yetib boriladigan bo'lishi shart",
               "Клавиатура: все кнопки должны достигаться клавишей Tab",
               "Keyboard: every control must be reachable with Tab"),
              ("Fokus: `:focus-visible` bilan aniq ko'rinish berish, `outline: none` taqiqlanadi",
               "Фокус: явный стиль через `:focus-visible`, запрет `outline: none`",
               "Focus: visible `:focus-visible` ring, never `outline: none`"),
              ("Sensor: bosish maydoni kamida 44×44 px (Smartboard va mobil)",
               "Сенсор: область нажатия не менее 44×44 px (Smartboard и мобильный)",
               "Touch: minimum 44×44 px hit target for smartboards and phones"),
              ("Ma'no: ikonka faqat SVG bo'lishi, `aria-label` bilan tavsiflanishi kerak",
               "Смысл: иконка только SVG, с описанием через `aria-label`",
               "Meaning: icons must be inline SVG described with `aria-label`"),
          ])),
        S("Vibecoding|Вайбкодинг|Vibecoding", "25:00–30:00",
          ("6-MODUL · AI BILAN ISHLASH", "МОДУЛЬ 6 · РАБОТА С AI", "MODULE 6 · WORKING WITH AI"),
          ("5 qisimli prompt: AI dan barqaror komponent olish retsepti",
           "Промпт из 5 частей: рецепт стабильного компонента от AI",
           "The 5-part prompt: a recipe for stable AI-generated components"),
          ("「Yoz」 degani yetarli emas. Rol, kontekst, cheklov, chiqish formati va test talabini alohida yozing.",
           "Одного «напиши» недостаточно. Отдельно укажите роль, контекст, ограничения, формат вывода и тесты.",
           "'Just write it' is not enough. Specify role, context, constraints, output format, and tests separately."),
          GRID(2, [
              BOX(("Struktura", "Структура", "Structure"), ("Prompt shabloni", "Шаблон промпта", "Prompt template"),
                  CODE("1. Rol: senior frontend muhandis\n2. Kontekst: token-based design system\n3. Cheklov: inline SVG, 44px target, WCAG AA\n4. Chiqish: bitta HTML fayl + CSS tokenlar\n5. Test: dark mode + keyboard + kontrast")),
              BOX(("Natija", "Результат", "Result"), ("Nima talab qilish kerak", "Что требовать", "What to demand"),
                  UL([
                      ("Hech qanday hard-coded rang yo'q", "Ни одного жёстко заданного цвета", "Zero hardcoded colors"),
                      ("Barcha matn data-ru/data-en bilan", "Весь текст с data-ru/data-en", "All text carries data-ru/data-en"),
                      ("Tema bitta o'zgaruvchi bilan almashadi", "Тема меняется одной переменной", "Theme flips with one variable"),
                  ])),
          ])),
        S("Sifat|Качество|Quality", "30:00–35:00",
          ("7-MODUL · AVTOMATLASHTIRILGAN NAZORAT", "МОДУЛЬ 7 · АВТОКОНТРОЛЬ", "MODULE 7 · AUTOMATED QA"),
          ("Design system ni qo'lda emas, qoida bilan himoya qiling",
           "Защитите дизайн-систему правилами, а не ручной проверкой",
           "Protect the design system with rules, not manual review"),
          ("Token lint, kontrast hisobi va lokalizatsiya auditi — hammasi commit oldidan ishlaydigan tekshiruvlar.",
           "Token-lint, расчёт контраста и аудит локализации — проверки, запускаемые перед коммитом.",
           "Token lint, contrast math, and localization audit are checks that run before commit."),
          GRID(3, [
              BOX(("Qoida 1", "Правило 1", "Rule 1"), ("Token lint", "Token-lint", "Token lint"),
                  P("Kodda `#` yoki `px` bilan yozilgan rang/qator topilsa, build to'xtaydi.",
                    "Если в коде найден цвет или размер через `#` или `px`, сборка останавливается.",
                    "If a color or raw `px` value is found in code, the build fails.", "p")),
              BOX(("Qoida 2", "Правило 2", "Rule 2"), ("Contrast gate", "Contrast gate", "Contrast gate"),
                  P("Har bir matn/fon juftligi 4.5:1 dan past bo'lsa, QA qizil chiroq yoqadi.",
                    "Каждая пара текст/фон ниже 4.5:1 включает красный индикатор QA.",
                    "Any text/background pair below 4.5:1 turns the QA indicator red.", "p")),
              BOX(("Qoida 3", "Правило 3", "Rule 3"), ("i18n audit", "i18n audit", "i18n audit"),
                  P("Har bir matn elementida data-ru va data-en bo'lishi shart; bo'sh qolishga yo'l qo'yilmaydi.",
                    "Каждый текстовый элемент обязан иметь data-ru и data-en; пустоты быть не должно.",
                    "Every text element must carry data-ru and data-en; blanks are never allowed.", "p")),
          ])),
        S("Peer Review|Взаимопроверка|Peer Review", "35:00–38:00",
          ("JUFTLIKDA NAZORAT · 7 DAQIQA", "ПРОВЕРКА В ПАРАХ · 7 МИНУТ", "PAIR AUDIT · 7 MINUTES"),
          ("Partadoshingizning token tizimini uchta hujumga uchrating",
           "Проверьте систему токенов напарника тремя атаками",
           "Stress-test your partner's token system with three attacks"),
          ("Juftliklar o'rin almashadi: biringiz auditor, ikkinchingiz muallif. Natija qayd etiladi.",
           "Пары меняются местами: один аудитор, другой автор. Результат фиксируется.",
           "Pairs swap seats: one acts as auditor, the other as author. Findings are recorded."),
          GRID(3, [
              BOX(("Test 1", "Тест 1", "Test 1"), ("Tema o'zgarishi", "Смена темы", "Theme flip"),
                  P("Dark mode ni yoqing: qaysi komponentda oq fond yoki ko'rinmaydigan matn qoldi?",
                    "Включите тёмную тему: где остался белый фон или невидимый текст?",
                    "Toggle dark mode: which component still has a white surface or invisible text?", "p")),
              BOX(("Test 2", "Тест 2", "Test 2"), ("Qattiq qiymat ovu", "Охота на хардкод", "Hardcode hunt"),
                  P("CSS da `#` yoki `px` qoldiqlarini toping va ularni tokenlarga o'tkazing.",
                    "Найдите остатки `#` или `px` и замените их токенами.",
                    "Find leftover `#` or `px` literals and replace them with tokens.", "p")),
              BOX(("Test 3", "Тест 3", "Test 3"), ("Klaviatura sinovi", "Тест клавиатуры", "Keyboard test"),
                  P("Faqat Tab va Enter bilan barcha komponentlarga yetib boring.",
                    "Достигните всех компонентов только клавишами Tab и Enter.",
                    "Reach every component using only Tab and Enter.", "p")),
          ])),
        S("Taqdimot|Демонстрация|Showcase", "38:00–40:00",
          ("JONLI DEMO · ENG YAXSHI TIZIM", "ЖИВОЙ ДЕМО · ЛУЧШАЯ СИСТЕМА", "LIVE DEMO · BEST SYSTEM"),
          ("Katta ekranda: ikki jamoa o'z design system ini himoya qiladi",
           "На большом экране: две команды защищают свою систему",
           "On the big screen: two teams defend their design system"),
          ("Har juftlik 60 soniyada theme switch, contrast va token eksportini ko'rsatadi.",
           "Каждая пара за 60 секунд показывает смену темы, контраст и экспорт токенов.",
           "Each pair has 60 seconds to demo theme switching, contrast, and token export."),
          UL([
              ("1-demo: eng toza token iyerarxiyasi va komponent API",
               "1-демо: самая чистая иерархия токенов и API компонентов",
               "Demo 1: cleanest token hierarchy and component API"),
              ("2-demo: eng yaxshi kontrast va a11y yechimi",
               "2-демо: лучший контраст и решение по доступности",
               "Demo 2: best contrast and accessibility solution"),
          ])),
    ],
    "quiz": {
        "question": tri(
            "Qaysi yondashuv dark mode da ham buzilmaydi?",
            "Какой подход не ломается при переключении тёмной темы?",
            "Which approach survives a dark-mode switch intact?"
        ),
        "options": [
            tri("Har komponentda alohida `#ffffff` yozish", "Прописать `#ffffff` в каждом компоненте", "Hardcode `#ffffff` in every component", False),
            tri("Semantik tokenlar + `var()` orqali bitta manba", "Семантические токены + `var()` как единый источник", "Semantic tokens + `var()` from one source", True),
            tri("Faqat JavaScript bilan fonda rang berish", "Задавать цвет фона только через JavaScript", "Set background colors only via JavaScript", False),
        ],
        "reveal": tri(
            "To'g'ri javob: B. Semantik token bitta joyda e'lon qilinadi, tema o'zgarganda faqat uning qiymati almashadi — komponent kodi tegmaysiz qoladi.",
            "Правильный ответ: B. Семантический токен объявлен один раз; при смене темы меняется только его значение, код компонента не трогается.",
            "Correct answer: B. A semantic token is declared once; a theme change swaps only its value while component code stays untouched."
        )
    },
    "practice": {
        "title": tri("25 Daqiqalik Arena: Token Studio", "25-Минутная Арена: Token Studio", "25-Minute Arena: Token Studio"),
        "task": tri(
            "studio/index.html da 3 ta komponentni tokenlar bilan quring, dark mode va kontrast tekshiruvidan o'ting.",
            "В studio/index.html соберите 3 компонента на токенах, пройдите проверку тёмной темы и контраста.",
            "In studio/index.html build 3 token-driven components, then pass the dark-mode and contrast checks."
        ),
        "time_min": 25,
        "app_url": "studio/index.html",
        "app_label": tri("Design Token Studioni ochish →", "Открыть Token Studio →", "Open Token Studio →"),
        "steps": [
            tri("Primitive va semantik tokenlarni e'lon qiling", "Объявите primitive и семантические токены", "Declare primitive and semantic tokens"),
            tri("Button, Card va Badge komponentlarini faqat var() bilan yozing", "Напишите Button, Card и Badge только через var()", "Write Button, Card, and Badge using only var()"),
            tri("Dark mode ni yoqib, kontrast 4.5:1 ekanini tasdiqlang", "Включите тёмную тему и подтвердите контраст ≥ 4.5:1", "Toggle dark mode and confirm contrast ≥ 4.5:1"),
            tri("Tokenlarni CSS sifatida eksport qilib, juftingizga yuboring", "Экспортируйте токены в CSS и отправьте напарнику", "Export tokens as CSS and send them to your partner"),
        ]
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): Primitive → Semantic → Component qatlamlari bilan 3 ta token va 2 ta komponent yozing.",
                     "1-й уровень (4 балла): 3 токена и 2 компонента по слоям Primitive → Semantic → Component.",
                     "Tier 1 (4 pts): write 3 tokens and 2 components across Primitive → Semantic → Component layers."),
        "tier2": tri("2-Daraja (4 ball): Dark mode qo'shing, barcha qiymatlar var() orqali o'qilsin, 44px sensor maydoni va focus ring mavjud bo'lsin.",
                     "2-й уровень (4 балла): добавьте тёмную тему, все значения через var(), область 44px и видимый focus ring.",
                     "Tier 2 (4 pts): add dark mode, read every value via var(), and include 44px targets and a focus ring."),
        "tier3": tri("3-Daraja (2 ball): Kontrast hisoblovchi funksiya va token-lint qoidasi yozing; hardcoded qiymat qolmasligini isbotlang.",
                     "3-й уровень (2 балла): функция расчёта контраста и правило token-lint, доказывающее отсутствие хардкода.",
                     "Tier 3 (2 pts): implement a contrast calculator and a token-lint rule proving no hardcoded values remain.")
    },
    "varaqa": VARAQA(
        ("TOKEN IYERARXIYASI", "ИЕРАРХИЯ ТОКЕНОВ", "TOKEN HIERARCHY"),
        '<div class="box-grid"><div class="box"><h4 data-ru="Примитивный слой" data-en="Primitive layer">Primitive qatlam</h4>'
        '<p data-ru="Запишите 3 исходных значения для цвета, отступа и радиуса." data-en="Write 3 raw values for color, spacing, and radius.">Rang, masofa va radius uchun 3 ta xom qiymat yozing.</p>'
        '<div class="write-line"></div><div class="write-line"></div></div>'
        '<div class="box"><h4 data-ru="Семантический слой" data-en="Semantic layer">Semantik qatlam</h4>'
        '<p data-ru="Дайте исходным значениям осмысленные имена и свяжите их через var()." data-en="Give raw values meaningful names and bind them with var().">Xom qiymatlarga ma\'noli nomlar bering va var() bilan bog\'lang.</p>'
        '<div class="write-line"></div><div class="write-line"></div></div></div>',
        ("KOD TAHLILI", "АНАЛИЗ КОДА", "CODE ANALYSIS"),
        '<div class="code-snippet">/* Xatoni toping: tema o\'zgarganda nima buziladi? */\n.card { background: #7c3aed; padding: 14px; }\n.btn  { background: #7c3aed; padding: 14px; }</div>'
        '<p data-ru="Объясните ошибку и запишите исправленную версию с токенами." data-en="Explain the defect and write the corrected token-based version.">Xatoni tushuntiring va tokenlarga o\'tkazilgan to\'g\'ri versiyasini yozing.</p>'
        '<div class="write-line"></div><div class="write-line"></div>',
        ("AMALIY LABORATORIYA", "ПРАКТИЧЕСКАЯ ЛАБОРАТОРИЯ", "HANDS-ON LAB"),
        '<div class="box"><p data-ru="Создайте 3 компонента: примитивные и семантические токены, тёмную тему и проверку WCAG AA." data-en="Build 3 components with primitive and semantic tokens, dark mode, and a WCAG AA check.">3 ta komponent yarating: primitive va semantik tokenlar, dark mode va WCAG AA tekshiruvi.</p>'
        '<div class="write-line"></div><div class="write-line"></div><div class="write-line"></div>'
        '<p data-ru="Отношение контраста: ________  ·  Требование AA: 4.5:1" data-en="Contrast ratio: ________  ·  AA requirement: 4.5:1">Kontrast nisbati: ________  ·  AA talabi: 4.5:1</p></div>',
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("Uch qatlamli token", "Трёхслойный токен", "Three-layer token"),
                  ("Primitive → Semantic → Component bog'lanishini CSS o'zgaruvchilari bilan yozing.",
                   "Запишите связь Primitive → Semantic → Component на CSS-переменных.",
                   "Write the Primitive → Semantic → Component chain using CSS custom properties."),
                  "--violet-600: ;\n--accent: var(--...);\n.card { background: var(--...); }",
                  '<pre><code>--violet-600: #7c3aed;\n--accent: var(--violet-600);\n.card { background: var(--accent); }</code></pre>'),
            VTASK(("2-Topshiriq · Amaliy Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("Dark mode va fokus", "Тёмная тема и фокус", "Dark mode & focus"),
                  ("data-theme=\"dark\" uchun semantik tokenlarni qayta aniqlang va :focus-visible ring qo'shing.",
                   "Переопределите семантические токены для data-theme=\"dark\" и добавьте :focus-visible ring.",
                   "Redefine semantic tokens for data-theme=\"dark\" and add a :focus-visible ring."),
                  '[data-theme="dark"] {\n  /* sizning tokenlaringiz */\n}',
                  '<pre><code>[data-theme="dark"] {\n  --surface: #0b1120;\n  --ink: #e2e8f0;\n}\n:focus-visible { outline: 2px solid var(--accent); }</code></pre>'),
            VTASK(("3-Topshiriq · Kiber-Chaqiruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Kontrast va token-lint", "Контраст и token-lint", "Contrast & token-lint"),
                  ("Ikkita rang uchun WCAG nisbatini hisoblaydigan contrast(el, bg) va hardcoded ranglarni topadigan lint qoidasini yozing.",
                   "Напишите contrast(el, bg) для расчёта отношения WCAG и правило lint, находящее захардкоженные цвета.",
                   "Write contrast(el, bg) computing the WCAG ratio and a lint rule detecting hardcoded colors."),
                  "function contrast(fg, bg) {\n  // sRGB → luminance → ratio\n}",
                  '<pre><code>function lum(hex) { /* sRGB normalize + gamma */ }\nfunction contrast(fg, bg) {\n  const a = lum(fg), b = lum(bg);\n  return (Math.max(a,b) + 0.05) / (Math.min(a,b) + 0.05);\n}\n// lint: /#[0-9a-f]{3,8}/i kodda qolmasligi kerak</code></pre>'),
        ]
    },
    "notes": [
        N("Titul va Maqsad", "32-darsda AI konveyerini qurdik. Bugun uning ustidagi interfeysni ham muhandislik tartibiga solamiz.", "10 ballik rubrikani e'lon qiling.",
          "Титул и Цель", "На 32-м уроке мы собрали AI-конвейер. Сегодня интерфейс над ним тоже проектируем инженерно.", "Объявите цели и шкалу.",
          "Title & Goal", "Lesson 32 engineered the AI pipeline. Today the UI above it gets the same discipline.", "Announce deliverables."),
        N("Uy Vazifasi Tahlili", "Ranglar 40 faylda takrorlangan — tema o'zgarsa hamma joyga tahrir kerak.", "Blitz da --nom va var(--nom) ni so'rang.",
          "Разбор Д/З", "Цвет повторяется в 40 файлах — смена темы требует правок везде.", "Спросите блиц про --name и var().",
          "HW Autopsy", "Colors repeated in 40 files make a theme switch painful.", "Ask the blitz on --name / var()."),
        N("Muammo", "3 ta og'riq nuqtasini hayotiy misol bilan tushuntiring: takror, tema, jamoa.", "So'rov: nega 200 komponentda izchillik buziladi?",
          "Проблема", "Объясните 3 боли на реальных примерах: дубли, тема, команда.", "Спросите, почему рушится согласованность.",
          "Problem", "Explain 3 pains with real examples: duplication, theme, team drift.", "Ask why consistency fails at scale."),
        N("Token Iyerarxiyasi", "Primitive qiymat, Semantic ma'no, Component foydalanish. 3 qatorli kodni doskada yozing.", "Har qatlamning vazifasini alohida ayting.",
          "Иерархия Токенов", "Primitive — значение, Semantic — смысл, Component — применение.", "Запишите 3 строки кода на доске.",
          "Token Hierarchy", "Primitive = value, Semantic = meaning, Component = usage.", "Write a 3-line example."),
        N("Komponent API", "Props orqali ma'lumot olish; komponent ichida API chaqiruv qilmaslik kerak.", "Yaxshi va yomon kodni solishtiring.",
          "API Компонента", "Данные через props; не вызывать API внутри компонента.", "Сравните два примера кода.",
          "Component API", "Pass data via props; never fetch inside a presentational component.", "Contrast good vs bad code."),
        N("Tema va Kontrast", "Tema faqat semantik qiymatni almashtiradi. 4.5:1 qoidasini eslating.", "Dark mode ni jonli yoqing.",
          "Тема и Контраст", "Тема меняет только семантические значения. Напомните порог 4.5:1.", "Переключите тему вживую.",
          "Theme & Contrast", "Theme swaps only semantic values. Remember the 4.5:1 threshold.", "Flip the theme live."),
        N("Foydalanuvchanlik", "Tab, focus-visible, 44px va SVG ikonkalar — 4 ta qoida.", "Klaviatura bilan sinov ko'rsating.",
          "Доступность", "Tab, focus-visible, 44px и SVG-иконки — 4 правила.", "Покажите тест клавиатуры.",
          "Accessibility", "Tab, focus-visible, 44px targets, and SVG icons — four rules.", "Run a keyboard test."),
        N("5 Qisimli Prompt", "Rol, kontekst, cheklov, format va test — AI dan barqaror natija uchun.", "Prompt shablonini o'qing.",
          "Промпт из 5 Частей", "Роль, контекст, ограничения, формат и тесты — стабильный результат от AI.", "Зачитайте шаблон.",
          "5-Part Prompt", "Role, context, constraints, output format, tests — stable AI output.", "Read the template aloud."),
        N("Sifat Nazorati", "Token-lint, contrast gate va i18n audit — commit oldidan ishlaydi.", "Har bir qoidani qisqa namoyish qiling.",
          "Контроль Качества", "Token-lint, contrast gate и i18n-аудит работают до коммита.", "Кратко покажите каждое правило.",
          "Quality Gates", "Token lint, contrast gate, and i18n audit run before commit.", "Briefly demo each rule."),
        N("Peer Review", "Juftliklar 3 ta hujum o'tkazadi: tema, xardkod, klaviatura.", "7 daqiqa bering va natijani yozing.",
          "Взаимопроверка", "Пары проводят 3 атаки: тема, хардкод, клавиатура.", "Дайте 7 минут и запишите находки.",
          "Peer Review", "Pairs run 3 attacks: theme, hardcode, keyboard.", "Allocate 7 minutes and record findings."),
        N("Jonli Demo", "2 juftlik 60 soniyada theme, contrast va eksportni ko'rsatadi.", "Yaxshi yechimlarni maqtang.",
          "Живой Демо", "2 пары за 60 секунд показывают тему, контраст и экспорт.", "Отметьте лучшие решения.",
          "Live Showcase", "2 pairs demo theme, contrast, and token export in 60 seconds.", "Praise strong solutions."),
        N("Kiber-Quiz", "Semantik token + var() to'g'ri javob ekanini muhokama qiling.", "Fix ni javoblardan keyin bosing.",
          "Кибер-Квиз", "Обсудите, почему семантический токен + var() — верный ответ.", "Нажмите Fix после обсуждения.",
          "Cyber Quiz", "Discuss why semantic tokens + var() is the correct answer.", "Reveal Fix after discussion."),
        N("25 Minutlik Arena", "Taymer! Studio da 3 komponent, dark mode, 4.5:1 va eksport.", "Taymerni yoqing va yordam bering.",
          "Арена 25 Минут", "Таймер! 3 компонента, тёмная тема, 4.5:1 и экспорт в студии.", "Запустите таймер и помогайте.",
          "25-Min Arena", "Timer! Build 3 components, dark mode, 4.5:1, and export in the studio.", "Start timer and assist."),
        N("Uy Vazifasi", "3 daraja (4+4+2) va vazifa.html dagi mashqlarni tushuntiring.", "Darsni yakunlang.",
          "Домашнее Задание", "Объясните 3 уровня (4+4+2) и задания в vazifa.html.", "Подведите итоги.",
          "Homework", "Explain the 3 tiers (4+4+2) and the vazifa.html exercises.", "Wrap up class."),
    ]
})

# ==============================================================================
# 2. 9-SINF · 37-DARS (40 MIN) · PWA VA SERVICE WORKER
# ==============================================================================
SPECS.append({
    "cohort": "9-sinf", "week": 13, "lesson_no": 37, "duration": 40,
    "slug": "37-dars-pwa-va-service-worker",
    "title": tri("PWA Asoslari: Service Worker va Offline Kesh",
                 "Основы PWA: Service Worker и Offline-кэш",
                 "PWA Basics: Service Workers & Offline Cache"),
    "lede": tri("Ilova internetsiz ham ochilishi kerak: manifest, Service Worker va kesh strategiyasi — bitta 40 daqiqalik ko'nikma.",
                "Приложение должно открываться без интернета: manifest, Service Worker и стратегия кэша — один навык за 40 минут.",
                "An app should open without internet: manifest, Service Worker, and a cache strategy — one 40-minute skill."),
    "mission": tri("Service Worker hayot tsiklini tushunib, Cache First strategiyasini qo'llang va offline rejimda ishlaydigan ilova yarating.",
                   "Поймите жизненный цикл Service Worker, примените стратегию Cache First и соберите приложение, работающее офлайн.",
                   "Understand the Service Worker lifecycle, apply Cache First, and build an app that works offline."),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: faqat submit da tekshirish", "Ошибка: проверка только по submit", "Pitfall: validation only on submit"),
            "desc": tri("36-darsda oninput va trim() ni o'rgandik. Ammo tarmoq uzilib qolsa, forma ham, sahifa ham butunlay yo'qoladi.",
                        "На 36-м уроке мы изучили oninput и trim(). Но при потере сети исчезают и форма, и вся страница.",
                        "Lesson 36 taught oninput and trim(). Yet when the network drops, the form and the whole page disappear."),
            "code": "// ❌ Xato: tarmoqqa to'liq bog'liqlik\nfetch('/api/order') // offline da xatolik"
        },
        "solution": {
            "title": tri("Oltin yechim: keshlash va fallback", "Золотой стандарт: кэш и fallback", "Golden standard: cache & fallback"),
            "desc": tri("Ilova qobig'i (HTML/CSS/JS) oldindan keshlanadi. Tarmoq bo'lmasa, Service Worker keshdan javob qaytaradi.",
                        "Оболочка приложения (HTML/CSS/JS) кэшируется заранее. Без сети Service Worker отвечает из кэша.",
                        "The app shell (HTML/CSS/JS) is precached. With no network, the Service Worker responds from cache."),
            "code": "// ✅ Offline ham ishlaydi\nself.addEventListener('fetch', e => {\n  e.respondWith(caches.match(e.request)\n    .then(r => r || fetch(e.request)));\n});"
        },
        "blitz": tri("Service Worker qaysi hodisada o'rnatiladi? Javob: `install` hodisasida.",
                     "В каком событии устанавливается Service Worker? Ответ: событие `install`.",
                     "Which event installs a Service Worker? Answer: the `install` event."),
        "bridge": tri("Forma endi to'g'ri tekshiriladi. Keyingi qadam — tarmoq o'chganda ham ishlash: PWA.",
                      "Форма теперь проверяется верно. Следующий шаг — работа без сети: PWA.",
                      "The form now validates correctly. Next step: keep working without a network — PWA.")
    },
    "slides": [
        S("Muammo|Проблема|Problem", "10:00–16:00",
          ("1-MODUL · ONLINE BO'LISH XAVFI", "МОДУЛЬ 1 · ЗАВИСИМОСТЬ ОТ СЕТИ", "MODULE 1 · NETWORK DEPENDENCY"),
          ("Internet o'chganda foydalanuvchi nima ko'radi?", "Что видит пользователь без интернета?", "What does a user see when the network drops?"),
          ("Oddiy veb-sahifa tarmoqsiz ochilmaydi. Bu real muammo: metro, samolyot, zaif Wi-Fi.",
           "Обычная страница без сети не открывается. Это реальная проблема: метро, самолёт, слабый Wi-Fi.",
           "A normal page cannot open offline. This is a real problem: metro, plane, weak Wi-Fi."),
          GRID(2, [
              BOX(("Holat 1", "Случай 1", "Case 1"), ("Metro", "Метро", "Metro"),
                  P("Tunnelga kirganda buyurtma formasi yo'qoladi va kiritilgan ma'lumotlar o'chadi.",
                    "В туннеле форма заказа исчезает, введённые данные теряются.",
                    "Entering a tunnel kills the booking form and loses entered data.", "p")),
              BOX(("Holat 2", "Случай 2", "Case 2"), ("Zaif Wi-Fi", "Слабый Wi-Fi", "Weak Wi-Fi"),
                  P("Har safar sahifa ochilganda bir necha MB resurs qayta yuklanadi — vaqt va trafik ketadi.",
                    "При каждом открытии загружаются заново несколько МБ ресурсов — время и трафик.",
                    "Every open re-downloads megabytes of assets — wasting time and bandwidth.", "p")),
          ])),
        S("Arxitektura|Архитектура|Architecture", "16:00–22:00",
          ("2-MODUL · PWA USTUNLARI", "МОДУЛЬ 2 · ТРИ СТОЛПА PWA", "MODULE 2 · THREE PILLARS"),
          ("PWA = Manifest + Service Worker + HTTPS",
           "PWA = Manifest + Service Worker + HTTPS",
           "PWA = Manifest + Service Worker + HTTPS"),
          ("Manifest ilovani o'rnatishga ruxsat beradi, Service Worker esa tarmoq so'rovlarini boshqaradi.",
           "Manifest позволяет установить приложение, а Service Worker управляет сетевыми запросами.",
           "The manifest enables installability; the Service Worker intercepts and controls network requests."),
          UL([
              ("manifest.json: nom, ikonka, start_url va display: standalone",
               "manifest.json: имя, иконка, start_url и display: standalone",
               "manifest.json: name, icons, start_url, and display: standalone"),
              ("Service Worker: install → activate → fetch hayot tsikli",
               "Service Worker: жизненный цикл install → activate → fetch",
               "Service Worker: lifecycle install → activate → fetch"),
              ("HTTPS: ishlab chiqarishda Service Worker faqat xavfsiz kontekstda ishlaydi",
               "HTTPS: в проде Service Worker работает только в безопасном контексте",
               "HTTPS: in production Service Workers require a secure context"),
          ])),
        S("Tizim|Система|System", "22:00–26:00",
          ("3-MODUL · KESH STRATEGIYALARI", "МОДУЛЬ 3 · СТРАТЕГИИ КЭША", "MODULE 3 · CACHE STRATEGIES"),
          ("Qaysi strategiya qaysi resurs uchun?", "Какая стратегия для какого ресурса?", "Which strategy for which resource?"),
          ("App shell uchun Cache First, jonli API uchun Network First, tasvirlar uchun Stale While Revalidate.",
           "Для оболочки — Cache First, для живого API — Network First, для изображений — Stale While Revalidate.",
           "Use Cache First for the app shell, Network First for live APIs, Stale While Revalidate for images."),
          GRID(3, [
              BOX(("App Shell", "Оболочка", "App shell"), ("Cache First", "Cache First", "Cache First"),
                  P("Avval keshdan oladi, yo'q bo'lsa tarmoqqa boradi. HTML/CSS/JS uchun.",
                    "Сначала из кэша, затем сеть. Для HTML/CSS/JS.",
                    "Check cache first, then network. For HTML/CSS/JS.", "p")),
              BOX(("API", "API", "API"), ("Network First", "Network First", "Network First"),
                  P("Avval tarmoq, uzilishda kesh. Narx va buyurtma ma'lumotlari uchun.",
                    "Сначала сеть, при отказе — кэш. Для цен и заказов.",
                    "Try network first, fall back to cache. For prices and orders.", "p")),
              BOX(("Rasmlar", "Изображения", "Images"), ("Stale While Revalidate", "Stale While Revalidate", "Stale While Revalidate"),
                  P("Keshni darhol ko'rsatadi, fonda yangilaydi. Fotosuratlar uchun.",
                    "Сразу показывает кэш и обновляет в фоне. Для фотографий.",
                    "Show cached copy instantly and refresh in background. For photos.", "p")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "26:00–29:00",
          ("4-MODUL · MINIMAL Kod", "МОДУЛЬ 4 · МИНИМАЛЬНЫЙ КОД", "MODULE 4 · MINIMAL CODE"),
          ("Ro'yxatdan o'tish va fetch tutish — ikta asosiy kod bo'lagi",
           "Регистрация и перехват fetch — два основных блока кода",
           "Registration and fetch interception — two core code blocks"),
          ("Service Worker alohida fayl ochadi, sahifa esa uni register qiladi. Keyin barcha so'rovlar uning ichidan o'tadi.",
           "Service Worker живёт в отдельном файле, страница его регистрирует. Затем все запросы идут через него.",
           "The Service Worker lives in a separate file; the page registers it, then all requests pass through it."),
          GRID(2, [
              BOX(("Sahifa", "Страница", "Page"), ("Register", "Register", "Register"),
                  CODE("if ('serviceWorker' in navigator) {\n  navigator.serviceWorker\n    .register('/sw.js');\n}")),
              BOX(("sw.js", "sw.js", "sw.js"), ("Install + Fetch", "Install + Fetch", "Install + Fetch"),
                  CODE("self.addEventListener('install', e => {\n  e.waitUntil(caches.open('v1')\n    .then(c => c.addAll(['/', '/app.css'])));\n});\nself.addEventListener('fetch', e => {\n  e.respondWith(caches.match(e.request)\n    .then(r => r || fetch(e.request)));\n});")),
          ])),
    ],
    "quiz": {
        "question": tri("App shell (HTML/CSS/JS) uchun qaysi kesh strategiyasi to'g'ri?",
                        "Какая стратегия кэша верна для оболочки приложения (HTML/CSS/JS)?",
                        "Which cache strategy is correct for the app shell (HTML/CSS/JS)?"),
        "options": [
            tri("Cache First — avval kesh, keyin tarmoq", "Cache First — сначала кэш, затем сеть", "Cache First — cache, then network", True),
            tri("Faqat Network First", "Только Network First", "Network First only", False),
            tri("Hech qanday kesh", "Никакого кэша", "No cache at all", False),
        ],
        "reveal": tri("To'g'ri javob: A. App shell o'zgarmaydi, shuning uchun keshdan darhol o'qish eng tez va offline da ishlaydi.",
                      "Правильный ответ: A. Оболочка редко меняется, поэтому чтение из кэша быстрее и работает офлайн.",
                      "Correct answer: A. The app shell rarely changes, so reading from cache is fastest and works offline.")
    },
    "practice": {
        "title": tri("Mini-Arena: PWA Lifecycle Studio", "Мини-Арена: PWA Lifecycle Studio", "Mini-Arena: PWA Lifecycle Studio"),
        "task": tri("Studio da install → activate → fetch bosqichlarini bosing, strategiya tanlang va offline rejimni sinang.",
                    "В студии нажмите install → activate → fetch, выберите стратегию и проверьте офлайн-режим.",
                    "In the studio click install → activate → fetch, pick a strategy, and test offline mode."),
        "time_min": 5,
        "app_url": "studio/index.html",
        "app_label": tri("PWA Studioni ochish →", "Открыть PWA Studio →", "Open PWA Studio →"),
        "steps": [
            tri("serviceWorker.register() kodini yozing", "Напишите код serviceWorker.register()", "Write the serviceWorker.register() call"),
            tri("install hodisasida app shell ni keshga oling", "В событии install кэшируйте оболочку", "Precache the app shell in the install event"),
            tri("Studio da Cache First ni tanlab, offline ni sinang", "В студии выберите Cache First и проверьте офлайн", "Select Cache First in the studio and test offline"),
        ]
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): manifest.json minimal tuzilmasini va PWA ning 3 ustunini yozing.",
                     "1-й уровень (4 балла): минимальная структура manifest.json и 3 столпа PWA.",
                     "Tier 1 (4 pts): write a minimal manifest.json and name the 3 PWA pillars."),
        "tier2": tri("2-Daraja (4 ball): install va fetch hodisalari bilan sw.js yozing; app shell keshga olinishi kerak.",
                     "2-й уровень (4 балла): напишите sw.js с событиями install и fetch и кэшируйте оболочку.",
                     "Tier 2 (4 pts): write sw.js with install and fetch events that precache the app shell."),
        "tier3": tri("3-Daraja (2 ball): kesh versiyasini yangilash (activate da eski keshni o'chirish) va offline fallback sahifasini qo'shing.",
                     "3-й уровень (2 балла): обновление версии кэша (удаление старого в activate) и офлайн-fallback страница.",
                     "Tier 3 (2 pts): version bump with old-cache cleanup in activate plus an offline fallback page.")
    },
    "varaqa": VARAQA(
        ("PWA USTUNLARI", "СТОЛПЫ PWA", "PWA PILLARS"),
        '<div class="box-grid"><div class="box"><h4 data-ru="Manifest" data-en="Manifest">Manifest</h4>'
        '<p data-ru="Ilova nomi, ikonkasi va start_url ni yozing." data-en="Write the app name, icon, and start_url.">Ilova nomi, ikonkasi va start_url ni yozing.</p>'
        '<div class="write-line"></div><div class="write-line"></div></div>'
        '<div class="box"><h4 data-ru="Жизненный цикл" data-en="Lifecycle">Hayot tsikli</h4>'
        '<p data-ru="Опишите роль событий install, activate и fetch." data-en="Describe the roles of install, activate, and fetch events.">install, activate va fetch hodisalarining vazifasini yozing.</p>'
        '<div class="write-line"></div><div class="write-line"></div></div></div>',
        ("KOD TAHLILI", "АНАЛИЗ КОДА", "CODE ANALYSIS"),
        '<div class="code-snippet">self.addEventListener(\'fetch\', e => {\n  e.respondWith(fetch(e.request)); // offline da nima bo\'ladi?\n});</div>'
        '<p data-ru="Почему этот код не работает офлайн? Напишите исправленную версию с кэшем." data-en="Why does this fail offline? Write the corrected version using cache.">Nega bu kod offline da ishlamaydi? Kesh bilan to\'g\'ri versiyasini yozing.</p>'
        '<div class="write-line"></div><div class="write-line"></div>',
        ("AMALIY LABORATORIYA", "ПРАКТИЧЕСКАЯ ЛАБОРАТОРИЯ", "HANDS-ON LAB"),
        '<div class="box"><p data-ru="Напишите sw.js: кэшируйте оболочку в install и возвращайте кэш или сеть в fetch." data-en="Write sw.js: precache the app shell in install and return cache or network in fetch.">sw.js yozing: install da app shell ni keshga oling, fetch da kesh yoki tarmoq qaytaring.</p>'
        '<div class="write-line"></div><div class="write-line"></div><div class="write-line"></div></div>',
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("Minimal manifest", "Минимальный manifest", "Minimal manifest"),
                  ("PWA uchun name, start_url, display va bitta icon o'z ichiga olgan manifest.json yozing.",
                   "Напишите manifest.json с name, start_url, display и одним icon.",
                   "Write a manifest.json with name, start_url, display, and one icon."),
                  '{\n  "name": "",\n  "start_url": "",\n  "display": ""\n}',
                  '<pre><code>{\n  "name": "Target Orders",\n  "start_url": "/",\n  "display": "standalone",\n  "icons": [{ "src": "/icon.png", "sizes": "192x192" }]\n}</code></pre>'),
            VTASK(("2-Topshiriq · Amaliy Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("App shell kesh", "Кэш оболочки", "App shell cache"),
                  ("install hodisasida '/' va '/app.css' ni keshga oladigan, fetch da keshni qaytaradigan sw.js yozing.",
                   "Напишите sw.js, кэширующий '/' и '/app.css' в install и возвращающий кэш в fetch.",
                   "Write sw.js that caches '/' and '/app.css' on install and returns cached responses on fetch."),
                  "self.addEventListener('install', e => {\n  // sizning kodingiz\n});",
                  '<pre><code>self.addEventListener(\'install\', e => {\n  e.waitUntil(caches.open(\'shell-v1\')\n    .then(c => c.addAll([\'/\', \'/app.css\'])));\n});\nself.addEventListener(\'fetch\', e => {\n  e.respondWith(caches.match(e.request)\n    .then(r => r || fetch(e.request)));\n});</code></pre>'),
            VTASK(("3-Topshiriq · Kiber-Chaqiruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Kesh versiyasi va fallback", "Версия кэша и fallback", "Cache version & fallback"),
                  ("activate da eski keshni o'chiring va tarmoq ham, kesh ham bo'lmaganda offline.html qaytaring.",
                   "Удалите старый кэш в activate и верните offline.html, когда нет ни сети, ни кэша.",
                   "Delete old caches in activate and return offline.html when neither network nor cache is available."),
                  "self.addEventListener('activate', e => { /* ... */ });",
                  '<pre><code>self.addEventListener(\'activate\', e => {\n  e.waitUntil(caches.keys().then(keys =>\n    Promise.all(keys.filter(k => k !== \'shell-v2\')\n      .map(k => caches.delete(k)))));\n});\n// fetch: r || fetch(req).catch(() => caches.match(\'/offline.html\'))</code></pre>'),
        ]
    },
    "notes": [
        N("Titul", "Bugun bitta ko'nikma: ilovani internetsiz ham ishlashga o'rgatish.", "10 ballik mezonni e'lon qiling.",
          "Титул", "Сегодня один навык: заставить приложение работать без интернета.", "Объявите шкалу.",
          "Title", "One skill today: make an app work without internet.", "Announce the rubric."),
        N("Uy Vazifasi Tahlili", "Faqat submit tekshiruvi va tarmoqqa bog'liqlik — ikki muammo.", "Blitz: install hodisasi.",
          "Разбор Д/З", "Проверка только по submit и зависимость от сети — две проблемы.", "Блиц: событие install.",
          "HW Review", "Submit-only validation and network dependency are two problems.", "Blitz: the install event."),
        N("Muammo", "Metro va zaif Wi-Fi misollari bilan boshlang.", "Sahifa yo'qolgan holatni ko'rsating.",
          "Проблема", "Начните с примеров метро и слабого Wi-Fi.", "Покажите пропажу страницы.",
          "Problem", "Start with metro and weak Wi-Fi examples.", "Show the page disappearing."),
        N("PWA Ustunlari", "Manifest, Service Worker va HTTPS — 3 ustun.", "Manifest namunasini o'qing.",
          "Столпы PWA", "Manifest, Service Worker и HTTPS — три столпа.", "Зачитайте пример manifest.",
          "PWA Pillars", "Manifest, Service Worker, and HTTPS — three pillars.", "Read a sample manifest."),
        N("Kesh Strategiyalari", "3 strategiyani resurs turi bilan bog'lang.", "App shell uchun qaysi ekanini so'rang.",
          "Стратегии Кэша", "Свяжите 3 стратегии с типом ресурса.", "Спросите про оболочку.",
          "Cache Strategies", "Map 3 strategies to resource types.", "Ask which fits the app shell."),
        N("Minimal Kod", "Register va ikki hodisa — butun mexanizm shunda.", "Kodni doskada yozing.",
          "Минимальный Код", "Регистрация и два события — весь механизм.", "Запишите код на доске.",
          "Minimal Code", "Registration plus two events is the whole mechanism.", "Write the code on the board."),
        N("Kiber-Quiz", "App shell uchun Cache First to'g'ri.", "Fix ni javobdan keyin oching.",
          "Кибер-Квиз", "Для оболочки верен Cache First.", "Откройте Fix после ответа.",
          "Cyber Quiz", "Cache First is correct for the app shell.", "Reveal Fix after answers."),
        N("Mini-Arena", "Studio da hayot tsikli va offline testi.", "5 daqiqa taymer yoqing.",
          "Мини-Арена", "В студии жизненный цикл и офлайн-тест.", "Запустите таймер на 5 минут.",
          "Mini-Arena", "Run lifecycle and offline tests in the studio.", "Set a 5-minute timer."),
        N("Uy Vazifasi", "3 daraja (4+4+2): manifest, sw.js, kesh versiyasi.", "Darsni yakunlang.",
          "Домашнее Задание", "3 уровня (4+4+2): manifest, sw.js, версия кэша.", "Подведите итоги.",
          "Homework", "3 tiers (4+4+2): manifest, sw.js, cache versioning.", "Wrap up."),
    ]
})

# ==============================================================================
# 3. 7–8-SINF · 38-DARS (40 MIN) · KIBER-MEMORY VA STATE
# ==============================================================================
SPECS.append({
    "cohort": "7-8-sinf", "week": 13, "lesson_no": 38, "duration": 40,
    "slug": "38-dars-kiber-memory-kartalar-va-holat",
    "title": tri("Kiber-Memory: Kartalar, Holat va Vaqt bilan Vibecoding",
                 "Кибер-Мемори: Карточки, Состояние и Время (Vibecoding)",
                 "Cyber Memory: Cards, State & Timer with Vibecoding"),
    "lede": tri("Katta o'yin o'rniga bitta toza mexanika: 8 karta, 4 juftlik, state massivi va taymer — hammasi 40 daqiqada.",
                "Вместо большой игры — одна чистая механика: 8 карточек, 4 пары, массив состояния и таймер за 40 минут.",
                "Instead of a big game, one clean mechanic: 8 cards, 4 pairs, a state array, and a timer in 40 minutes."),
    "mission": tri("Kartalarni ochish, juftlik tekshirish, harakatlar va vaqtni hisoblash mexanizmini studio da yozib sinang.",
                   "В студии напишите и проверьте механику открытия карт, проверки пар, счёта ходов и времени.",
                   "In the studio, write and test card flipping, pair checking, move counting, and timing."),
    "hw_review": {
        "pitfall": {
            "title": tri("Xato: har kadrda butun xaritani qayta chizish",
                         "Ошибка: перерисовка всей карты каждый кадр",
                         "Pitfall: redrawing the whole map every frame"),
            "desc": tri("37-darsda pathfinding yasadik. Lekin holat (state) alohida saqlanmagani uchun dushman yo'li har kadrda yo'qolib qoladi.",
                        "На 37-м уроке мы сделали pathfinding. Но без отдельного состояния путь врага теряется каждый кадр.",
                        "Lesson 37 built pathfinding. Without separate state, the enemy's path was lost every frame."),
            "code": "// ❌ Xato: holat yo'q, faqat chizish\ndrawEnemies(); // qayerda edi?"
        },
        "solution": {
            "title": tri("Oltin yechim: state + render", "Золотой стандарт: state + render", "Golden standard: state + render"),
            "desc": tri("Ma'lumot massivda saqlanadi, chizish esa faqat uning aksidir. Bugun shu usulni kartalarga qo'llaymiz.",
                        "Данные хранятся в массиве, а отрисовка — только его отражение. Сегодня применяем это к карточкам.",
                        "Data lives in an array; rendering is only its reflection. Today we apply that to cards."),
            "code": "// ✅ Holat bitta joyda\nconst cards = [{id:1, face:'A', flipped:false, matched:false}];\nfunction render() { /* faqat cards dan o'qiydi */ }"
        },
        "blitz": tri("Massivdagi elementlar sonini qaysi xususiyat beradi? Javob: `array.length`.",
                     "Какое свойство даёт количество элементов массива? Ответ: `array.length`.",
                     "Which property gives the number of array items? Answer: `array.length`."),
        "bridge": tri("Katta labirint o'rniga bugun kichik, lekin to'g'ri qurilgan o'yin: memory kartalari.",
                      "Вместо большого лабиринта сегодня маленькая, но правильно устроенная игра: карты памяти.",
                      "Instead of a big maze, today a small but properly built game: memory cards.")
    },
    "slides": [
        S("Qoidalar|Правила|Rules", "10:00–16:00",
          ("1-MODUL · O'YIN QOIDALARI", "МОДУЛЬ 1 · ПРАВИЛА ИГРЫ", "MODULE 1 · GAME RULES"),
          ("8 karta, 4 juftlik, 2 ta ochish va bitta g'alaba",
           "8 карточек, 4 пары, 2 открытия и одна победа",
           "8 cards, 4 pairs, 2 flips, and one win"),
          ("Qoida qisqa bo'lsa, kod ham qisqa bo'ladi: har bir qoida — bitta o'zgaruvchi.",
           "Короткое правило — короткий код: каждое правило — одна переменная.",
           "A short rule means short code: each rule maps to one variable."),
          GRID(2, [
              BOX(("Qoida 1", "Правило 1", "Rule 1"), ("Kartalarni ochish", "Открытие карт", "Flip cards"),
                  P("Bosganda karta ochiladi. Bir vaqtda faqat 2 ta karta ochiq bo'lishi mumkin.",
                    "По нажатию карта открывается. Одновременно открыты не более 2 карт.",
                    "Click flips a card. At most 2 cards may be open at once.", "p")),
              BOX(("Qoida 2", "Правило 2", "Rule 2"), ("Juftlik va g'alaba", "Пара и победа", "Pair & win"),
                  P("Ikki karta bir xil bo'lsa, ular ochiq qoladi. 4 juftlik topilsa — g'alaba.",
                    "Если две карты одинаковы, они остаются открытыми. 4 пары — победа.",
                    "Matching pairs stay open. Find all 4 pairs to win.", "p")),
          ])),
        S("Mexanizm|Механизм|Mechanism", "16:00–22:00",
          ("2-MODUL · STATE MODELI", "МОДУЛЬ 2 · МОДЕЛЬ СОСТОЯНИЯ", "MODULE 2 · STATE MODEL"),
          ("Besh o'zgaruvchi butun o'yinni eslab turadi",
           "Пять переменных хранят всю игру",
           "Five variables remember the entire game"),
          ("Har bir o'zgaruvchi bitta savolga javob beradi: nima bor, nima ochiq, necha yurish, qancha vaqt, tugadimi?",
           "Каждая переменная отвечает на один вопрос: что есть, что открыто, сколько ходов, сколько времени, закончено ли.",
           "Each variable answers one question: what exists, what is open, how many moves, how much time, is it over?"),
          CODE("const cards = [ /* 8 ta: id, face, flipped, matched */ ];\nlet first = null;   // birinchi ochilgan karta\nlet second = null;  // ikkinchi ochilgan karta\nlet moves = 0;      // yurishlar soni\nlet matched = 0;    // topilgan juftliklar\nlet timeLeft = 60;  // taymer (soniya)")),
        S("Tizim|Система|System", "22:00–26:00",
          ("3-MODUL · HOLAT MASHINASI", "МОДУЛЬ 3 · МАШИНА СОСТОЯНИЙ", "MODULE 3 · STATE MACHINE"),
          ("IDLE → FIRST → SECOND → MATCH yoki MISS",
           "IDLE → FIRST → SECOND → MATCH yoki MISS",
           "IDLE → FIRST → SECOND → MATCH or MISS"),
          ("Har bosishda faqat bitta o'tish amalga oshadi. Bu qoida tasodifiy 3-kartaning ochilishini oldini oladi.",
           "Каждое нажатие вызывает ровно один переход. Это правило не даёт открыть третью карту случайно.",
           "Each click causes exactly one transition. This rule prevents a stray third card from flipping."),
          GRID(2, [
              BOX(("To'g'ri", "Верно", "Correct"), ("Ikkinchi kartadan keyin tekshirish", "Проверка после второй карты", "Check after the second card"),
                  CODE("if (!first) { first = card; return; }\nsecond = card; moves++;\nif (first.face === second.face) {\n  first.matched = second.matched = true;\n  matched++;\n}\nfirst = second = null;")),
              BOX(("Xato", "Ошибка", "Wrong"), ("Birinchi kartada ham hisoblash", "Подсчёт уже на первой карте", "Counting on the first card"),
                  CODE("// ❌ ikkinchi karta kutilmay hisoblanadi\nmoves++;\ncheckPair();")),
          ])),
        S("Xavfsizlik|Безопасность|Safety", "26:00–29:00",
          ("4-MODUL · VIBECODING VA XAVFSIZLIK", "МОДУЛЬ 4 · ВАЙБКОДИНГ И БЕЗОПАСНОСТЬ", "MODULE 4 · VIBECODING & SAFETY"),
          ("5 talabli prompt va xavfsiz chiqarish",
           "Промпт из 5 требований и безопасный вывод",
           "A 5-requirement prompt and safe rendering"),
          ("AI ga kartalar soni, juftlik qoidasi, hisoblagich, taymer va g'alaba shartini alohida yozib bering.",
           "AI отдельно укажите число карт, правило пар, счётчики, таймер и условие победы.",
           "Give the AI separate lines for card count, pair rule, counters, timer, and win condition."),
          UL([
              ("1: 8 karta va 4 juftlik, tartib har safar tasodifiy (Fisher–Yates)",
               "1: 8 карт и 4 пары, порядок случайный (Fisher–Yates)",
               "1: 8 cards, 4 pairs, shuffled with Fisher–Yates"),
              ("2: bir vaqtda faqat 2 karta ochiq", "2: одновременно открыты только 2 карты", "2: only 2 cards open at once"),
              ("3: harakatlar va vaqt hisoblanadi", "3: учёт ходов и времени", "3: count moves and time"),
              ("4: 4 juftlik topilsa g'alaba ekrani", "4: 4 пары — экран победы", "4: 4 pairs — win screen"),
              ("5: matn faqat textContent bilan chiqariladi (XSS himoyasi)",
               "5: текст выводится только через textContent (защита от XSS)",
               "5: render text only with textContent (XSS defense)"),
          ])),
    ],
    "quiz": {
        "question": tri("Ikki karta juftligi topilganda qaysi o'zgaruvchi o'zgaradi?",
                        "Какая переменная меняется при нахождении пары?",
                        "Which variable changes when a matching pair is found?"),
        "options": [
            tri("matched va ikkala kartaning matched xususiyati", "matched и свойство matched обеих карт", "matched and both cards' matched property", True),
            tri("Faqat moves", "Только moves", "Only moves", False),
            tri("Faqat timeLeft", "Только timeLeft", "Only timeLeft", False),
        ],
        "reveal": tri("To'g'ri javob: A. Ikkala karta matched = true bo'ladi va umumiy matched hisobi birga oshadi.",
                      "Правильный ответ: A. Обе карты получают matched = true, а общий счётчик увеличивается на 1.",
                      "Correct answer: A. Both cards get matched = true and the overall counter increases by 1.")
    },
    "practice": {
        "title": tri("Mini-Arena: Kiber-Memory Studio", "Мини-Арена: Кибер-Мемори Студия", "Mini-Arena: Cyber Memory Studio"),
        "task": tri("Studio da 4 ta kvestni bajaring: kartalarni oching, 4 juftlik toping, moves va vaqtni kuzating.",
                    "В студии выполните 4 квеста: открывайте карты, найдите 4 пары, следите за ходами и временем.",
                    "Complete 4 quests in the studio: flip cards, find 4 pairs, and watch moves and time."),
        "time_min": 5,
        "app_url": "studio/index.html",
        "app_label": tri("Kiber-Memory ni ochish →", "Открыть Кибер-Мемори →", "Open Cyber Memory →"),
        "steps": [
            tri("Kartalarni bosing va first/second holatini kuzating", "Нажимайте карты и следите за first/second", "Click cards and watch first/second state"),
            tri("Juftlik topilib, matched hisobi oshishini tekshiring", "Проверьте рост счётчика matched", "Confirm matched count increases"),
            tri("State inspektorida moves va timeLeft ni o'qing", "Прочитайте moves и timeLeft в инспекторе", "Read moves and timeLeft in the state inspector"),
        ]
    },
    "homework": {
        "tier1": tri("1-Daraja (4 ball): 8 kartali massiv yozing va har kartaning 4 ta xususiyatini tushuntiring.",
                     "1-й уровень (4 балла): массив из 8 карт и объяснение 4 свойств каждой.",
                     "Tier 1 (4 pts): write an 8-card array and explain each card's 4 properties."),
        "tier2": tri("2-Daraja (4 ball): ochish, juftlik tekshirish, moves va taymerni o'z ichiga olgan to'liq o'yin yozing.",
                     "2-й уровень (4 балла): полная игра с открытием, проверкой пар, ходами и таймером.",
                     "Tier 2 (4 pts): build the full game with flipping, pair checks, moves, and a timer."),
        "tier3": tri("3-Daraja (2 ball): kartalarni Fisher–Yates bilan aralashtiring va vaqt tugaganda Game Over qo'shing.",
                     "3-й уровень (2 балла): перемешайте карты через Fisher–Yates и добавьте Game Over по таймеру.",
                     "Tier 3 (2 pts): shuffle with Fisher–Yates and add Game Over when the timer expires.")
    },
    "varaqa": VARAQA(
        ("STATE MODELI", "МОДЕЛЬ СОСТОЯНИЯ", "STATE MODEL"),
        '<div class="box-grid"><div class="box"><h4 data-ru="Структура карты" data-en="Card structure">Karta tuzilmasi</h4>'
        '<p data-ru="Какими свойствами должна обладать одна карточка?" data-en="What properties should one card have?">Bitta karta qanday xususiyatlarga ega bo\'lishi kerak?</p>'
        '<div class="write-line"></div><div class="write-line"></div></div>'
        '<div class="box"><h4 data-ru="Пять переменных" data-en="Five variables">Besh o\'zgaruvchi</h4>'
        '<p data-ru="Назовите 5 переменных, необходимых для игры." data-en="Name the 5 variables needed for the game.">O\'yin uchun kerakli 5 ta o\'zgaruvchini nomlang.</p>'
        '<div class="write-line"></div><div class="write-line"></div></div></div>',
        ("KOD TAHLILI", "АНАЛИЗ КОДА", "CODE ANALYSIS"),
        '<div class="code-snippet">// Xatoni toping: nega 3-karta ham ochiladi?\nfunction flip(card) {\n  card.flipped = true;\n  checkPair();\n}</div>'
        '<p data-ru="Как не допустить открытия третьей карты? Напишите исправленный код." data-en="How do you prevent a third card from opening? Write the corrected code.">Bir vaqtda 3 karta ochilishining oldini qanday olasiz? To\'g\'ri kodni yozing.</p>'
        '<div class="write-line"></div><div class="write-line"></div>',
        ("AMALIY LABORATORIYA", "ПРАКТИЧЕСКАЯ ЛАБОРАТОРИЯ", "HANDS-ON LAB"),
        '<div class="box"><p data-ru="Напишите полную игру с 8 картами и 4 парами: счёт ходов и времени, экран победы." data-en="Write the full game with 8 cards and 4 pairs: count moves and time, and show a win screen.">8 karta va 4 juftlik bilan to\'liq o\'yin yozing: moves va vaqt hisoblansin, g\'alaba ekrani chiqsin.</p>'
        '<div class="write-line"></div><div class="write-line"></div><div class="write-line"></div></div>',
    ),
    "vazifa": {
        "tasks": [
            VTASK(("1-Topshiriq · Baza", "Задание 1 · База", "Task 1 · Base"), ("4 BALL", "4 балла", "4 points"),
                  ("Karta tuzilmasi", "Структура карты", "Card structure"),
                  ("8 ta kartadan iborat massiv yozing: id, face, flipped, matched.",
                   "Напишите массив из 8 карт: id, face, flipped, matched.",
                   "Write an array of 8 cards: id, face, flipped, matched."),
                  "const cards = [\n  // sizning kartalaringiz\n];",
                  '<pre><code>const faces = ["A","A","B","B","C","C","D","D"];\nconst cards = faces.map((face, id) => ({\n  id, face, flipped: false, matched: false\n}));</code></pre>'),
            VTASK(("2-Topshiriq · Amaliy Loyiha", "Задание 2 · Проект", "Task 2 · Project"), ("4 BALL", "4 балла", "4 points"),
                  ("Juftlik tekshiruvi", "Проверка пары", "Pair checking"),
                  ("flip(card) funksiyasini yozing: faqat 2 karta ochishga ruxsat bering va juftlik topilsa matched ni oshiring.",
                   "Напишите flip(card): разрешите только 2 открытые карты и увеличивайте matched при паре.",
                   "Write flip(card): allow only 2 open cards and increment matched on a pair."),
                  "function flip(card) {\n  // sizning kodingiz\n}",
                  '<pre><code>let first = null, second = null, matched = 0, moves = 0;\nfunction flip(card) {\n  if (card.flipped || card.matched || second) return;\n  card.flipped = true;\n  if (!first) { first = card; return; }\n  second = card; moves++;\n  if (first.face === second.face) {\n    first.matched = second.matched = true; matched++;\n  }\n  first = second = null;\n}</code></pre>'),
            VTASK(("3-Topshiriq · Kiber-Chaqiruv", "Задание 3 · Вызов", "Task 3 · Challenge"), ("2 BALL", "2 балла", "2 points"),
                  ("Tartib va taymer", "Порядок и таймер", "Shuffle & timer"),
                  ("Fisher–Yates bilan kartalarni aralashtiring va 0 soniyada Game Over chiqaradigan taymer qo'shing.",
                   "Перемешайте карты через Fisher–Yates и добавьте таймер с Game Over на 0 секундах.",
                   "Shuffle cards with Fisher–Yates and add a timer that triggers Game Over at 0 seconds."),
                  "function shuffle(a) { /* ... */ }",
                  '<pre><code>function shuffle(a) {\n  for (let i = a.length - 1; i > 0; i--) {\n    const j = Math.floor(Math.random() * (i + 1));\n    [a[i], a[j]] = [a[j], a[i]];\n  }\n  return a;\n}\nconst timer = setInterval(() => {\n  if (--timeLeft === 0) { clearInterval(timer); gameOver(); }\n}, 1000);</code></pre>'),
        ]
    },
    "notes": [
        N("Titul", "Katta o'yin o'rniga bitta toza mexanika — 8 karta va state.", "Rubrikani e'lon qiling.",
          "Титул", "Вместо большой игры — одна чистая механика: 8 карт и состояние.", "Объявите шкалу.",
          "Title", "One clean mechanic instead of a big game: 8 cards and state.", "Announce the rubric."),
        N("Uy Vazifasi Tahlili", "Holat saqlanmasa, har kadrda hamma narsa qaytadan boshlanadi.", "Blitz: array.length.",
          "Разбор Д/З", "Без состояния всё начинается заново каждый кадр.", "Блиц: array.length.",
          "HW Review", "Without state, everything restarts every frame.", "Blitz: array.length."),
        N("Qoidalar", "4 qoida = 4 o'zgaruvchi. Qoidalarni qisqa tuting.", "Har qoidani biringizga so'rang.",
          "Правила", "4 правила = 4 переменные. Держите правила краткими.", "Спросите каждое правило.",
          "Rules", "4 rules = 4 variables. Keep rules short.", "Ask each rule aloud."),
        N("State Modeli", "Besh o'zgaruvchi: cards, first, second, moves, matched, timeLeft.", "Kodni doskada yozing.",
          "Модель Состояния", "Переменные: cards, first, second, moves, matched, timeLeft.", "Запишите код.",
          "State Model", "Variables: cards, first, second, moves, matched, timeLeft.", "Write the code."),
        N("Holat Mashinasi", "Har bosish — bitta o'tish. 3-karta ochilmasligini ko'rsating.", "Ikki kodni solishtiring.",
          "Машина Состояний", "Каждое нажатие — один переход. Покажите, что 3-я карта не открывается.", "Сравните код.",
          "State Machine", "Each click is one transition; show that a 3rd card stays closed.", "Contrast the code."),
        N("Vibecoding va Xavfsizlik", "5 talabli prompt va textContent bilan XSS himoyasi.", "Promptni o'qing.",
          "Вайбкодинг и Безопасность", "Промпт из 5 требований и защита через textContent.", "Зачитайте промпт.",
          "Vibecoding & Safety", "A 5-requirement prompt and XSS defense via textContent.", "Read the prompt."),
        N("Kiber-Quiz", "Juftlik topilganda matched va kartalarning matched xususiyati o'zgaradi.", "Fix ni oching.",
          "Кибер-Квиз", "При паре меняются matched и свойство matched карт.", "Откройте Fix.",
          "Cyber Quiz", "A pair changes matched and both cards' matched flag.", "Reveal Fix."),
        N("Mini-Arena", "Studio da 4 kvest: ochish, juftlik, hisoblagich va state inspektori.", "Taymer yoqing.",
          "Мини-Арена", "В студии 4 квеста: открытие, пары, счётчик и инспектор состояния.", "Запустите таймер.",
          "Mini-Arena", "4 studio quests: flip, pair, counters, and state inspector.", "Start the timer."),
        N("Uy Vazifasi", "3 daraja (4+4+2): karta tuzilmasi, to'liq o'yin, shuffle va taymer.", "Darsni yakunlang.",
          "Домашнее Задание", "3 уровня (4+4+2): структура карты, игра, shuffle и таймер.", "Подведите итоги.",
          "Homework", "3 tiers (4+4+2): card structure, full game, shuffle and timer.", "Wrap up."),
    ]
})


TEACHER_GUIDES = {
    "33-dars-design-system-va-token-muhandisligi": """# O'qituvchi Uchun Metodik Qo'llanma · 33-dars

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
""",
    "37-dars-pwa-va-service-worker": """# O'qituvchi Uchun Metodik Qo'llanma · 37-dars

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
""",
    "38-dars-kiber-memory-kartalar-va-holat": """# O'qituvchi Uchun Metodik Qo'llanma · 38-dars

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
""",
}


if __name__ == "__main__":
    for spec in SPECS:
        folder = compile_lesson(spec)
        if spec["duration"] == 40:
            pres = os.path.join(folder, "prezentatsiya.html")
            fix_single_times(pres)
            print(f"  ✓ Fixed 40-min pacing timeline in {os.path.relpath(pres, ROOT)}")
        guide = TEACHER_GUIDES.get(spec["slug"])
        if guide:
            with open(os.path.join(folder, "TEACHER_READING.md"), "w", encoding="utf-8") as f:
                f.write(guide)
            print(f"  ✓ Wrote topic-specific TEACHER_READING.md")
