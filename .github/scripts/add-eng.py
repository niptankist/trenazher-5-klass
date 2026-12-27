import sys
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit("Укажите путь к файлу eng-block.js")

eng_js = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
path = Path("index.html")
text = path.read_text(encoding="utf-8")

if "window.__ENG" in text:
    print("Английский язык уже добавлен")
    raise SystemExit(0)

anchor = "/* MUS-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
if anchor not in text:
    raise SystemExit("Не найден якорь для вставки блока английского языка")
replacement = "/* MUS-END */\n</script>\n\n<script>\n/* ENG-START */\n" + eng_js + "\n/* ENG-END */\n</script>\n\n<script>\n(function () {\n  'use strict';\n/* LOGIC-START"
text = text.replace(anchor, replacement, 1)

old_load = (
    "  } catch (e) { MUS_TOPICS = []; }\n"
    "  var SUBJECTS = [\n"
    "    { id: 'math', title: 'Математика', topics: TOPICS },\n"
    "    { id: 'rus', title: 'Русский язык', topics: RUS_TOPICS },\n"
    "    { id: 'rod', title: 'Родной русский язык', topics: ROD_TOPICS },\n"
    "    { id: 'lit', title: 'Литература', topics: LIT_TOPICS },\n"
    "    { id: 'bio', title: 'Биология', topics: BIO_TOPICS },\n"
    "    { id: 'geo', title: 'География', topics: GEO_TOPICS },\n"
    "    { id: 'hist', title: 'История', topics: HIST_TOPICS },\n"
    "    { id: 'inf', title: 'Информатика', topics: INF_TOPICS },\n"
    "    { id: 'mus', title: 'Музыка', topics: MUS_TOPICS }\n"
    "  ];"
)
new_load = (
    "  } catch (e) { MUS_TOPICS = []; }\n"
    "  var ENG_TOPICS = [];\n"
    "  try {\n"
    "    if (typeof window !== 'undefined' && window.__ENG && typeof window.__ENG.build === 'function') {\n"
    "      ENG_TOPICS = window.__ENG.build({ ri: ri, pick: pick, shuffle: shuffle, choiceTask: choiceTask });\n"
    "    }\n"
    "  } catch (e) { ENG_TOPICS = []; }\n"
    "  var SUBJECTS = [\n"
    "    { id: 'math', title: 'Математика', topics: TOPICS },\n"
    "    { id: 'rus', title: 'Русский язык', topics: RUS_TOPICS },\n"
    "    { id: 'rod', title: 'Родной русский язык', topics: ROD_TOPICS },\n"
    "    { id: 'lit', title: 'Литература', topics: LIT_TOPICS },\n"
    "    { id: 'bio', title: 'Биология', topics: BIO_TOPICS },\n"
    "    { id: 'geo', title: 'География', topics: GEO_TOPICS },\n"
    "    { id: 'hist', title: 'История', topics: HIST_TOPICS },\n"
    "    { id: 'inf', title: 'Информатика', topics: INF_TOPICS },\n"
    "    { id: 'mus', title: 'Музыка', topics: MUS_TOPICS },\n"
    "    { id: 'eng', title: 'Английский язык', topics: ENG_TOPICS }\n"
    "  ];"
)
if old_load not in text:
    raise SystemExit("Не найден блок загрузки предметов")
text = text.replace(old_load, new_load, 1)

old_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit' && s.subject !== 'bio' && s.subject !== 'geo' && s.subject !== 'hist' && s.subject !== 'inf' && s.subject !== 'mus') s.subject = 'math';"
new_valid = "    if (s.subject !== 'math' && s.subject !== 'rus' && s.subject !== 'rod' && s.subject !== 'lit' && s.subject !== 'bio' && s.subject !== 'geo' && s.subject !== 'hist' && s.subject !== 'inf' && s.subject !== 'mus' && s.subject !== 'eng') s.subject = 'math';"
if old_valid not in text:
    raise SystemExit("Не найдена проверка предмета")
text = text.replace(old_valid, new_valid, 1)

old_rollback = "    if (s.subject === 'mus' && !MUS_TOPICS.length) s.subject = 'math';"
if old_rollback not in text:
    raise SystemExit("Не найден откат предмета")
text = text.replace(old_rollback, old_rollback + "\n    if (s.subject === 'eng' && !ENG_TOPICS.length) s.subject = 'math';", 1)

if "информатика и музыка" not in text:
    raise SystemExit("Не найдены подписи предметов")
text = text.replace(
    "информатика и музыка",
    "информатика, музыка и английский язык",
)
if "<strong>9 предметов</strong>" not in text:
    raise SystemExit("Не найдено число предметов")
text = text.replace("<strong>9 предметов</strong>", "<strong>10 предметов</strong>")

path.write_text(text, encoding="utf-8", newline="\n")
print("Английский язык добавлен в index.html")
