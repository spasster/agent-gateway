# Карточка проекта: рабочие документы команды

Ветка `card` репозитория agent-gateway. Здесь только тексты для очного дня 21.11.2026, кода нет. Код лежит в ветке `main`.

| Файл | Что внутри |
|---|---|
| `agent-gateway-dlya-komandy.md` | Сводка по идее: проблема, решение, что готово, план, роли, вопросы экспертам, новое с открытия |
| `SOSTOYANIE.md` | Что решено и что открыто, файл для входа в новый чат |
| `sprint1/kartochka-sprint1-otvety.md` | Ответы на поля 1–5 спринта 1, текст под каждым заголовком вставляется в поле целиком |
| `sprint1/sprint1-materialy.pdf` и `.html` | Файл для поля 5 и его исходник: схема проблемы, результаты проверок, ссылки |
| `sprint2/kartochka-sprint2-otvety.md` | Ответы на поля 5–8 спринта 2, материалы, направление, вопросы эксперту на чек |
| `sprint2/sprint2-materialy.pdf` и `.html` | Файл для поля «Материалы» и его исходник: схема решения, пример, сравнение подходов, результаты проверок, ссылки |

Каждый спринт лежит в своей папке `sprintN/`.

Как забрать свежую версию: `git pull` в этой ветке или открыть файл на GitHub.

Как пересобрать PDF:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --no-pdf-header-footer --print-to-pdf=sprintN-materialy.pdf "file://$PWD/sprintN-materialy.html"   # из папки sprintN/
```
