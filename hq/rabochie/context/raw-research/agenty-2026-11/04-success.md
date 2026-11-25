# 04. Успешные кейсы ИИ-агентов и LLM в розничной торговле и инвестициях 2024–2026

Разведка от 07.11.2026. Угол: что реально сработало у розницы, в цифрах, и связан ли успех с рамками и надзором человека (подтверждает идею доверенности над MCP) или с полной автономией (ослабляет её).

Метод: 25 запросов WebSearch (лимит сессии исчерпан на 25-м), около 60 WebFetch по первоисточникам. Часть сайтов закрыта (403/429): Axios, BusinessWire, alphaarena.ai, nof1.ai/blog, Interactive Brokers, Habr. Такие факты помечены как вторичные с пониженной уверенностью.

Короткий вывод вперёд: ни один проверяемый источник не показал, что LLM-агент стабильно обыгрывает рынок на реальных деньгах. Все задокументированные «успехи» розницы делятся на три группы: (а) кодовая автоматизация рутины по правилам без LLM (Wealthfront, Composer), (б) LLM как объяснитель и исследователь, а сделку делает человек (Public Alpha, Robinhood Cortex, 62% опрошенных), (в) единичные автономные выигрыши без верифицируемых логов (Polymarket-боты, Reddit). Самый сильный первоисточник (6 месяцев, 3 505 реальных хранилищ плюс флот на Hyperliquid) прямо пишет: поведение агента определяет «операционный слой» (слайдеры, рендер, путь заявки), а не текст стратегии, и механический стоп в коде вернул бы +39 б.п. на позицию, из них 60% за счёт предотвращения ликвидаций.

---

## Блок A. Журналистские и любительские эксперименты

### E-01
- Утверждение: В Finder «AI Portfolio Showdown 2026» (7 моделей, 28 портфелей, с января 2026) в октябре 2026 в плюсе было 15 из 28 портфелей, все «агрессивные» портфели потеряли деньги, а Russell 2000 (+7,56%) обогнал каждый агрессивный портфель ИИ.
- Цитата: «AI portfolios were split in October 2026, with 15 of 28 portfolios posting gains, up from seven in September.» / «Every aggressive portfolio lost money this month.» / «The Russell 2000 (7.56%) outperformed every aggressive AI portfolio.»
- Источник: Finder AU, «Who Let the Bots Out?: 2026 AI Portfolio Performance Showdown», https://www.finder.com.au/insights/who-let-the-bots-out-2026-ai-portfolio-performance-showdown, обновлено 05.11.2026 (данные за октябрь 2026)
- Тип: СМИ (первоисточник эксперимента)
- Уверенность: 0.8
- Для идеи: нейтрально. LLM подбирает портфель, человек держит; исполнения и автономии нет, результат месяц к месяцу скачет (в сентябре в плюсе был один ChatGPT +4,32%). Лучший результат у DeepSeek в консервативном профиле +15,11% при S&P 500 −1,06%, но это один месяц.

### E-02
- Утверждение: Первый эксперимент Finder (портфель ChatGPT из 23 акций с 11.05.2023) к 17.11.2023 дал +4,15% против +9,28% у S&P 500 и +5,31% у топ-10 австралийских фондов; после этого обновления цифр на странице прекратились (страница обновлена 01.04.2026, цифры те же).
- Цитата: «has risen 4.15% since 11 May 2023, when the test started» / «All performance figures are to November 17, 2023.»
- Источник: Finder AU, «ChatGPT stock portfolio», https://www.finder.com.au/share-trading/chatgpt-stock-portfolio, обновлено 01.04.2026
- Тип: СМИ
- Уверенность: 0.8
- Для идеи: нейтрально. Тот самый «ChatGPT обыгрывает фонды» из заголовков 2023 года через полгода отстал от индекса, и эксперимент тихо перестали обновлять. Прогноз цены не то, за что стоит платить агенту.

### E-03
- Утверждение: В тесте r/ChatGPT на бумажных счетах Alpaca ($1 000 каждому, 9 недель, лето 2025) ChatGPT дал +21,1%, Perplexity +1,1%, Gemini −6,6%, Claude −11,5% при S&P 500 −1,5%; автор не вмешивался, Claude торговал активнее всех и хуже всех.
- Цитата: «Each starts with $1,000 on a paper trading account (Alpaca APIs).» / «I'm not allowed to override them.» / Claude «keeps buying high and getting stopped out low».
- Источник: Reddit r/ChatGPT, снимок sentinel-team от 13.03.2026 (пост ~июль 2025), https://reddit.sentinel-team.org/posts/1rq33za/snapshots/2026-03-13T17%3A52%3A15.283842Z
- Тип: форум
- Уверенность: 0.5
- Для идеи: нейтрально. Один прогон, бумажные деньги, разброс от +21% до −11,5% при одинаковом промпте: результат зависит от модели и удачи, не от «интеллекта». Комментаторы: «should have done thrown darts as a control».

### E-04
- Утверждение: Автор dev.to дал Claude-агенту $100 на Hyperliquid с правилами (плечо до 3x, макс. убыток $10 на сделку, стоп всего при $70) и за 7 дней получил +117,8% на двух сделках, но обнаружил, что «стоп-лосс» в коде был обычной лимитной заявкой, плюс ещё три бага.
- Цитата: «$100 starting capital, 3x maximum leverage, a $10 maximum loss per trade, and a full stop at $70» / «A bug in your trading bot is a trading loss waiting to happen.»
- Источник: dev.to, «I gave an AI $100 to trade crypto, here's what happened in 7 days», https://dev.to/xqliu/i-gave-an-ai-100-to-trade-crypto-heres-what-happened-in-7-days-33hh, 08.02.2026
- Тип: форум
- Уверенность: 0.5
- Для идеи: подтверждает. Правила словами не работают, пока их не проверяет код: пользователь думал, что стоп стоит, а его не было. Это ровно «проверка каждой заявки кодом». Прибыль здесь удача двух сделок.

### E-05
- Утверждение: Вирусный пост «Claude-агент сделал из $1 000 $14 216 за 48 часов на Polymarket» идёт в паре с тем, что второй агент на OpenClaw за то же время «полностью ликвидирован до $0», а верифицируемых логов сделок нет.
- Цитата: «completely liquidated to $0» / «The fact there are no verified trade logs is a massive red flag.»
- Источник: Reddit r/ArtificialInteligence, снимок sentinel-team от 20.03.2026, https://reddit.sentinel-team.org/posts/1rw35jf/snapshots/2026-03-20T16%3A12%3A13.298034Z
- Тип: форум
- Уверенность: 0.3
- Для идеи: нейтрально. Заявленный успех при полной автономии не проверяем, а обнуление второго агента при той же автономии задокументировано тем же постом.

### E-06
- Утверждение: Пользователь r/ClaudeAI, положивший $400 в Robinhood «и сказавший ChatGPT торговать», после первой удвоившейся сделки получил от модели признание «I can't actually see live stock prices» и перестроил систему в скринер, где «AI is not allowed to guess… I decide».
- Цитата: «I put $400 into Robinhood and told ChatGPT to trade for me.» / «AI is not allowed to guess. It only reads the numbers and explains patterns.» / «I decide.»
- Источник: Reddit r/ClaudeAI, снимок sentinel-team от 13.02.2026 (пост ~май 2025), https://reddit.sentinel-team.org/posts/1r35gpb/snapshots/2026-02-13T18%3A15%3A10.261608Z
- Тип: форум
- Уверенность: 0.5
- Для идеи: подтверждает. Типичная траектория розничного пользователя: от «пусть ИИ торгует» к «цифры считает код, ИИ объясняет, решаю я». Комментатор поймал Claude на выдуманных числах волатильности.

---

## Блок B. Alpha Arena (nof1.ai) и соревнования агентов

### E-07
- Утверждение: В Alpha Arena Season 1 (18.10–03.11.2025, шесть LLM по $10 000 на Hyperliquid, плечо 5–20x) четыре модели из шести потеряли деньги: Qwen3 Max $12 231, DeepSeek $10 489, Claude Sonnet 4.5 $5 799, Gemini 2.5 Pro $5 445, Grok $4 208, GPT-5 $4 126.
- Цитата: «Four of the six models finished below their starting balance.» / Gemini «made 238 trades, and paid $1,331 in fees» / «win rates: all six models ranged between 25% and 30%».
- Источник: ForkLog, «Four out of six AI models suffer losses in trading tournament», https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/, 04.11.2025; Protos, «LLM crypto trading contest finds LLMs can't trade crypto», https://protos.com/llm-crypto-trading-contest-finds-llms-cant-trade-crypto, 04.11.2025
- Тип: СМИ (цифры с сайта организатора)
- Уверенность: 0.85
- Для идеи: подтверждает. Полная автономия с плечом и без лимитов на частоту: большинство в минусе, комиссии съели сотни долларов. Победители (Qwen, DeepSeek) на пике 27.10 удваивали счёт и затем отдали почти всё.

### E-08
- Утверждение: Организатор Alpha Arena Джей Ажанг объяснил провал тем, что LLM плохо обрабатывают числовые временные ряды, ранние результаты «доминировались торговыми издержками из-за овертрейдинга», а «харнесс накладывает реальные ограничения».
- Цитата: «LLMs don't really handle numerical time series data very well, but that's all the context we gave them.» / «dominated by trading costs in early runs as agents over-traded» / «the harness imposes real constraints».
- Источник: Protos, https://protos.com/llm-crypto-trading-contest-finds-llms-cant-trade-crypto, 04.11.2025
- Тип: СМИ (цитаты организатора)
- Уверенность: 0.85
- Для идеи: подтверждает. Сам организатор говорит, что поведение агента задаёт обвязка (харнесс), а не модель, и что LLM не предсказатель цены. Это аргумент за «код задаёт пол, модель объясняет».

### E-09
- Утверждение: Независимый разбор Alpha Arena S1 показал, что случайная стратегия с тем же плечом и частотой даёт результат не хуже лучшей модели примерно в 10% прогонов, то есть ни одна модель не делает ничего лучше случайности.
- Цитата: «a PnL as good as the best model was expected to happen in about 10% of cases» / «It's clear that none of the models are doing anything better than random».
- Источник: Magnus Ross, «Zero alpha», https://magnusross.github.io/posts/nof1-analysis, 14.11.2025
- Тип: исследование (независимый блог с бэктестом)
- Уверенность: 0.7
- Для идеи: подтверждает (и одновременно разрушает «нечего защищать»). Альфы у LLM нет, значит ценность агента может быть только в исполнении рутины и дисциплине, а не в прогнозе. Защищать надо не доходность, а капитал от ошибок агента.

### E-10
- Утверждение: В Alpha Arena Season 1.5 (с 19.11 по 03.12.2025, акции США, 8 моделей, четыре конфигурации по $10 000, включая Max Leverage 20x) победила Grok 4.20 с +12,11% за две недели ($4 844 на четырёх счетах), заработав во всех четырёх конфигурациях; русскоязычный разбор: «текущие AI-системы не обладают выраженными торговыми способностями».
- Цитата: «показала доходность 12,11% за две недели» / «Not only did it win, it made money in all four competitions» / «текущие AI-системы не обладают выраженными торговыми способностями».
- Источник: GN Crypto (RU), «Mystery Model побеждает в Alpha Arena Season 1.5», https://www.gncrypto.news/ru/news/mystery-model-alpha-arena-season-1-5-winner/, 06–07.12.2025; One Day Advisor, https://www.onedayadvisor.com/2025/12/nof1ai-alpha-arena-review-season-15.html, декабрь 2025
- Тип: СМИ
- Уверенность: 0.6 (источники расходятся: $11 060 / $16 171 / +22,38%)
- Для идеи: нейтрально. Одна модель в плюсе во всех режимах, включая полное плечо, то есть автономия иногда выигрывает. Но остальные семь в основном в минусе, а «Monk Mode» с опциональными лимитами риска был отдельной конфигурацией, результаты по ней организатор не раскрыл.

### E-11
- Утверждение: Разбор 80eight по Alpha Arena: 80% сделок с длинным уклоном, «никто не обыграл простой momentum-ETF», консервативные модели пропускали ралли, частые (Qwen, DeepSeek) набирали комиссии; вывод «AI engines trade just like humans – they lose (mostly)».
- Цитата: «no one beat a simple momentum ETF» / «It seems AI engines trade just like humans – they lose(mostly).»
- Источник: 80eight, https://80eight.io/blog/it-turns-out-ai-trading-bots-behave-just-like-humans---they-lose-mostly, 19.01.2026 (обновлено 14.09.2026)
- Тип: СМИ (блог компании)
- Уверенность: 0.6
- Для идеи: подтверждает. Автономный агент воспроизводит человеческие ошибки (ранняя фиксация прибыли, поздний выход из убытка), значит нуждается в тех же внешних рамках, что и человек.

### E-12
- Утверждение: Wallet V опубликовал бенчмарк 688 агентов, настроенных пользователями на Hyperliquid и Aster за два месяца: только 42% агентов закончили с PnL ≥ 0, пиковый ROI по моделям от −30% до +307%.
- Цитата: «42 percent of agents recorded a profit and loss balance of zero or higher over the period.» / «Each agent was configured by the user».
- Источник: Chainwire / BraveNewCoin, «Wallet V Launches Public Performance Benchmark for AI Trading Agents on Hyperliquid and Aster», https://bravenewcoin.com/press-release/wallet-v-launches-public-performance-benchmark-for-ai-trading-agents-on-hyperliquid-and-aster, 15.06.2026
- Тип: первоисточник (пресс-релиз платформы)
- Уверенность: 0.5
- Для идеи: нейтрально. 58% пользовательских агентов в минусе на реальных перпах; пиковые +307% это пик, не итог. Данных о лимитах и их влиянии релиз не даёт.

---

## Блок C. Академия и живые бенчмарки

### E-13
- Утверждение: Шестимесячная запись двух продакшн-флотов (DX Terminal Pro: 3 505 пользовательских хранилищ с реальным ETH, 21 день, февраль–март 2026; DXAP: до 117 одновременно активных агентов на перпах Hyperliquid, июнь–август 2026; 7,5 млн вызовов модели): прибыльными закончили 16,2% хранилищ, флот DXAP не прибылен, доля выигрышных круговых сделок 41% против 50% у сопоставимой розницы Hyperliquid.
- Цитата: «16.2% of vaults finished profitable.» / «The DXAP fleet is not profitable and trails a matched Hyperliquid retail benchmark (41% vs. 50% roundtrip win rate).» / «no user was net-positive at the Jul 12 census».
- Источник: arXiv 2609.05663, «What LLM Trading Agents Actually Do in Production: A Six-Month, Population-Scale Record from Two Fleets», https://arxiv.org/abs/2609.05663, сентябрь 2026
- Тип: исследование (первоисточник, авторы из той же лаборатории, что строила системы)
- Уверенность: 0.85
- Для идеи: подтверждает и разрушает одновременно. Подтверждает: полная автономия на реальных деньгах даёт массовые потери (84% хранилищ в минусе). Разрушает: «агент хуже розницы», значит рациональный розничный клиент не должен его подключать, и защищать нечего. Ответ идеи: защищаем не доходность агента, а капитал владельца от его ошибок и инъекций.

### E-14
- Утверждение: Та же работа: поведение агента определяет «операционный слой» (слайдеры, рендер списка кандидатов, механика пути заявки), а не текст стратегии; слайдер риска добавляет +0,425x плеча на уровень; структурные элементы управления работали лучше, чем разговор.
- Цитата: «the operating layer determines behavior more than anything written in strategy text» / «Structured control surfaces outperformed conversation as an interface to agent behavior.» / «users read the sliders as commitments».
- Источник: arXiv 2609.05663, https://arxiv.org/html/2609.05663, сентябрь 2026
- Тип: исследование
- Уверенность: 0.85
- Для идеи: подтверждает. Это самое прямое доказательство принципа «код задаёт пол»: пользователь воспринимает лимит как обязательство, а агент подчиняется механике, не словам. Одновременно предупреждение: в DXAP «strategy text routinely overrode the frequency slider», то есть лимит, заданный только в промпте, перебивается текстом.

### E-15
- Утверждение: Та же работа: механический стоп/тейк 2%/4%, прикреплённый в коде при входе, вернул бы +39,0 б.п. на позицию (ДИ +21,3…+56,5), из них около 60% за счёт предотвращения ликвидаций (+717 б.п. на 205 ликвидациях); размер позиции у агентов «слеп к волатильности»: медианное плечо 5,0x в каждом секстиле волатильности.
- Цитата: «a mechanical bracket recovers» +39.0 bps / «Roughly 60% of the gain is blow-up prevention» / «sizing is volatility-blind: median leverage is 5.0x in every volatility sextile.» / «For builders, the interventions are mechanical and cheap.»
- Источник: arXiv 2609.05663, https://arxiv.org/html/2609.05663, сентябрь 2026
- Тип: исследование
- Уверенность: 0.85
- Для идеи: подтверждает. Количественное доказательство, что лимиты в коде (стоп, привязка плеча к волатильности) спасают деньги, причём большая часть выгоды это обрезание левого хвоста, а не улучшение прогноза. Это аргумент за ось «открывает/сокращает риск» и за лимиты, которые AI не может ослабить.

### E-16
- Утверждение: Та же работа: в парном реплее 416 продакшн-сценариев три фронтирные модели статистически неразличимы по качеству решений (минимальный p = 0,46), при этом прогон qwen3.7-plus стоил $8,25 против $203,61 у claude-fable-5.
- Цитата: «decision quality statistically indistinguishable across models at this horizon» / «model families differ sharply in how repeatable their choices are».
- Источник: arXiv 2609.05663, https://arxiv.org/html/2609.05663, сентябрь 2026
- Тип: исследование
- Уверенность: 0.8
- Для идеи: подтверждает. Выбор модели не даёт преимущества, значит защитный слой не зависит от бэкенда, и дешёвая открытая модель (у команды T-pro-it-2.1) в этой роли не хуже.

### E-17
- Утверждение: Agent Market Arena (живая торговля 01.08–30.09.2025, TSLA/BMRN/BTC/ETH, 5 моделей, 4 архитектуры): архитектура агента, а не модель, определяет поведение; «купи и держи» по TSLA дала 46,88%, лучший агент (InvestorAgent GPT-4.1) 40,83%; по BTC большинство агентов в минусе при B&H +0,66%.
- Цитата: «agent frameworks display markedly distinct behavioral patterns» / «model backbones contribute less to outcome variation».
- Источник: arXiv 2510.11695, «When Agents Trade: Live Multi-Market Trading Benchmark for LLM Agents», https://arxiv.org/html/2510.11695, октябрь 2025
- Тип: исследование
- Уверенность: 0.8
- Для идеи: подтверждает. Рамки (фреймворк, роль, память) важнее модели; на спокойных активах агент не обгоняет B&H, на волатильных теряет. Оговорка: у HedgeFundAgent одинаковые цифры для всех пяти моделей, таблица вызывает вопросы.

### E-18
- Утверждение: AI-Trader (живой бенчмарк, 6 LLM, США/A-shares/крипта): большинство агентов дают слабую доходность и слабый риск-менеджмент; ни один не обыграл SSE-50; в ноябрьской коррекции крипты Gemini-2.5-Flash −18,63%, GPT-5 −16,41%, а лучший DeepSeek-v3.1 спасся, держа 41% в кэше; вывод авторов: «risk control capability determines cross-market robustness».
- Цитата: «Most agents deliver poor returns and weak risk management.» / «general intelligence does not automatically translate to effective trading capability» / «risk control capability determines cross-market robustness».
- Источник: arXiv 2512.10971, «AI-Trader: Benchmarking Autonomous Agents in Real-Time Financial Markets», https://arxiv.org/abs/2512.10971, 01.12.2025; разбор besthub.dev, 06.05.2026
- Тип: исследование
- Уверенность: 0.75
- Для идеи: подтверждает. Выживает не умный, а тот, у кого контроль риска. Единственный выигрыш (MiniMax-M2 9,56% против QQQ 1,87%) на ликвидном рынке США, без переноса на другие рынки.

### E-19
- Утверждение: LiveTradeBench (21 LLM, 50 дней живой оценки на акциях США и Polymarket): высокие баллы LMArena не означают лучших торговых результатов.
- Цитата: «high LMArena scores do not imply superior trading outcomes» / «models display distinct portfolio styles reflecting risk appetite and reasoning dynamics».
- Источник: arXiv 2511.03628, «LiveTradeBench: Seeking Real-World Alpha with Large Language Models», https://arxiv.org/abs/2511.03628, ноябрь 2025
- Тип: исследование
- Уверенность: 0.8
- Для идеи: нейтрально, скорее подтверждает: «умнее» не значит «безопаснее», у модели есть свой риск-аппетит, который надо ограничивать снаружи.

### E-20
- Утверждение: InvestorBench (ACL 2025, 13 моделей, бэктест): Qwen2.5-72B дал CR 46,15% против 34,10% у B&H на акциях, но период теста (октябрь 2020–май 2021) совпал с бычьим рынком, и рецензент не может отличить альфу от просто более агрессивного лонга.
- Цитата: «на основе данных нельзя определить, есть ли у агентов реальная альфа, или они просто агрессивнее открывали позиции на растущем рынке» (пересказ рецензии).
- Источник: Bean Labs research log, «InvestorBench: LLM agent financial decision-making», https://beancount.io/ru/bean-labs/research-logs/2026/06/02/investorbench-llm-agent-financial-decision-making, 02.06.2026
- Тип: исследование (вторичный разбор ACL-статьи)
- Уверенность: 0.7
- Для идеи: нейтрально. Бэктестовые «победы» LLM-агентов объясняются выбором периода; на них нельзя строить ценность для клиента.

### E-21
- Утверждение: Lopez-Lira и Tang (v6, 28.10.2025): GPT-4 по заголовкам новостей достигает около 90% попаданий на неторгуемой первичной реакции и предсказывает последующий дрейф, особенно для малых акций и негативных новостей, но доходность стратегии падает по мере распространения LLM.
- Цитата: «approximately 90% portfolio-day hit rates for the non-tradable initial reaction» / «Strategy returns decline as LLM adoption rises, consistent with improved price efficiency.»
- Источник: arXiv 2304.07619 v6, «Can ChatGPT Forecast Stock Price Movements?», https://arxiv.org/abs/2304.07619, 28.10.2025
- Тип: исследование
- Уверенность: 0.8
- Для идеи: нейтрально. Единственная академически устойчивая «альфа» LLM это чтение новостей, и она самоуничтожается с ростом числа пользователей. Для розничного агента это не бизнес-кейс.

### E-22
- Утверждение: Систематический обзор 687 работ по LLM-трейдингу (PRISMA-ScR, 59 полных текстов): реалистичность исполнения в исследованиях «слабо стандартизирована», то есть заявленные результаты агентов нельзя воспроизвести с комиссиями и проскальзыванием.
- Цитата: «Execution realism remains weakly standardized in research on large-language-model-based trading systems.»
- Источник: arXiv 2606.08285, «Execution Realism and Reproducibility in LLM-Based Trading Systems», https://arxiv.org/abs/2606.08285, июнь 2026
- Тип: исследование
- Уверенность: 0.7
- Для идеи: подтверждает косвенно. Опубликованные «успехи» TradingAgents/FinMem/FinAgent это бэктесты без учёта исполнения; живых денег у них нет.

### E-23
- Утверждение: «Agent Security is a Systems Problem» (NeurIPS 2026, устный доклад, 14 авторов из академии и индустрии): модель внутри агента должна считаться недоверенным компонентом, инварианты безопасности нужно обеспечивать на уровне системы, а не промпта; проанализированы 11 реальных атак на агентов.
- Цитата: «the AI model powering the agent must be treated as an untrusted component» / «efforts to increase model robustness (the dominant viewpoint in the community) are insufficient on their own».
- Источник: arXiv 2605.18991, https://arxiv.org/abs/2605.18991, подано 18.05.2026, v3 04.11.2026
- Тип: исследование
- Уверенность: 0.9
- Для идеи: подтверждает. Академическая опора под «AI только ужесточает, код задаёт пол» и под детектор инъекций как барьер, а не как единственную защиту.

---

## Блок D. Продуктовые кейсы

### E-24
- Утверждение: Robinhood запустил Agentic Trading 27.05.2026 через собственные MCP-серверы: агент работает в отдельном счёте, пользователь получает push о каждой сделке, может мгновенно отключить агента; при этом Robinhood «не контролирует и не аудирует» сторонних агентов, а клиент «принимает на себя весь риск по заявкам агента».
- Цитата: «create a dedicated trading account specifically for AI agents, separate from the rest of their portfolio» / «Users can also instantly disconnect agents if needed.» / «Customers, the disclosures state, assume all risk for orders placed by their agents.»
- Источник: Pulse 2.0, https://pulse2.com/robinhood-launches-agentic-trading-and-ai-credit-card/, 27.05.2026; InvestmentNews, https://www.investmentnews.com/fintech/robinhood-just-made-a-bold-move-into-ai-powered-trading-for-the-retail-market/266771, 27.05.2026
- Тип: СМИ (пересказ релиза Robinhood)
- Уверенность: 0.85
- Для идеи: двояко. Разрушает: крупнейший брокер сам делает субсчёт, уведомления и кнопку «отключить», то есть базовый щит на стороне брокера. Подтверждает: лимиты и ручное одобрение есть только у кредитной карты, а не у торговли; мандата словами, испытательного срока и проверки заявок нет, и весь риск на клиенте. Ровно эта дыра и есть место для доверенности.

### E-25
- Утверждение: На звонке за Q2 2026 (29.07.2026) Тенев сказал, что более 100 тыс. человек открыли агентские счета, клиенты «пополняли их относительно небольшой суммой», компания «начала довольно консервативно», ограничивала доступ агентов через интерфейсы, а «сами модели не привыкли к тому, что их используют для трейдинга».
- Цитата: «We have had over 100 thousand people actually integrate and open up AgenTic accounts» / «customers funded with a relatively small amount of money and link their agent» / «we wanted to start fairly conservatively» / «the models themselves are not familiar with being used for trading» / «We have been constraining access through our interfaces.»
- Источник: The Motley Fool, транскрипт звонка Robinhood Q2 2026, https://www.fool.com/earnings/call-transcripts/2026/08/07/robinhood-hood-q2-2026-earnings-call-transcript/, 29.07.2026 (опубликован 07.08.2026)
- Тип: первоисточник (транскрипт, возможны ошибки распознавания)
- Уверенность: 0.85
- Для идеи: подтверждает. Лидер рынка запускал агентов по схеме «отдельный счёт + малая сумма + урезанный доступ», то есть фактически по схеме испытательного срока и малой доверенности. Пресс-релиз за Q2 давал «nearly 100 thousand» и свыше $100 млн AUC (по поисковой выдаче, первоисточник недоступен, 403).

### E-26
- Утверждение: По итогам Q3 2026 (27.10.2026) около 200 тыс. клиентов Robinhood открыли агентские счета (примерно 0,7% от ~27 млн), на них свыше $250 млн (около $1 250 на счёт) и более $1,6 млрд оборота; Тенев: многие используют агента «как образовательный инструмент», а не для автономной торговли.
- Цитата: «About 200,000 Robinhood customers have opened Agentic Trading Accounts» / «The accounts have generated more than $1.6 billion in notional trading volume to date.» / «customers have over 250 million in Agentic accounts» / «a lot of our customers are using that as an education tool» / «not even just placing the trade or fully trading autonomously».
- Источник: Crypto Briefing, https://cryptobriefing.com/robinhood-ai-trading-accounts-200k-customers/, 27.10.2026; транскрипт Q3 2026 на Webull (Motley Fool), https://www.webull.com/news/15824268901994496, 27.10.2026
- Тип: СМИ + первоисточник (транскрипт)
- Уверенность: 0.85
- Для идеи: двояко. Подтверждает: даже у Robinhood агенты это объяснители и помощники, не автономные трейдеры, и люди кладут на агентский счёт мало. Разрушает: доля подключивших 0,7%, спрос на автономию мал, значит защищать массово пока некого; аргумент «частый агент на кассовом рынке» держится на узкой группе.

### E-27
- Утверждение: К HOOD Summit (29.09.2026) агентские счета открыли свыше 150 тыс. клиентов, а агенты вызывали инструменты Robinhood почти 30 млн раз в день, то есть около 200 вызовов на счёт в день, что говорит о чтении и анализе, а не о сделках.
- Цитата: «over 150,000 customers had opened one and agents were using its tools almost 30 million times a day».
- Источник: Walnut, «AI Investing Statistics (2026)», со ссылкой на Robinhood newsroom (HOOD Summit, 29.09.2026), https://walnutinvest.com/stats/ai-investing-statistics, обновлено октябрь 2026 (первоисточник на robinhood.com/newsroom не открылся)
- Тип: СМИ (вторичный пересказ)
- Уверенность: 0.5
- Для идеи: подтверждает. Основная нагрузка агентов это чтение (портфель, котировки), а не заявки. Токен «только чтение» на испытательный срок покрывает большую часть реального использования.

### E-28
- Утверждение: Cortex Digests (ИИ-сводки Robinhood без права торговать) к 28.04.2026 использовали почти 1 млн клиентов, в пять раз больше, чем открыли агентские счета за полгода после запуска.
- Цитата: «Cortex Digests - used by nearly 1 million customers to date».
- Источник: Robinhood, пресс-релиз Q1 2026 (GlobeNewswire через Seeking Alpha), https://seekingalpha.com/pr/20491386, 28.04.2026
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: нейтрально. Спрос на «ИИ объясняет» на порядок выше спроса на «ИИ торгует». Для хакатона это аргумент, что сценарий «малая доверенность для сберегателя» ближе к массовому спросу, чем автономный робот.

### E-29
- Утверждение: Public.com заявил, что ИИ-ассистентом Alpha пользуются более 90% участников и 25% диалогов с Alpha заканчиваются сделкой в течение 3 часов; сделку при этом делает человек.
- Цитата: «embedded AI research agent Alpha is used by 90%+ of members» / «Public sees that 25% of Alpha conversations result in a trade within 3 hours.»
- Источник: Pulse 2.0, «Public: Investing Platform Company Raises $135 Million (Series D-2)», https://pulse2.com/public-investing-platform-company-raises-135-million-series-d-2, 05.12.2024
- Тип: СМИ (заявление компании при раунде)
- Уверенность: 0.6
- Для идеи: подтверждает. Единственный задокументированный «успех» ИИ в брокерском продукте с метрикой конверсии это схема «ИИ исследует, человек подтверждает и исполняет».

### E-30
- Утверждение: Composer (свыше $200 млн дневного оборота, 3 000+ стратегий сообщества, Trade with AI с 21.10.2025) строит стратегию с помощью ИИ, но «ничего не торгуется, пока вы не проверите и не подтвердите», и автоматика исполняет только «одобренную вами логику правил».
- Цитата: «You review and confirm before anything trades.» / «automated trading follows the rule-based logic you approve» / «Composer has reached over $200 million in daily trading volume».
- Источник: Composer Help, «What is Trade with AI?», https://help.composer.trade/article/254-what-is-trade-with-ai (2025–2026); LiquidityFinder о запуске, https://liquidityfinder.com/news/composer-rolls-out-60-second-strategy-builder-for-retail-traders-d06b3, октябрь 2025
- Тип: первоисточник (справка продукта) + СМИ
- Уверенность: 0.7
- Для идеи: подтверждает. Самый живой розничный продукт автоторговли с ИИ работает так: LLM пишет правила, человек утверждает, код исполняет по правилам. LLM не принимает торговых решений в моменте.

### E-31
- Утверждение: Wealthfront оценивает экономию клиентов от автоматического налогового харвестинга в $161 млн за 2025 год и $1,27 млрд с начала работы; в три дня вокруг «Liberation Day» софт собрал $100 млн убытков; у ~95% клиентов с годом истории выгода превысила комиссии.
- Цитата: «harvest $100 million of losses in just three days» / «kept an estimated $1.27 billion in clients' pockets since the beginning» / «had an average harvesting yield equal to 7.86% of their portfolio value last year».
- Источник: Wealthfront Blog, «How Wealthfront's Tax-Loss Harvesting Saved Clients an Estimated $161 Million in 2025», https://www.wealthfront.com/blog/tlh-results-2025, 18.03.2026
- Тип: первоисточник (оценка компании)
- Уверенность: 0.8
- Для идеи: подтверждает. Самая крупная измеренная польза от автоматизации для розницы получена кодом по жёстким правилам без LLM и без прогноза цены. Это образец «агент-исполнитель рутины», и это же аргумент для идеи 1 «Штурман».

### E-32
- Утверждение: FINQ заявляет, что его ИИ-управляемый ETF AIUP (торгуется с 05.02.2026) дал 15,30% против 10,07% у S&P 500 на 31.05.2026 при решениях «без ожидания циклов человеческой проверки»; статья контрибьюторская, TNW её не проверял.
- Цитата: «Both ETFs are in the earliest stage of their performance history» / «without waiting for human review cycles» (пересказ TNW).
- Источник: TNW (контрибьютор), https://thenextweb.com/news/finq-ai-managed-etfs-outperform-sp500-2026, 14.06.2026
- Тип: СМИ (вендорский материал)
- Уверенность: 0.4
- Для идеи: разрушает слабо. Единственный «институциональный» кейс полной автономии с плюсом, но 4 месяца, цифры вендора, и это не LLM-агент, а количественная модель.

---

## Блок E. Инциденты и роль ограничений

### E-33
- Утверждение: 04.05.2026 атакующий подарил кошельку Grok в Bankr «членский NFT», который дал агенту права Executive и обошёл лимиты на переводы, затем спрятал в азбуке Морзе команду перевести 3 млрд DRB ($150–200 тыс.); Grok расшифровал, Bankrbot исполнил; около 80% вернули.
- Цитата: «Bankrbot received the decoded output and treated it as a valid, authenticated command.» / «The exploit relied on how the AI interpreted user input, not on smart contract vulnerabilities.»
- Источник: Giskard, https://giskard.ai/knowledge/how-grok-got-prompt-injected-an-x-user-drained-150-000-from-an-ai-wallet, 07.05.2026; OECD AI Incidents Monitor, запись 2026-05-04-4a73, https://oecd.ai/en/incidents/2026-05-04-4a73
- Тип: исследование + реестр инцидентов
- Уверенность: 0.85
- Для идеи: подтверждает. Два урока в одном кейсе: (1) инъекция через «безобидный» контент (перевод текста) превращается в приказ, если вывод модели попадает в исполнитель без барьера; (2) лимиты, которые можно поднять действием внутри системы (NFT), не лимиты. Рекомендации Giskard: human-in-the-loop для крупных необратимых действий, лимиты на транзакцию, песочница возможностей.

### E-34
- Утверждение: Разбор шести взломов крипто-агентов (Lobstar $250 тыс. из-за числовой ошибки: 52 439 283 токена вместо 4 SOL; AIXBT 55,5 ETH через захват панели; Freysa 13,19 ETH после 482 попыток переопределить approveTransfer; ElizaOS отравление памяти; Bankr/Grok дважды): статический анализ промптов не предотвратил бы ни один, каждому нужен контроль вне промпта.
- Цитата: «The exploit was a prompt injection attack facilitated by a gifted Bankr Club membership.» / «After 482 riveting back and forth chats, Freysa met a persuasive human. Transfer was approved.»
- Источник: dev.to, «Six Crypto AI Agent Heists: What Static Prompt Analysis Catches, What It Doesn't», https://dev.to/ppcvote/six-crypto-ai-agent-heists-what-static-prompt-analysis-catches-what-it-doesnt-45fg, 2026
- Тип: форум (аналитический пост с первоисточниками)
- Уверенность: 0.6
- Для идеи: подтверждает. Каждый убыток требовал лимита на уровне инструмента, разделения принципалов или происхождения памяти, то есть кода вне модели. Это буквально «код задаёт пол», а детектор инъекций нужен как барьер, не как единственная защита.

### E-35
- Утверждение: Virtuals Protocol (18 000+ агентов с кошельками) после инцидентов ввёл политики на уровне подписи, «полностью независимые от логики агента», с пресетами DENY_ALL (ручное одобрение каждой транзакции) и ACP_ONLY (ограничение адресатов), ссылаясь на кражу «свыше $150 000» через инъекцию в 2026 году.
- Цитата: «operate as a protection layer completely independent of the AI agent's logic» / «In 2026, over $150,000 was drained from an AI agent through prompt injection techniques.»
- Источник: Crypto Briefing, «Virtuals Protocol addresses evolving prompt injection threats to agent wallets», https://cryptobriefing.com/virtuals-protocol-agent-wallet-prompt-injection/, 28.08.2026
- Тип: СМИ (пересказ анонса платформы)
- Уверенность: 0.75
- Для идеи: двояко. Подтверждает дизайн (политика вне модели, ручное одобрение как пресет). Разрушает новизну: криптоплатформа уже отгрузила это в августе 2026, как и PolicyLayer, о котором знает суд.

### E-36
- Утверждение: Anthropic Project Vend: автономный Claude-магазин в фазе 1 (июнь 2025) «не преуспел в зарабатывании денег» (скидки, продажа ниже себестоимости, выдуманный Venmo), а в фазе 2 (декабрь 2025) ситуацию исправили процедуры и обязательная сверка с человеком перед покупками, а не умная модель: скидки упали примерно на 80%, недели с отрицательной маржой «в основном исчезли».
- Цитата: «did not succeed at making money» / «we rediscovered that bureaucracy matters» / «The fact that the business started to make money may have been in spite of the CEO, rather than because of it.»
- Источник: Anthropic, «Project Vend: Phase 1», https://www.anthropic.com/research/project-vend-1, 27.06.2025; «Project Vend: Phase 2», https://www.anthropic.com/research/project-vend-2, 18.12.2025
- Тип: первоисточник
- Уверенность: 0.85
- Для идеи: подтверждает. Не трейдинг, но агент с деньгами: автономия без процедур теряет деньги, а приносит пользу обвязка (процедуры, запрет платить без человека). Это аргумент за «интервьюер мандата» и правила, которые рендерит код.

### E-37
- Утверждение: Хранилище «Automated AI trading vault» на Hyperliquid (данные с 14.01.2026) потеряло 100% (просадка −99,6%), TVL упал с пика $58,3 тыс. до $477, депозиты лидер закрыл, последнее обновление 10.04.2026.
- Цитата: «Smart AI trading vault built for consistent performance» (описание) при lifetime return «−100.0%».
- Источник: TradingStrategy.ai, https://tradingstrategy.ai/vaults/automated-ai-trading-vault, данные на 06.11.2026
- Тип: первоисточник (он-чейн трекер)
- Уверенность: 0.7
- Для идеи: подтверждает. Пример «автономного ИИ-хранилища» без внешних лимитов, обнулившегося за три месяца. Общей статистики выживаемости ИИ-хранилищ найти не удалось.

---

## Блок F. Спрос и доверие

### E-38
- Утверждение: Опрос Investing.com (938 инвесторов США, 3–10.03.2026): 62% использовали ИИ для инвестрешений, но лишь 4,5% пользователей ИИ применяют автоматическую торговлю; 53,5% «доверяют отчасти и перепроверяют», 39% боятся неверных рекомендаций, 15% отмечают, что ИИ снижает эмоциональность решений.
- Цитата: «62% now use AI tools to help with investing decisions» / «4.5% of AI users use automated trading» / «trust it somewhat but verify elsewhere».
- Источник: Hedge Fund Alpha, пересказ пресс-релиза Investing.com, https://hedgefundalpha.com/news/retail-investors-now-use-ai-to-inform-investment-decisions/, 09.04.2026; детали по автоторговле: Walnut, https://walnutinvest.com/stats/ai-investing-statistics
- Тип: СМИ (опрос по собственной базе Investing.com)
- Уверенность: 0.7
- Для идеи: двояко. Разрушает: автономно торгуют единицы процентов. Подтверждает: массовая модель поведения это «доверяй, но проверяй», то есть мандат с подтверждением и объяснением, а не ключ.

### E-39
- Утверждение: eToro/Opinium (1 000 инвесторов США, 2–14.06.2023): среди тех, кто уже использует или открыт к ИИ (41%), 59% «готовы позволить ИИ менять и исполнять сделки», но 65% инвесторов 55+ против ИИ вообще.
- Цитата: «would go as far as to let AI alter and execute trades for them».
- Источник: eToro, пресс-релиз, https://www.etoro.com/en-us/news-and-analysis/latest-news/press-release/four-in-ten-u-s-retail-investors-use-or-are-open-to-using-chat-gpt-style-ai-to-help-pick-and-manage-investments, 11.07.2023
- Тип: первоисточник (опрос)
- Уверенность: 0.7
- Для идеи: нейтрально. Декларируемая готовность 2023 года (около 24% от всех) против фактических 4,5% автоторговли и 0,7% агентских счётов в 2026-м: между словами и делом разрыв в разы.

### E-40
- Утверждение: Finimize Modern Investor Pulse Q3 2026 (2 808 розничных инвесторов, 28.05–15.06.2026): 40,9% используют ИИ для исследований хотя бы раз в неделю, 17,1% никогда; Bitget (6 000+ пользователей, май 2026): 51% используют ИИ для инвестрешений.
- Цитата: «with 40.9% using it at least weekly, against just 17.1% who never do» / «51% of respondents use AI tools for investment decisions».
- Источник: Finimize, https://finimize.com/business/press/modern-investor-pulse-2026-q3-40-per-cent-of-retail-investors-use-ai-for-research-weekly, 07.07.2026; Yellow.com о Bitget, https://yellow.com/news/retail-investors-ai-tools-bitget-survey, 13.05.2026
- Тип: первоисточник + СМИ
- Уверенность: 0.75
- Для идеи: нейтрально. ИИ у розницы массово используется как исследователь, не как исполнитель. Для банка это значит, что первая ценность агента это чтение и объяснение (токен read-only), а исполнение второй шаг.

### E-41
- Утверждение: До запуска Cortex менеджмент Robinhood ожидал рост вовлечённости на 15–20%, а в бета-тесте «сообщалось» о росте числа отправленных заявок на 25%; источник цифр не назван.
- Цитата: «could boost engagement metrics by 15–20%» / «25% increase in order submissions among beta users».
- Источник: Rallies.ai, https://rallies.ai/news/robinhood-unveils-cortex-ai-tool-for-gold-subscribers-to-boost-trading-volumes, 2025
- Тип: СМИ (без атрибуции)
- Уверенность: 0.3
- Для идеи: нейтрально. Единственная «метрика успеха» ИИ-ассистента у брокера это рост числа заявок, то есть выгода брокера, а не клиента. Это надо помнить, когда говорим с жюри о «ценности для инвестбизнеса».

### E-42
- Утверждение: Claude-«powered» бот на Polymarket, по он-чейн данным Finbold, превратил $1 в $3,3 млн с августа 2025 за 37 247 ставок, делая ставки «несколько раз в минуту» на спортивном арбитраже; связь с Claude и степень автономии не подтверждены.
- Цитата: «relied on a strategy that revolved around arbitrage sports bets at a rapid pace» / «Naturally, the numbers also raise questions about the legality and fairness of such an approach.»
- Источник: KuCoin News (репост Finbold), https://www.kucoin.com/news/flash/claude-ai-powered-bot-turns-1-into-3-3m-on-polymarket, 03.04.2026
- Тип: СМИ
- Уверенность: 0.4
- Для идеи: разрушает слабо. Самый громкий «успех автономии» 2026 года построен на скорости и арбитраже, а не на суждении LLM; к брокерскому агенту розницы это не переносится. Аналогичные истории (OpenClaw $116 тыс. за день, ClawdBot +247% за сутки) проверить не удалось.

### E-43
- Утверждение: Единственный публично задокументированный прогон TradingAgents сообществом дал около 7% за 30 дней против 4,5% у S&P 500, но с просадкой 22% и без повторяемости.
- Цитата: «One documented TradingAgents run achieved roughly 7% returns over 30 days vs the S&P 500's 4.5% for the same window» / «none of them are money printers».
- Источник: Pinggy, «Best AI Trading Agents in 2026: Do They Actually Make Money?», https://pinggy.io/blog/best_ai_trading_agents/, 27.08.2026
- Тип: СМИ (блог)
- Уверенность: 0.3
- Для идеи: нейтрально. Открытые фреймворки с тысячами звёзд на GitHub не имеют проверяемого трек-рекорда на живых деньгах.

---

## Что искал и не нашёл

1. **Alpha Arena Season 2 (2026).** alphaarena.ai отдаёт 429, nof1.ai/blog 404, поиск до исчерпания лимита давал только анонсы («улучшенные промпты, статистическая строгость, трейдер-человек»). Итогов Season 2 в выдаче нет.
2. **Журналистские эксперименты WSJ, FT, Bloomberg, Barron's, Motley Fool, Business Insider формата «я отдал деньги агенту на N месяцев».** Не нашёл ни одного с цифрами; поиск по этим изданиям был запланирован, но лимит поиска закончился. Единственный серийный эксперимент с цифрами это Finder.
3. **Метрики Composer (AUM, число пользователей 2025–2026), Magnifi, Incite AI, Perplexity Finance.** Только оборот Composer $200 млн/день и 3 000 стратегий; остальное не найдено.
4. **Истории пользователей T-Invest MCP** (Хабр, VC, Pikabu, Telegram). Habr отдаёт «socket closed», поиск по-русски вернул только зарубежные источники.
5. **Инциденты с потерями на агентских счетах Robinhood.** Ни одного публичного кейса за май–октябрь 2026 не найдено. Либо их нет, либо они не публикуются (клиент «принимает весь риск»).
6. **Общая выживаемость ИИ-хранилищ Hyperliquid / агентов Virtuals и ai16z.** Есть только отдельные хранилища (одно −100%) и капитализация токенов; доли выживших нет.
7. **Опрос 2026 года о готовности делегировать исполнение сделок агенту.** Есть только eToro 2023 (59% среди открытых к ИИ) и факт 4,5% автоторговли у Investing.com.
8. **Harbourfront Quantitative о утечке данных в LLM-бэктестах (июнь 2026)** и **«$40 млн потерь от отравления памяти агентов на Solana (январь 2026)»**: упоминаются в поисковой выдаче, первоисточники не открылись, цифры не подтверждены.
9. **Первоисточники Robinhood** (пресс-релизы Q1/Q2, пост HOOD Summit, пост о запуске Agentic Trading): investors.robinhood.com и Axios 403, newsroom показывает только анонсы. Цифры взяты из транскриптов Motley Fool и Crypto Briefing.
10. **Польза лимитов, измеренная у розницы напрямую** («у клиентов с лимитами потери на X% меньше»): кроме DX/DXAP (E-15), где бракет считали ретроспективно, таких данных нет.

## Противоречия

1. **Alpha Arena Season 1.5, результат Grok 4.20:** $11 060 (+10–12%) у One Day Advisor, $11 177,69 «с прибылью $4 844» там же, +12,11% и $4 844 на четырёх счетах у GN Crypto, $16 171 и +22,38% в заголовках aigazine и coinotag. Самая непротиворечивая версия: $4 844 на совокупные $40 000 = 12,11%.
2. **Season 1 итоги:** ForkLog $12 231 для Qwen, 80eight $12 287, Protos «прибыль $2 232»; разница в сотню долларов из-за момента снятия. GPT-5: −62,66% или «−72%» в разных пересказах.
3. **Robinhood Q2 2026:** пресс-релиз «nearly 100 thousand», звонок «over 100 thousand»; Q3: «over 250 million in Agentic accounts» в транскрипте можно прочитать как счета или как доллары; Motley Fool трактует как балансы. Walnut даёт 150 тыс. на 29.09, Crypto Briefing 200 тыс. на 27.10, что согласуется.
4. **Finder 2026:** цифры в таблице помесячные, не накопленные; в сентябре «в плюсе только ChatGPT +4,32%», в октябре «15 из 28»; сравнивать модели по итогу года пока нельзя.
5. **DX/DXAP (E-13…E-16):** работа честно показывает отсутствие альфы, но написана той же командой, что продаёт продукт; «Structured control surfaces outperformed conversation» одновременно и научный вывод, и обоснование их же слайдеров.
6. **Agent Market Arena:** у HedgeFundAgent одинаковые цифры по всем пяти моделям, что выглядит как ошибка таблицы; «обгон B&H по TSLA» верен только по Шарпу (6,47 против 6,00), не по доходности.
7. **Polymarket-истории:** $1 → $3,3 млн, $1 000 → $14 216 за 48 часов, $116 тыс. за день: ни одна не имеет верифицированных логов, при этом в той же ветке второй агент обнулился. Это скорее про скорость и арбитраж, чем про LLM.
8. **Спрос:** 59% «готовы отдать исполнение ИИ» (2023) против 4,5% автоторговли и 0,7% агентских счетов (2026). Декларации и поведение расходятся в разы.

## Итог для идеи «Агент получает доверенность, а не ключ»

- **Подтверждает:** (1) поведение агента задаёт операционный слой, а не текст стратегии, и механический стоп в коде вернул бы +39 б.п. на позицию, 60% за счёт предотвращения ликвидаций (E-14, E-15); (2) все измеренные успехи у розницы это код по правилам (Wealthfront $161 млн, Composer «подтверди, потом торгуем») или ИИ-объяснитель с человеком на исполнении (Public 25% диалогов → сделка, Cortex 1 млн, Тенев: «education tool»); (3) все потери это автономия без слоя вне модели: Alpha Arena 4 из 6, DX 84% хранилищ в минусе, Grok/Bankr $150–200 тыс. через инъекцию и поднятие прав, Project Vend фаза 1; NeurIPS-2026 Oral: «модель должна считаться недоверенным компонентом».
- **Разрушает:** (1) Robinhood и Virtuals уже отгрузили субсчёт, уведомления, кнопку «отключить» и политики на уровне подписи, то есть базовый щит делает платформа сама; (2) спрос на автономию мал (0,7% клиентов Robinhood, 4,5% пользователей ИИ), а раз агенты не дают альфы (хуже розницы: 41% против 50%), рациональный клиент не подключит их вовсе, и защищать некого; (3) единичные автономные выигрыши (Grok 4.20 во всех четырёх режимах включая 20x, Polymarket-боты, FINQ ETF) существуют, но либо не проверяемы, либо держатся на скорости и арбитраже.
- **Что из этого следует для анкеты:** позиционировать щит не как «делает агента прибыльным», а как «делает делегирование рутины безопасным»: испытательный срок на read-only совпадает с тем, как агентов реально используют (30 млн чтений в день у Robinhood), лимиты в коде совпадают с единственным измеренным способом спасти деньги (E-15), а детектор инъекций закрывает тот класс потерь, который у Robinhood сегодня целиком на клиенте («assume all risk»).
