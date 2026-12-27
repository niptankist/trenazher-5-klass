import sys
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit("Укажите путь к файлу geo-block.js")

geo_js = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
path = Path("index.html")
text = path.read_text(encoding="utf-8")

if "window.__GEO" in text:
    print("География уже добавлена")
    raise SystemExit(0)

anchor = "/* BIO-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
if anchor not in text:
    raise SystemExit("Не найден якорь для вставки блока географии")
replacement = "/* BIO-END */\n</script>\n\n<script>\n/* GEO-START */\n" + geo_js + "\n/* GEO-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
text = text.replace(anchor, replacement, 1)

old_load = (
    "  } catch (e) { BIO_TOPICS = []; }\n"
    "  var SUBJECTS = [\n"
    "    { id: 'math', title: 'Математика', topics: TOPICS },\n"
    "    { id: 'rus', title: 'Русский язык', topics: RUS_TOPICS },\n"
    "    { id: 'rod', title: 'Родной русский язык', topics: ROD_TOPICS },\n"
    "    { id: 'lit', title: 'Литература', topics: LIT_TOPICS },\n"
    "    { id: 'bio', title: 'Биология', topics: BIO_TOPICS }\n"
    "  ];"
)
new_load = (
    "  } catch (e) { BIO_TOPICS = []; }\n"
    "  var GEO_TOPICS = [];\n"
    "  try {\n"
    "    if (typeof window !== 'undefined' && window.__GEO && typeof window.__GEO.build === 'function') {\n"
    "      GEO_TOPICS = window.__GEO.build({ ri: ri, pick: pick, shuffle: shuffle, choiceTask: choiceTask });\n"
    "    }\n"
    "  } catch (e) { GEO_TOPICS = []; }\n"
    "  var SUBJECTS = [\n"
    "    { id: 'math', title: 'Математика', topics: TOPICS },\n"
    "    { id: 'rus', title: 'Русский язык', topics: RUS_TOPICS },\n"
    "    { id: 'rod', title: 'Родной русский язык', topics: ROD_TOPICS },\n"
    "    { id: 'lit', title: 'Литература', topics: LIT_TOPICS },\n"
    "    { id: 'bio', title: 'Биология', topics: BIO_TOPICS },\n"
    "    { id: 'geo', title: 'География', topics: GEO_TOPICS }\n"
    "  ];"
)
if old_load not in text:
    raise SystemExit("Не найден блок загрузки предметов")
text = text.replace(old_load, new_load, 1)

old_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit' && s.subject !== 'bio') s.subject = 'math';"
new_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit' && s.subject !== 'bio' && s.subject !== 'geo') s.subject = 'math';"
if old_valid not in text:
    raise SystemExit("Не найдена проверка предмета")
text = text.replace(old_valid, new_valid, 1)

old_rollback = "    if (s.subject === 'bio' && !BIO_TOPICS.length) s.subject = 'math';"
if old_rollback not in text:
    raise SystemExit("Не найден откат предмета")
text = text.replace(old_rollback, old_rollback + "\n    if (s.subject === 'geo' && !GEO_TOPICS.length) s.subject = 'math';", 1)

text = text.replace(
    "математика, русский язык, родной русский язык, литература и биология, 5 класс",
    "математика, русский язык, родной русский язык, литература, биология и география, 5 класс",
)
text = text.replace(
    "математика, русский язык, родной русский язык, литература и биология, 6 тем по каждому предмету",
    "математика, русский язык, родной русский язык, литература, биология и география, 6 тем по каждому предмету",
)
if "математика, русский, родной русский, литература и биология" not in text:
    raise SystemExit("Не найдены подписи предметов")
text = text.replace(
    "математика, русский, родной русский, литература и биология",
    "математика, русский, родной русский, литература, биология и география",
)
if "Математика, русский, родной русский, литература и биология · 5 класс" not in text:
    raise SystemExit("Не найден бейдж первого экрана")
text = text.replace(
    "Математика, русский, родной русский, литература и биология · 5 класс",
    "Математика, русский, родной русский, литература, биология и география · 5 класс",
)
if "<strong>5 предметов</strong>" not in text:
    raise SystemExit("Не найдено число предметов")
text = text.replace("<strong>5 предметов</strong>", "<strong>6 предметов</strong>")

path.write_text(text, encoding="utf-8", newline="\n")
print("География добавлена в index.html")
