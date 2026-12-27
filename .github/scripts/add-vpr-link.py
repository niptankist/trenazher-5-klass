from pathlib import Path

path = Path("index.html")
text = path.read_text(encoding="utf-8")

chip_old = (
    '    <div class="status-chips" aria-label="Твой прогресс">\n'
    '      <span class="chip" id="todayChip">Сегодня: 0 задач</span>'
)
chip_new = (
    '    <div class="status-chips" aria-label="Твой прогресс и разделы">\n'
    '      <a class="chip" href="vpr.html" style="text-decoration:none;background:var(--board);border-color:var(--board);color:var(--chalk)">Задания ВПР →</a>\n'
    '      <span class="chip" id="todayChip">Сегодня: 0 задач</span>'
)
hero_old = (
    '            <div><strong>Без таймера</strong><span>и без оценок</span></div>\n'
    '          </div>\n'
    '        </div>\n'
    '        <div class="hero-art" aria-hidden="true">'
)
hero_new = (
    '            <div><strong>Без таймера</strong><span>и без оценок</span></div>\n'
    '          </div>\n'
    '          <div style="margin-top:22px"><a class="btn btn-sun" href="vpr.html">Задания ВПР →</a></div>\n'
    '        </div>\n'
    '        <div class="hero-art" aria-hidden="true">'
)

if 'href="vpr.html"' not in text:
    if chip_old not in text:
        raise SystemExit("Не найден якорь панели для ссылки на vpr.html")
    if hero_old not in text:
        raise SystemExit("Не найден якорь первого экрана для ссылки на vpr.html")
    text = text.replace(chip_old, chip_new, 1).replace(hero_old, hero_new, 1)
    path.write_text(text, encoding="utf-8")
    print("Ссылка на vpr.html добавлена")
else:
    print("Ссылка на vpr.html уже есть")
