import re, sys, markdown
src, out = sys.argv[1], sys.argv[2]
T = sys.argv[3] if len(sys.argv) > 3 else 'Инвест. Премаркет: исследование для команды'
SUB = sys.argv[4] if len(sys.argv) > 4 else 'Аудитория и экономика Т-Инвестиций, возможности T-Invest MCP, аналоги на рынке, идеи по четырём номинациям после судейства и топ-3 для теста. Собрано 31 октября 2026, все факты со ссылками.'
FOOT = sys.argv[5] if len(sys.argv) > 5 else 'Оценки идей ставил агент-судья по критериям: уже сделано ли, реально ли за 11 дней, проверяемо ли, регуляторный риск, ценность для бизнеса. Это ориентир для обсуждения, а не истина.'
md = open(src, encoding='utf-8').read()
md = re.sub(r'\A# .*\n', '', md, count=1)
# markdown lib needs blank line before lists
md = re.sub(r'(\S[^\n]*)\n(- |\d+\. )', r'\1\n\n\2', md)
body = markdown.markdown(md, extensions=['extra', 'sane_lists'])
def badge(m):
    title, score, verdict = m.group(1), m.group(2), m.group(3).lower()
    return f'<strong>{title}</strong> <span class="score {verdict}">{score} · {verdict}</span>'
body = re.sub(r'<strong>(.*?)\s[—-]\s([\d.,]+)(?:/10)?,\s*(keep|rework|kill)\.?</strong>', badge, body, flags=re.I)
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<title>{T}</title>
<style>
@page {{ size: A4; margin: 18mm 17mm 18mm 17mm; }}
:root {{ --fg:#1d1f24; --muted:#5d6270; --rule:#d6d2c8; --accent:#0f5f8c; --soft:#e3eef5; --keep:#2d6a4f; --keepsoft:#e2f0e8; --kill:#9a3b2e; --killsoft:#f6e6e2; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'PT Sans', 'Helvetica Neue', Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: var(--fg); margin: 0; }}
.cover {{ border-bottom: 2px solid var(--fg); padding-bottom: 14pt; margin-bottom: 6pt; }}
.eyebrow {{ font-family: Menlo, monospace; font-size: 8pt; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }}
h1 {{ font-family: 'PT Serif', Georgia, serif; font-size: 24pt; line-height: 1.1; margin: 6pt 0 8pt; }}
.cover p {{ color: var(--muted); margin: 0; }}
h2 {{ font-family: 'PT Serif', Georgia, serif; font-size: 16pt; margin: 22pt 0 8pt; padding-top: 8pt; border-top: 1.5pt solid var(--fg); break-after: avoid; }}
h3 {{ font-family: 'PT Serif', Georgia, serif; font-size: 12.5pt; margin: 14pt 0 6pt; break-after: avoid; }}
p {{ margin: 0 0 7pt; orphans: 3; widows: 3; }}
ul, ol {{ margin: 0 0 8pt; padding-left: 16pt; }}
li {{ margin-bottom: 4pt; }}
li::marker {{ color: var(--muted); }}
a {{ color: var(--accent); text-decoration: none; }}
code {{ font-family: Menlo, monospace; font-size: 8.5pt; background: #f3f1ec; border: 0.5pt solid var(--rule); border-radius: 3pt; padding: 0 3pt; overflow-wrap: anywhere; }}
hr {{ display: none; }}
strong {{ font-weight: 700; }}
.score {{ font-family: Menlo, monospace; font-size: 7.5pt; padding: 1pt 5pt; border-radius: 8pt; white-space: nowrap; background: var(--soft); color: var(--accent); }}
.score.keep {{ background: var(--keepsoft); color: var(--keep); }}
.score.kill {{ background: var(--killsoft); color: var(--kill); }}
.cover + h2 {{ border-top: none; padding-top: 0; margin-top: 16pt; }}
table {{ width: 100%; border-collapse: collapse; margin: 4pt 0 12pt; font-size: 9.5pt; break-inside: avoid; }}
th {{ text-align: left; font-weight: 700; border-bottom: 1pt solid var(--fg); padding: 4pt 8pt 4pt 0; }}
td {{ border-bottom: 0.5pt solid var(--rule); padding: 5pt 8pt 5pt 0; vertical-align: top; }}
td:last-child, th:last-child {{ padding-right: 0; }}
.callout {{ background: #f6f1e4; border-left: 3pt solid #b8860b; padding: 10pt 14pt 4pt; margin: 8pt 0 14pt; break-inside: avoid; }}
.callout h2 {{ border-top: none; padding-top: 0; margin-top: 0; }}
.foot {{ margin-top: 20pt; padding-top: 8pt; border-top: 0.5pt solid var(--rule); color: var(--muted); font-size: 8.5pt; }}
</style></head><body>
<div class="cover">
<div class="eyebrow">Хакатон Т-Инвестиций · заявки до 11 ноября 2026</div>
<h1>{T}</h1>
<p>{SUB}</p>
</div>
{body}
<div class="foot">{FOOT}</div>
</body></html>'''
open(out, 'w', encoding='utf-8').write(html)
print(len(html))
