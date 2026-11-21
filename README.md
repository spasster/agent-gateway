# Карточка проекта: рабочие документы команды

Ветка `card` репозитория agent-gateway. Здесь только тексты для очного дня 21.11.2026, кода нет. Код лежит в ветке `main`.

| Файл | Что внутри |
|---|---|
| `agent-gateway-dlya-komandy.md` | Сводка по идее: проблема, решение, что готово, план, роли, вопросы экспертам, новое с открытия |
| `kartochka-sprint1-otvety.md` | Ответы на поля 1–5 спринта 1, текст под каждым заголовком вставляется в поле целиком |
| `kartochka-sprint2-otvety.md` | Ответы на поля 5–8 спринта 2, материалы, направление, вопросы эксперту на чек |
| `sprint1-materialy.pdf` | Файл для поля 5: схема проблемы, результаты проверок, ссылки |
| `sprint1-materialy.html` | Исходник этого PDF |

Как забрать свежую версию: `git pull` в этой ветке или открыть файл на GitHub.

Как пересобрать PDF:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --no-pdf-header-footer --print-to-pdf=sprint1-materialy.pdf "file://$PWD/sprint1-materialy.html"
```
