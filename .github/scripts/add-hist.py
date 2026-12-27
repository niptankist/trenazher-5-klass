import sys
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit("Укажите путь к файлу hist-block.js")

hist_js = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
path = Path("index.html")
text = path.read_text(encoding="utf-8")

if "window.__HIST" in text:
    print("История уже добавлена")
    raise SystemExit(0)

anchor = "/* GEO-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
if anchor not in text:
    raise SystemExit("Не найден якорь для вставки блока истории")
replacement = "/* GEO-END */\n</script>\n\n<script>\n/* HIST-START */\n" + hist_js + "\n/* HIST-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
text = text.replace(anchor, replacement, 1)

old_load = (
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
new_load = (
    "  } catch (e) { GEO_TOPICS = []; }\n"
    "  var HIST_TOPICS = [];\n"
    "  try {\n"
    "    if (typeof window !== 'undefined' && window.__HIST && typeof window.__HIST.build === 'function') {\n"
    "      HIST_TOPICS = window.__HIST.build({ ri: ri, pick: pick, shuffle: shuffle, choiceTask: choiceTask });\n"
    "    }\n"
    "  } catch (e) { HIST_TOPICS = []; }\n"
    "  var SUBJECTS = [\n"
    "    { id: 'math', title: 'Математика', topics: TOPICS },\n"
    "    { id: 'rus', title: 'Русский язык', topics: RUS_TOPICS },\n"
    "    { id: 'rod', title: 'Родной русский язык', topics: ROD_TOPICS },\n"
    "    { id: 'lit', title: 'Литература', topics: LIT_TOPICS },\n"
    "    { id: 'bio', title: 'Биология', topics: BIO_TOPICS },\n"
    "    { id: 'geo', title: 'География', topics: GEO_TOPICS },\n"
    "    { id: 'hist', title: 'История', topics: HIST_TOPICS }\n"
    "  ];"
)
if old_load not in text:
    raise SystemExit("Не найден блок загрузки предметов")
text = text.replace(old_load, new_load, 1)

old_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit' && s.subject !== 'bio' && s.subject !== 'geo') s.subject = 'math';"
new_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit' && s.subject !== 'bio' && s.subject !== 'geo' && s.subject !== 'hist') s.subject = 'math';"
if old_valid not in text:
    raise SystemExit("Не найдена проверка предмета")
text = text.replace(old_valid, new_valid, 1)

old_rollback = "    if (s.subject === 'geo' && !GEO_TOPICS.length) s.subject = 'math';"
if old_rollback not in text:
    raise SystemExit("Не найден откат предмета")
text = text.replace(old_rollback, old_rollback + "\n    if (s.subject === 'hist' && !HIST_TOPICS.length) s.subject = 'math';", 1)

text = text.replace(
    "математика, русский язык, родной русский язык, литература, биология и география, 5 класс",
    "математика, русский язык, родной русский язык, литература, биология, география и история, 5 класс",
)
text = text.replace(
    "математика, русский язык, родной русский язык, литература, биология и география, 6 тем по каждому предмету",
    "математика, русский язык, родной русский язык, литература, биология, география и история, 6 тем по каждому предмету",
)
if "математика, русский, родной русский, литература, биология и география" not in text:
    raise SystemExit("Не найдены подписи предметов")
text = text.replace(
    "математика, русский, родной русский, литература, биология и география",
    "математика, русский, родной русский, литература, биология, география и история",
)
if "Математика, русский, родной русский, литература, биология и география · 5 класс" not in text:
    raise SystemExit("Не найден бейдж первого экрана")
text = text.replace(
    "Математика, русский, родной русский, литература, биология и география · 5 класс",
    "Математика, русский, родной русский, литература, биология, география и история · 5 класс",
)
if "<strong>6 предметов</strong>" not in text:
    raise SystemExit("Не найдено число предметов")
text = text.replace("<strong>6 предметов</strong>", "<strong>7 предметов</strong>")

path.write_text(text, encoding="utf-8", newline="\n")
print("История добавлена в index.html")
