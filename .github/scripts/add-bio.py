import sys
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit("Укажите путь к файлу bio-block.js")

bio_js = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
path = Path("index.html")
text = path.read_text(encoding="utf-8")

if "window.__BIO" in text:
    print("Биология уже добавлена")
    raise SystemExit(0)

anchor = "/* LIT-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
if anchor not in text:
    raise SystemExit("Не найден якорь для вставки блока биологии")
replacement = "/* LIT-END */\n</script>\n\n<script>\n/* BIO-START */\n" + bio_js + "\n/* BIO-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
text = text.replace(anchor, replacement, 1)

old_load = (
    "  } catch (e) { LIT_TOPICS = []; }\n"
    "  var SUBJECTS = [\n"
    "    { id: 'math', title: 'Математика', topics: TOPICS },\n"
    "    { id: 'rus', title: 'Русский язык', topics: RUS_TOPICS },\n"
    "    { id: 'rod', title: 'Родной русский язык', topics: ROD_TOPICS },\n"
    "    { id: 'lit', title: 'Литература', topics: LIT_TOPICS }\n"
    "  ];"
)
new_load = (
    "  } catch (e) { LIT_TOPICS = []; }\n"
    "  var BIO_TOPICS = [];\n"
    "  try {\n"
    "    if (typeof window !== 'undefined' && window.__BIO && typeof window.__BIO.build === 'function') {\n"
    "      BIO_TOPICS = window.__BIO.build({ ri: ri, pick: pick, shuffle: shuffle, choiceTask: choiceTask });\n"
    "    }\n"
    "  } catch (e) { BIO_TOPICS = []; }\n"
    "  var SUBJECTS = [\n"
    "    { id: 'math', title: 'Математика', topics: TOPICS },\n"
    "    { id: 'rus', title: 'Русский язык', topics: RUS_TOPICS },\n"
    "    { id: 'rod', title: 'Родной русский язык', topics: ROD_TOPICS },\n"
    "    { id: 'lit', title: 'Литература', topics: LIT_TOPICS },\n"
    "    { id: 'bio', title: 'Биология', topics: BIO_TOPICS }\n"
    "  ];"
)
if old_load not in text:
    raise SystemExit("Не найден блок загрузки предметов")
text = text.replace(old_load, new_load, 1)

old_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit') s.subject = 'math';"
new_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit' && s.subject !== 'bio') s.subject = 'math';"
if old_valid not in text:
    raise SystemExit("Не найдена проверка предмета")
text = text.replace(old_valid, new_valid, 1)

old_rollback = "    if (s.subject === 'lit' && !LIT_TOPICS.length) s.subject = 'math';"
if old_rollback not in text:
    raise SystemExit("Не найден откат предмета")
text = text.replace(old_rollback, old_rollback + "\n    if (s.subject === 'bio' && !BIO_TOPICS.length) s.subject = 'math';", 1)

text = text.replace(
    "математика, русский язык, родной русский язык и литература, 5 класс",
    "математика, русский язык, родной русский язык, литература и биология, 5 класс",
)
text = text.replace(
    "математика, русский язык, родной русский язык и литература, 6 тем по каждому предмету",
    "математика, русский язык, родной русский язык, литература и биология, 6 тем по каждому предмету",
)
if "математика, русский, родной русский и литература" not in text:
    raise SystemExit("Не найдены подписи предметов")
text = text.replace(
    "математика, русский, родной русский и литература",
    "математика, русский, родной русский, литература и биология",
)
if "Математика, русский, родной русский и литература · 5 класс" not in text:
    raise SystemExit("Не найден бейдж первого экрана")
text = text.replace(
    "Математика, русский, родной русский и литература · 5 класс",
    "Математика, русский, родной русский, литература и биология · 5 класс",
)
if "<strong>4 предмета</strong>" not in text:
    raise SystemExit("Не найдено число предметов")
text = text.replace("<strong>4 предмета</strong>", "<strong>5 предметов</strong>")

path.write_text(text, encoding="utf-8")
print("Биология добавлена в index.html")
