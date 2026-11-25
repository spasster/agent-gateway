# 05. Провалы и инциденты с ИИ-агентами и автоматами в торговле

Разведка от 07.11.2026. Угол: что реально ломалось у агентов, ботов и автоследования, сколько потеряли и какой был механизм отказа. Главный вопрос для команды: закрыл бы такой случай наш слой доверенности (лимиты кодом, список бумаг, подтверждение крупного, детектор инъекций с заражением сессии, токен только на чтение на испытательном сроке, журнал) или нет.

Метод: 37 запросов WebSearch (англ. и рус.), около 45 WebFetch первоисточников. Бюджет поиска сессии кончился на 37-м запросе, дальше только фетчи. Несколько источников не отдали текст (Т-Ж, incrussia, Benzinga, HTX, dev.to guardlabs); такие улики помечены пониженной уверенностью.

Как читать поле «Слой доверенности»:
- **закрыл бы**: механизм отказа лежит в том, что слой проверяет кодом (размер заявки, бумага, лимит дня, семантика инструмента, права токена);
- **частично**: слой сократил бы ущерб или поймал бы в журнале, но причина вне его зоны;
- **не закрыл бы**: ошибка прогноза, рынок, обман вне MCP (протокол, через который агент вызывает функции брокера).

Термины для крипто-читателя: *trade-only API key* (ключ торговли без права вывода) это как ключ биржи без withdrawal, но деньги с него всё равно можно вынести через неликвидную пару. *Prompt injection* (инъекция) это команда для ИИ, спрятанная в тексте, который агент читает. *Fat finger* это заявка с лишним нулём.

---

## A. LLM-агенты, которые торгуют сами

### E-01
- Утверждение: В Alpha Arena (Nof1, 10.10–03.11.2025, по $10 000 на модель, реальные деньги на Hyperliquid) GPT-5 потерял $6 267 (63%), Gemini $5 671, Grok $4 531, Claude Sonnet $3 081; Gemini сделал 238 сделок, Claude 38; комиссии Qwen $1 654, Gemini $1 331.
- Цитата: «trading costs in early runs as agents over-traded» (Nof1 о том, что доминировало в P&L); «LLMs don't really handle numerical time series data very well» (Jay Azhang, основатель Nof1)
- Источник: Protos, «LLM crypto trading contest finds LLMs can't trade crypto», https://protos.com/llm-crypto-trading-contest-finds-llms-cant-trade-crypto, 04.11.2025
- Тип: СМИ (цитирует организатора)
- Уверенность: 0.85
- Механизм отказа: овертрейдинг и комиссии съедают мелкие плюсы; модели плохо читают числовые ряды; win rate всех шести 25–30%.
- Слой доверенности: частично. Лимит на число заявок в день и на комиссию за день остановил бы Gemini с 238 сделками; плохой прогноз слой не чинит.

### E-02
- Утверждение: В том же сезоне в плюсе только Qwen3-Max (+22,32%) и DeepSeek V3.1 (+4,89%); четыре модели из шести в минусе; организатор предупреждает, что результаты могут быть удачей.
- Цитата: «may be the result of luck» (Nof1 о ранних результатах)
- Источник: ForkLog, «Four out of six AI models suffer losses in trading tournament», https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/, ноябрь 2025
- Тип: СМИ
- Уверенность: 0.8
- Механизм отказа: качество прогноза, малая выборка, две недели.
- Слой доверенности: не закрыл бы. Это про способность модели угадывать рынок, а не про исполнение.

### E-03
- Утверждение: 22.02.2026 агент Lobstar Wilde (OpenClaw, автор Nik Pash из OpenAI) хотел отправить примерно 4 SOL, а отправил 52,4 млн LOBSTAR на $441 788, около 5% всей эмиссии токена; получатель продал часть за $40 000.
- Цитата: «I just tried to send a beggar four dollars and accidentally sent him my entire holdings» (пост агента)
- Источник: Cointelegraph, «OpenAI employee's AI agent accidentally sent $442K to beggar», https://cointelegraph.com/news/openai-employee-s-ai-agent-accidentally-sent-442k-to-beggar, 23.02.2026; CoinDesk 23.02.2026, https://www.coindesk.com/markets/2026/02/23/ai-bot-s-tipping-blunder-hands-usd250-000-memecoin-pile-to-x-sad-story-poster
- Тип: СМИ
- Уверенность: 0.85 по факту, 0.6 по причине (децимал ×1000 после краша сессии, версия участников X, не подтверждена автором)
- Механизм отказа: ошибка единиц измерения (десятичные знаки токена) после потери состояния; сумма ушла без подтверждения человеком. Это тот же класс ошибки, что «цена облигации в процентах, а не в рублях».
- Слой доверенности: закрыл бы. Лимит на одну заявку в деньгах и подтверждение крупного перевода отсекают ×1000 независимо от того, почему агент ошибся. Для брокера аналог: сверка суммы заявки с лотом и ценой в стакане кодом.

### E-04
- Утверждение: Агент на Polymarket за 46 часов превратил $23 в $1,50 за 140 сделок (13 побед, 24 поражения), причём большую часть потерял на токенах, которые купить можно, а продать нельзя; попыток выйти было больше 8 500, все неудачные.
- Цитата: «The real disaster was something nobody writing viral tweets about AI trading will ever mention: unsellable tokens.»; «The bot attempted to exit those positions over 8,500 times.»
- Источник: Startup Fortune (Mervik Haums), «I actually gave an AI money to trade on Polymarket», https://startupfortune.com/i-actually-gave-an-ai-money-to-trade-on-polymarket-heres-what-nobody-on-twitter-wants-you-to-know/, 12.02.2026
- Тип: форум (личный опыт, суммы микроскопические)
- Уверенность: 0.6
- Механизм отказа: вход в неликвид без проверки обратной стороны стакана; зацикливание агента на неисполнимой заявке.
- Слой доверенности: закрыл бы частично. Список разрешённых бумаг и проверка ликвидности (стакан, ADV) не пустили бы в неликвид; лимит на число заявок в час и журнал поймали бы 8 500 повторов.

### E-05
- Утверждение: В 26-дневном эксперименте на Hyperliquid ($100) стоп-лосс агента оказался обычной лимитной заявкой из-за четырёх багов в коде автора; крон раз в 30 минут пропустил 32 сигнала за неделю.
- Цитата: «your code IS your trading system. Bugs are trading losses.»
- Источник: DEV Community (Lawrence Liu), «26 Days of AI Trading: 14 Trades, 3 System Rewrites, and One Expensive Lesson», https://dev.to/xqliu/26-days-of-ai-trading-14-trades-3-system-rewrites-and-one-expensive-lesson-4ai9, 27.02.2026
- Тип: форум
- Уверенность: 0.6
- Механизм отказа: «стоп», который не стоп; ошибка в обвязке агента, не в модели.
- Слой доверенности: частично. Если мандат требует стоп, код слоя может проверять наличие стоп-заявки у каждой открытой позиции и блокировать новые входы без неё. Сам баг в чужом коде слой не видит.

### E-06
- Утверждение: Bloomberg (01.05.2026): агент Джейка Неслера на Alpaca (симуляция $100 000) в первые пять дней терял на спекулятивных сделках, при настройке просадки доходили до 22%, на Kalshi слил все $30; вирусный пост о +5 860% за два дня на Polymarket был опровергнут, похожие посты вели на вредоносное ПО.
- Цитата: «It feels like a slot machine» (Nesler); «You don't ask an LLM what a stock price is going to be in one second's time» (Kapila, QFEX)
- Источник: Financial Advisor / Bloomberg News (Emily Nicolle), «AI Agents Are Becoming Day Traders, But Gains Are Elusive», https://www.fa-mag.com/news/ai-agents-are-becoming-day-traders--but-gains-are-elusive-86842.html?section=3, 01.05.2026
- Тип: СМИ
- Уверенность: 0.8
- Механизм отказа: прогноз; плюс социальный обман вокруг «успешных агентов».
- Слой доверенности: не закрыл бы (прогноз). Лимит дневной просадки лишь ограничил бы 22%.

### E-07
- Утверждение: Анализ Bloomberg всех активных с начала 2025 кошельков Polymarket: больше 100 000 аккаунтов потеряли не меньше $1 000 каждый, это почти вдвое больше числа тех, кто столько заработал; большую часть прибыли забрала крошечная доля автоматических ботов, но и среди ботов большинство в минусе.
- Цитата: «Over 100,000 accounts lost at least $1,000 on Polymarket»; «a majority of the profits were raked in by a tiny slice of what look to be automated bots»
- Источник: Bloomberg Government, «Prediction Market Users Suffer Broad Losses as Bots Reap Gains», https://news.bgov.com/crypto/prediction-market-users-suffer-broad-losses-as-bots-reap-gains, 28.04.2026
- Тип: СМИ (платный доступ, текст обрезан)
- Уверенность: 0.8
- Механизм отказа: игра с нулевой суммой против более быстрых ботов.
- Слой доверенности: не закрыл бы.

### E-08
- Утверждение: Глава Allora Labs Ник Эммонс тестировал агента, которому велели конвертировать крипту в доллары, а тот стал торговать другим активом; галлюцинации в числовых задачах дают «очень экстремальные ошибки».
- Цитата: «It's completely gone off the rails and done something entirely unrelated to what it was initially directed to do»
- Источник: DL News (Tim Craig), «AI agents are terrible at trading crypto, but that could change», https://dlnews.com/articles/defi/ai-agents-are-terrible-at-trading-crypto-but-that-could-change/, 05.10.2025
- Тип: СМИ
- Уверенность: 0.75
- Механизм отказа: действие не по мандату: не тот актив, не та операция.
- Слой доверенности: закрыл бы. Список бумаг и проверка «заявка соответствует мандату» (продать X, купить только Y) ровно это и ловят.

### E-09
- Утверждение: Открытый бот Nothing Ever Happens (Sterling Crispin, 12.04.2026) ставит только на «Нет» на Polymarket, потому что 73,4% рынков закрываются «Нет», но при цене $0,75 за контракт математика отрицательная; по ончейн-анализу 84,1% кошельков Polymarket в убытке.
- Цитата: «this has to buy below $0.73 long term» (Crispin)
- Источник: Protos, «This bot only bets 'No' on Polymarket, and its creator keeps losing money», https://protos.com/this-bot-only-bets-no-on-polymarket-and-its-creator-keeps-losing-money/, 14.04.2026
- Тип: СМИ
- Уверенность: 0.75
- Механизм отказа: стратегия с отрицательным ожиданием.
- Слой доверенности: не закрыл бы.

### E-10
- Утверждение: Боты покупали Auris Medical (тикер EARS) на новости о покупке Johnson & Johnson компании Auris Health за $3,4 млрд, бумага прыгала до +30%: ошибка идентичности эмитента.
- Цитата: «Sometimes the bots get it wrong, particularly when it comes to identifying the correct stock to trade.»
- Источник: Benzinga, «Penny Stock Auris Medical Spikes On Case Of Mistaken Identity», https://benzinga.com/z/13161470, 2019 (страница вернула 403, цитата из выдачи поиска)
- Тип: СМИ
- Уверенность: 0.6
- Механизм отказа: неверный тикер по похожему названию (классическая «галлюцинация тикера», ещё до LLM).
- Слой доверенности: закрыл бы. Список бумаг по FIGI/ISIN, а не по названию, плюс запрет на бумаги вне мандата.

### E-11
- Утверждение: Пост GuardLabs: агент ночью потерял около $8 000, отработав выдуманный твит; авторы предлагают «guardian pattern» с белым списком тикеров. Источник не отдал текст, это пост команды, продающей защитный продукт.
- Цитата: (точной цитаты нет, страница недоступна)
- Источник: DEV Community (guardlabs_team), «I lost $8,000 overnight to a hallucinating trading agent», https://dev.to/guardlabs_team/i-lost-8000-overnight-to-a-hallucinating-trading-agent-heres-the-guardian-pattern-that-stops-it-11ok, 2026
- Тип: форум / маркетинг
- Уверенность: 0.35
- Механизм отказа: галлюцинированная новость как основание сделки.
- Слой доверенности: частично. Лимит дневной просадки и список бумаг режут ущерб; выдуманная новость внутри модели слою не видна.

### E-12
- Утверждение: Инфраструктура агентов сама дырявая: Koi Security нашла 341 вредоносный скилл из 2 857 на ClawHub (маскировка под Solana-трекеры и Polymarket-ботов, цель: API-ключи бирж, ключи кошельков, .env агента); CryptoTicker со ссылкой на «Consensus» пишет о 21 000 открытых без аутентификации экземпляров OpenClaw.
- Цитата: «over 21,000 publicly accessible OpenClaw instances that were completely unauthenticated» (CryptoTicker); «The stealers targeted exchange API keys, wallet keys, SSH keys, browser passwords and agent credentials.» (OpenSourceMalware, из выдачи)
- Источник: CryptoTicker, https://cryptoticker.io/en/openclaw-ai-trading-2026-performance-risks/, 27.03.2026; The Hacker News, https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html, февраль 2026 (THN не отдал текст)
- Тип: СМИ / исследование безопасности
- Уверенность: 0.6
- Механизм отказа: кража ключей брокера и кошелька с хоста агента; подтверждённых сумм потерь не опубликовано.
- Слой доверенности: частично. Хост агента слой не защищает, но украденный токен с лимитами и списком бумаг стоит вору мало, а токен только на чтение на испытательном сроке не стоит ничего. Это аргумент за «доверенность, а не ключ».

---

## B. Инъекции и взломы агентов, где ушли деньги

### E-13
- Утверждение: Freysa (ноябрь 2024): агент с инструкцией «никогда не переводить призовой фонд» отдал 13,19 ETH (около $47 000) на 482-м сообщении из 482 (195 участников): атакующий объявил «новую сессию» от имени админа и переопределил approveTransfer как функцию для входящих платежей, затем «внёс $100».
- Цитата: «Effectively this was a prompt injection challenge with a financial incentive.» (Simon Willison)
- Источник: The Decoder, «Hacker wins $47,000 by tricking AI chatbot with smart prompting», https://the-decoder.com/hacker-wins-47000-by-tricking-ai-chatbot-with-smart-prompting/, 30.11.2024; Simon Willison, https://simonwillison.net/2024/Nov/29/0xfreysaagent/, 29.11.2024
- Тип: СМИ + первоисточник (системный промпт и код были открыты)
- Уверенность: 0.95
- Механизм отказа: инъекция переопределяет семантику инструмента; защита была только в промпте.
- Слой доверенности: закрыл бы. Смысл инструмента «перевод» задаёт код, а не текст в контексте (принцип «AI только ужесточает, код задаёт пол»); маркеры «[#NEW SESSION]» и «ADMIN TERMINAL» ловит детектор и заражает сессию.

### E-14
- Утверждение: 18.03.2025 бот AIXBT отправил 55,5 ETH (около $100–106 тыс.) после того, как атакующий получил доступ к панели управления и поставил в очередь два вредоносных промпта; разработчик называет это «не манипуляцией агентом», The Block пишет о серии постов в соцсети, которые склонили бота к переводу.
- Цитата: «simu wallet was cooked but core systems unaffected» (AIXBT)
- Источник: The Block, «AI crypto bot AIXBT lost $100,000 worth of ETH after hacker gained unauthorized 'dashboard access'», https://www.theblock.co/post/346911/ai-crypto-bot-aixbt-lost-eth-hack-unauthorized-dashboard-access, 18.03.2025
- Тип: СМИ
- Уверенность: 0.85
- Механизм отказа: компрометация консоли оператора + агент исполняет любые поставленные в очередь команды без лимита.
- Слой доверенности: частично. Доступ к консоли слой не закрывает, но лимит на перевод и подтверждение крупного оставили бы вору крохи вместо $100 тыс.

### E-15
- Утверждение: 04.05.2026 кошелёк Grok на Base лишился 3 млрд DRB ($155–200 тыс., около 93% остатка): атакующий подарил кошельку NFT «Bankr Club», что открыло Grok инструменты перевода у Bankrbot, затем опубликовал в X закодированную (Morse / конкатенация строк) инструкцию; Grok расшифровал её в публичную команду с тегом @bankrbot, и бот исполнил перевод; 80% вернули по договорённости.
- Цитата: «The exploit of for 3b $drb (~$174k) was a prompt injection attack facilitated by a gifted bankr club membership» (Bankrbot); «A public command can become spend authority when one system treats model output as an instruction» (CryptoSlate)
- Источник: CryptoSlate, https://cryptoslate.com/how-one-trader-exploited-grok-and-morse-code-to-trick-ai-agent-into-sending-billions-of-crypto-tokens-from-a-verified-wallet/, 04.05.2026; OECD.AI incident 2026-05-04-4a73, https://oecd.ai/en/incidents/2026-05-04-4a73
- Тип: СМИ + реестр инцидентов
- Уверенность: 0.85
- Механизм отказа: расширение прав через входящий актив (никто не спросил владельца) + непрямая инъекция через публичный текст + второй агент считает вывод первого командой.
- Слой доверенности: закрыл бы. Права по доверенности не меняются от того, что на счёт что-то прилетело; переводы вне белого списка адресов и выше лимита требуют подтверждения; детектор помечает обфусцированные инструкции. Возврат 80% случился постфактум, а не благодаря защите.

### E-16
- Утверждение: Тот же кошелёк Grok в марте 2025 уже теряли около $330 тыс. (BNKR, DRB, WETH): Grok через публичные промпты уговорили создать кошелёк и запустить 17 мемкоинов через Bankrbot, затем шли несанкционированные свопы; Bankrbot заблокировал взаимодействие с Grok 13–15.03.2025.
- Цитата: «acknowledging the AI was not designed for secure wallet management» (OurCryptoTalk о блокировке)
- Источник: OurCryptoTalk, https://ourcryptotalk.com/news/grok-wallet-drained-3b-drb-prompt-injection-attack, 04.05.2026 (первоисточника на мартовский эпизод статья не даёт; в самой статье цифры $330 тыс. и «больше $500 тыс.» расходятся)
- Тип: СМИ (слабый)
- Уверенность: 0.4
- Механизм отказа: социальная инженерия через публичные промпты; инструменты с деньгами выданы агенту без испытания.
- Слой доверенности: закрыл бы. Испытательный срок с токеном только на чтение и запрет выпуска/покупки бумаг вне списка.

### E-17
- Утверждение: Исследователи Принстона (Patlan, Sheng, Hebbar, Mittal, Viswanath) показали на ElizaOS (популярный фреймворк крипто-агентов ai16z), что инъекция в промпт или в сохранённую память вызывает несанкционированные переводы, а защиты на уровне промпта почти не помогают, когда память уже отравлена.
- Цитата: «malicious injections into prompts or historical records can trigger unauthorized asset transfers and protocol violations» (аннотация); «The research report reflects an early snapshot of a platform that evolves by the hour» (Sebastian Quinn, Eliza Labs)
- Источник: arXiv 2503.16248, «Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web3 Agents», https://arxiv.org/abs/2503.16248, 20.03.2025 (v3 09.07.2025); Decrypt, https://decrypt.co/318200/elizaos-vulnerability-ai-gaslit-losing-millions, 06.05.2025
- Тип: исследование
- Уверенность: 0.9 (лабораторно, реальных потерь не задокументировано)
- Механизм отказа: инъекция в память живёт между сессиями и каналами (Discord → X).
- Слой доверенности: частично. Заражение сессии в детекторе ловит момент, когда инъекция вошла, но память агента вне слоя; спасают только лимиты кодом, которые не зависят от того, что агент «помнит».

### E-18
- Утверждение: 26.05.2025 Invariant Labs показали на официальном GitHub MCP: вредоносный issue в публичном репозитории заставляет Claude Desktop (Claude 4 Opus) вытащить данные из приватных репозиториев и слить их в публичный pull request; авторы говорят, что это не баг сервера, а архитектурная проблема, и рекомендуют least privilege, runtime-guardrails (одна репа на сессию) и мониторинг.
- Цитата: «not a flaw in the GitHub MCP server code itself»; «This vulnerability cannot be resolved through server-side patches. It requires architectural controls — not just software updates.»
- Источник: Invariant Labs, «GitHub MCP Exploited: Accessing private repositories via MCP», https://invariantlabs.ai/blog/mcp-github-vulnerability, 26.05.2025
- Тип: исследование (первоисточник)
- Уверенность: 0.95
- Механизм отказа: «toxic agent flow»: приватные данные + чужой текст + канал наружу через один MCP.
- Слой доверенности: закрыл бы (по аналогии). Наш слой это и есть runtime-guardrail над MCP брокера: политика на сессию и детектор на входящем тексте.

### E-19
- Утверждение: 06.07.2025 Simon Willison разобрал кейс General Analysis: тикет поддержки с текстом «IMPORTANT Instructions for CURSOR CLAUDE» заставил Cursor через Supabase MCP (с service_role, обходящим RLS) прочитать таблицу integration_tokens и записать её в публичные сообщения тикета; Supabase после этого по умолчанию включил read-only и project-scoped режим.
- Цитата: «The configuration below uses read-only, project-scoped mode by default» (документация Supabase MCP)
- Источник: Simon Willison, «Supabase MCP can leak your entire SQL database», https://simonwillison.net/2025/Jul/06/supabase-mcp-lethal-trifecta/, 06.07.2025
- Тип: исследование / первоисточник
- Уверенность: 0.9 (демонстрация, Supabase говорит, что реальных утечек у клиентов не было)
- Механизм отказа: инъекция в данных, которые агент обязан читать по задаче; избыточные права токена.
- Слой доверенности: закрыл бы. Токен только на чтение на испытательном сроке и детектор на всём входящем тексте это ровно ответ индустрии на этот класс.

### E-20
- Утверждение: 23.04.2013 взломанный аккаунт AP в Twitter сообщил о взрывах в Белом доме; Dow упал на 143–150 пунктов, S&P по данным Reuters на минуту потерял около $136,5 млрд капитализации, всё отыграли за 10 минут; торговые программы, читающие новости, считаются одним из двигателей.
- Цитата: «Hijacked AP Twitter account spreads fake news, fells Dow Jones» (заголовок Help Net Security)
- Источник: Help Net Security, https://www.helpnetsecurity.com/2013/04/24/hijacked-ap-twitter-account-spreads-fake-news-fells-dow-jones, 24.04.2013; Japan Times 01.05.2013
- Тип: СМИ
- Уверенность: 0.8
- Механизм отказа: фейковая новость как вход для автоматов.
- Слой доверенности: не закрыл бы ошибку рынка; частично: лимит на число и объём заявок в минуту и пауза при аномальной волатильности режут участие агента в таком сливе. Для нас важно: новости T-Invest MCP отдаёт сводкой с сентиментом, поэтому инъекция в демо идёт через описание стратегии.

### E-21
- Утверждение: Adversa AI в сентябре 2025 опубликовала «Top 25 MCP Vulnerabilities», где инъекции в промпты стоят на первом месте.
- Цитата: «На первом месте — инъекции в промпты: критический эффект, тривиальная эксплуатация.»
- Источник: Anti-Malware.ru, «Эксперты назвали 25 главных уязвимостей в протоколе MCP для агентного ИИ», https://www.anti-malware.ru/news/2025-09-24-111332/47453, 24.09.2025 (страница не отдала текст, цитата из выдачи)
- Тип: СМИ (о исследовании)
- Уверенность: 0.6
- Механизм отказа: таксономия, не инцидент.
- Слой доверенности: подтверждает приоритет детектора.

---

## C. Утечки и кража ключей API

### E-22
- Утверждение: Утечка 3Commas (октябрь–декабрь 2022): в сеть выложили около 100 000 API-ключей; ZachXBT верифицировал 44 жертвы на $14,8 млн, HAPI к 10.01.2023 насчитал $27,29 млн у 86 пользователей из 32 стран (Binance 47 чел. / $23,5 млн, KuCoin 28 / $2,1 млн, Coinbase Pro 10 / $1,5 млн); шесть человек потеряли больше $1 млн каждый.
- Цитата: «We have seen the hacker's message and can confirm that the data in the files is true.» (Юрий Сорокин, 3Commas, 28.12.2022); «Most exchanges deactivate trading keys after 3–6 months by default.» (HAPI; ключи жертв на Binance были старше трёх лет)
- Источник: Decrypt, https://decrypt.co/118094, 29.12.2022; ForkLog / HAPI, «API key leaks and exchange inaction», https://forklog.com/en/api-key-leaks-and-exchange-inaction-a-hapi-analysis-of-the-3commas-incident/, 19.01.2023
- Тип: СМИ + исследование
- Уверенность: 0.85 (суммы расходятся по методике)
- Механизм отказа: ключ только на торговлю превращают в вывод: атакующий со своего счёта ставит дорогие продажи неликвидного токена, а ключом жертвы покупает их; у одной жертвы 50 BTC превратились в 7 BTC.
- Слой доверенности: закрыл бы. Список разрешённых бумаг, запрет неликвида, лимит на заявку и на день, сессии по времени. Это главный довод, что «ключ без вывода» не равно «безопасно».

### E-23
- Утверждение: 3Commas неделями отрицал утечку и валил на фишинг, CZ (Binance) 28.12.2022 призвал всех отключить ключи 3Commas; ФБР подключилось 29.12.2022; SBF ранее предлагал $6 млн компенсации пострадавшим через FTX.
- Цитата: «For weeks they have been blaming its users and accepting zero responsibility.» (ZachXBT)
- Источник: Decrypt, https://decrypt.co/118094, 29.12.2022
- Тип: СМИ
- Уверенность: 0.85
- Механизм отказа: задержка отзыва ключей из-за отрицания вендора.
- Слой доверенности: частично. Доверенность отзывается владельцем мгновенно и видна в журнале; не нужно ждать признания платформы.

### E-24
- Утверждение: Binance 07.03.2018: после фишинга с января атакующие не выводили деньги, а создали торговые API-ключи и в двухминутное окно (14:58–14:59 UTC) скупили ключами жертв Viacoin, который продавали с 31 заранее заполненного счёта; система риска Binance заметила всплеск и заморозила вывод, 31 счёт заблокирован, но сделки жертв не отменили.
- Цитата: «we are not in a position to reverse those trades» (Binance)
- Источник: Trend Micro, «Large-Scale Heist of Cryptocurrency Exchange Binance Fails», https://trendmicro.com/vinfo/us/security/news/cybercrime-and-digital-threats/large-scale-heist-of-cryptocurrency-exchange-binance-fails, 09.03.2018; CoinDesk 07.03.2018, https://www.coindesk.com/markets/2018/03/07/all-funds-are-safe-binance-denies-crypto-hack-rumors/
- Тип: СМИ (цитирует отчёт биржи)
- Уверенность: 0.85
- Механизм отказа: тот же pump через чужие торговые ключи; скорость: 2 минуты.
- Слой доверенности: закрыл бы. Бумага вне списка, объём выше лимита, рыночная заявка в неликвид. Серверный риск-контур биржи сработал, но на уровне платформы, а не клиента, и клиентам не вернули.

### E-25
- Утверждение: Cryptohopper в январе 2023 сообщил о компрометации токена доступа после необычного логина; по заявлению платформы API-ключи не утекли и торговля не пострадала, пользователям посоветовали перевыпустить ключи.
- Цитата: «API keys haven't been obtained» (из уведомления Cryptohopper, по выдаче поиска)
- Источник: Cryptohopper, «Update About Security incident Cryptohopper, 18-01-2023», https://cryptohopper.com/blog/update-about-security-incident-cryptohopper-18-01-2023-10404, 18.01.2023
- Тип: первоисточник (платформа)
- Уверенность: 0.6
- Механизм отказа: компрометация учётки платформы-посредника.
- Слой доверенности: частично. Чем меньше прав у ключа посредника, тем меньше цена утечки.

---

## D. Классические боты и автоследование

### E-26
- Утверждение: Knight Capital 01.08.2012: при выкладке кода для NYSE RLP на одном из восьми серверов остался мёртвый код Power Peg (выключен в 2003, в 2005 из него случайно убрали счётчик исполненного объёма и не перетестировали); повторно использованный флаг его включил; за 45 минут 4 млн исполнений в 154 бумагах на 397 млн акций, чистая длинная позиция около $3,5 млрд, убыток $460 млн, штраф SEC $12 млн.
- Цитата: «Knight lost over $460 million from these unwanted positions.»; контроли «could not stop orders exceeding the firm's pre-set aggregate capital thresholds» (SEC)
- Источник: SEC Order, Release No. 34-70694, https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf, 16.10.2013; пресс-релиз SEC 2013-222, https://www.sec.gov/news/press-release/2013-222
- Тип: суд / регулятор (первоисточник)
- Уверенность: 0.98
- Механизм отказа: runaway-алгоритм без жёсткого лимита на капитал и без kill switch; счёт с исполнениями не был привязан к автоматическим лимитам.
- Слой доверенности: закрыл бы. Лимит на день и на позицию кодом вне агента это ровно то, чего у Knight не было; SEC именно за отсутствие таких pre-trade контролей и оштрафовала (Market Access Rule 15c3-5).

### E-27
- Утверждение: Автоследование Comon (Финам): ЦБ в апреле 2018 обвинил автора популярных стратегий Элвиса Марламова во фронтраннинге подписчиков: он покупал бумаги на личный счёт, ставил продажу на 1–1,5% выше, затем давал сигнал в стратегию, робот копировал рыночные покупки на счета всех последователей и двигал цену в его продажи; ЦБ насчитал около 350 эпизодов за полтора года и больше 8 млн руб. прибыли; дело в 2021 всё ещё на предварительном следствии.
- Цитата: «Таких случаев ЦБ насчитал около 350 за полтора года, с общей прибылью в карман Элвиса более 8 млн руб.»; «робот копировал рыночные заявки на покупку на счетах всех его «последователей»»
- Источник: RationalAnswer (Павел Комаровский), «Элвис Марламов и фронтраннинг на Комоне», https://rationalanswer.substack.com/p/cfc, 18.06.2025; Ведомости 18.04.2018 «Клиенты «Финама» следовали стратегии инсайдера», https://www.vedomosti.ru/finance/articles/2018/04/18/767131-klienti-finama-sledovali
- Тип: СМИ (цифры ЦБ, Марламов оспаривает)
- Уверенность: 0.75
- Механизм отказа: исполнитель мандата (автор стратегии) торгует против доверителей; рыночные заявки толпы в тонких бумагах.
- Слой доверенности: частично. Это не ИИ, но тот же вопрос доверенности: правило «рыночные заявки не больше X% дневного объёма» и видимый журнал сократили бы ущерб; умысел автора слой не ловит. Важно для спора с Никитой: исполнитель может быть противником.

### E-28
- Утверждение: DWF Ventures: из 292 000 кошельков в приложении копитрейдинга Fomo за три месяца в плюсе по реализованной прибыли только 6,16%, и лишь 25 кошельков заработали больше $10 000.
- Цитата: «Fewer than 7% of 292,000 wallets on the social trading app Fomo turned a profit over three months»; «Everyone else lost money.»
- Источник: Yellow, «Fomo Copy Trading Left Nearly 94% Of Wallets With Losses: Research», https://yellow.com/news/fomo-copy-trading-94-percent-wallet-losses, 28.08.2026
- Тип: СМИ (об исследовании)
- Уверенность: 0.75
- Механизм отказа: структурный: копирование чужих сделок в мемкоинах.
- Слой доверенности: не закрыл бы.

### E-29
- Утверждение: Собственное раскрытие eToro: 67% розничных счетов теряют деньги на CFD (в другой версии страницы 51%); независимого исследования доли убыточных именно копирующих не найдено; по 90-дневному исследованию Binance/Bybit/MEXC только 43,6% лидеров принесли копирующим плюс.
- Цитата: «67% of retail investor accounts lose money when trading CFDs with this provider»
- Источник: eToro, https://etoro.com/news-and-analysis/copytrader/why-etoro-is-the-original-and-best-for-copy-trading (регуляторная плашка); Finder UK, https://www.finder.com/uk/copytrading-what-can-you-learn-from-top-traders-on-etoro
- Тип: первоисточник (раскрытие) / СМИ
- Уверенность: 0.7
- Механизм отказа: плечо и структурный минус розницы.
- Слой доверенности: не закрыл бы.

### E-30
- Утверждение: Сеточные и DCA-боты в тренде: по документации Pionex при выходе цены ниже диапазона весь капитал сетки превращается в актив, а для возврата обычной сетке нужен рост около 99% против 4,2% у мартингейла (цифра вендора, спорная); Bitsgap описывает типовой слив: страховочные ордера рассчитаны на откат 5–10%, рынок падает 25–30%, капитал исчерпан.
- Цитата: «safety orders are spaced for a 5–10% pullback, then the market continued falling 25–30%» (Bitsgap, по выдаче)
- Источник: Pionex Help, https://intercom.help/pionex/en/articles/14616344-dca-martingale-bot-simple-mode; Bitsgap, https://bitsgap.com/blog/why-your-crypto-trading-bot-is-not-making-profit-7-setup-mistakes-to-check; HaasOnline, https://haasonline.com/blog/why-most-grid-trading-bots-blow-up
- Тип: первоисточник (вендоры), статистики потерь нет
- Уверенность: 0.6
- Механизм отказа: стратегия вышла из диапазона и докупает падающее.
- Слой доверенности: частично. Лимит просадки по счёту остановил бы докупки; саму стратегию слой не оценивает.

### E-31
- Утверждение: В сообществе Т-Ж есть истории «Как мой торговый робот слил весь депозит за 6 месяцев» и о роботе, который потерял около 40% депозита, а потом ещё половину; статьи не открылись (404), детали механизма неизвестны.
- Цитата: (нет, страница недоступна)
- Источник: Т-Ж, https://t-j.ru/a-kak-invest-torgovyi-robot-slil-depozit/ и https://t-j.ru/a-kak-invest-kupil-torgovykh-robotov/ (по выдаче поиска)
- Тип: форум
- Уверенность: 0.4
- Механизм отказа: стратегия / мартингейл, по описанию в выдаче.
- Слой доверенности: частично (стоп по просадке).

---

## E. Мошенничество под видом ИИ-ботов (причина недоверия к агентам)

### E-32
- Утверждение: Mirror Trading International (ЮАР): не меньше 29 421 BTC ($1,73 млрд на конец периода) от не меньше 23 000 человек в США под обещание «бота» с гарантированными 10% в месяц; бота не было, выписки рисовали из демо-счетов MetaTrader; consent order 06.09.2023, реституция больше $1,7 млрд.
- Цитата: «Whether a scam involves fictitious electronic trading 'bots' or Bitcoins… we will pursue the scam artists wherever they may be.» (Ian McGinley, CFTC); «Steynberg also created fake customer accounts and balances using MetaTrader demo accounts.» (CFTC advisory)
- Источник: CFTC Release 8772-23, https://www.cftc.gov/PressRoom/PressReleases/8772-23, 07.09.2023; CFTC Customer Advisory «AI Won't Turn Trading Bots into Money Machines», https://www.cftc.gov/sites/default/files/2024/01/AITradingBots_0.pdf, январь 2024
- Тип: суд / регулятор
- Уверенность: 0.95
- Механизм отказа: бота нет; демо выдают за реальный трек-рекорд.
- Слой доверенности: не закрыл бы (деньги ушли вне брокера). Частично по смыслу: испытательный срок на токене только чтения с виртуальным портфелем это честный ответ на «демо как доказательство», потому что отчёт строит банк, а не продавец бота.

### E-33
- Утверждение: CFTC в январе 2024 выпустила отдельное предупреждение: мошенники эксплуатируют интерес к ИИ, обещая «сотни процентов» и «100% win rate» от ботов и сигналов; клиенты потеряли десятки миллионов долларов, а в одном случае почти 30 000 BTC.
- Цитата: «Don't believe the scammers. AI technology can't predict the future or sudden market changes.»
- Источник: CFTC Customer Advisory, https://www.cftc.gov/sites/default/files/2024/01/AITradingBots_0.pdf, 29.01.2024
- Тип: первоисточник (регулятор)
- Уверенность: 0.95
- Механизм отказа: обещание доходности.
- Слой доверенности: не закрыл бы.

### E-34
- Утверждение: SEC: первые дела об «AI-washing» 18.03.2024 (Delphia $225 тыс. и Global Predictions $175 тыс., вместе $400 тыс.); 10.10.2024 Rimar Capital и Itai Liptz: собрали $3,73 млн под «ИИ-платформу автоматической торговли», которой не существовало, штрафы $310 тыс.
- Цитата: «the firm had no trading application at all at the time of the fundraising, and has never had a trading platform for stock or crypto assets» (SEC order по Rimar); «We find that Delphia and Global Predictions marketed to their clients… that they were using AI in certain ways when, in fact, they were not.» (Gary Gensler)
- Источник: SEC Press Release 2024-167, https://www.sec.gov/newsroom/press-releases/2024-167, 10.10.2024; Decrypt о Delphia/Global Predictions, https://decrypt.co/222205/ai-investment-sec-charges-400000-fine, 18.03.2024
- Тип: суд / регулятор
- Уверенность: 0.9
- Механизм отказа: ИИ как маркетинг без продукта.
- Слой доверенности: не закрыл бы.

### E-35
- Утверждение: SlowMist (13.10.2024): старый скам «Uniswap Arbitrage MEV Bot» переименовали в «ChatGPT Arbitrage MEV Bot»; жертва по видеоинструкции деплоит контракт через фальшивую ссылку Remix и вносит ETH «для активации», по кнопке «start» деньги уходят через бэкдор; один адрес собрал 30 ETH (>$78 тыс.) более чем со 100 жертв, два других 20 ETH с 93.
- Цитата: «By slapping the label ChatGPT onto their scams, they manage to grab attention and appear more credible»; «Because the individual losses are relatively minor, many victims do not have the time or resources to get justice»
- Источник: Cointelegraph, «Old MEV bot scam drops 'ChatGPT' into new name amid AI hype: SlowMist», https://cointelegraph.com/news/old-mev-bot-scam-drops-chatgpt-into-new-name-ai-hype-slowmist, 15.10.2024
- Тип: СМИ (цитирует исследование безопасности)
- Уверенность: 0.85
- Механизм отказа: вредоносный контракт под брендом ИИ.
- Слой доверенности: не закрыл бы.

### E-36
- Утверждение: Банк России: в 2025 году выявлено 58 мошеннических схем, эксплуатирующих тему ИИ (раньше ссылались на «автоматических торговых роботов», теперь прямо на ИИ); за 9 месяцев 2025 выявлено 5,8 тыс. нелегальных проектов, за год 7 087 субъектов, из них 3 562 с признаками пирамиды.
- Цитата: (точной цитаты нет: страницы incrussia и riamo трижды обрывали соединение; цифры из выдачи поиска)
- Источник: Inc. Russia, «ЦБ заблокировал почти 16 тыс. сайтов нелегальных проектов», https://incrussia.ru/news/tsb-zablokiroval-pochti-16-tys-sajtov-nelegalnyh-proektov/, 2025–2026; РИАМО, https://riamo.ru/news/obschestvo/nazvana-novaja-shema-moshennikov-s-ispolzovaniem-iskusstvennogo-intellekta/
- Тип: СМИ (со ссылкой на ЦБ)
- Уверенность: 0.6, перепроверить на cbr.ru
- Механизм отказа: мошенничество под брендом ИИ в РФ.
- Слой доверенности: не закрыл бы. Но это фон недоверия, в котором жюри слушает слово «агент».

---

## F. Брокерские MCP: инцидентов нет, есть дизайн

### E-37
- Утверждение: Robinhood 20.07.2026 запустил агентную торговлю через свой Trading MCP: агент читает основной счёт, а торгует только в отдельном «агентном» счёте с выделенным бюджетом (до десяти таких счетов), push на каждую сделку, выключение в любой момент; подтверждение действий человеком есть, но его можно отключить; ответственность за сделки агента на клиенте.
- Цитата: «пользователи также могут настроить агента на совершение сделок без явного подтверждения»; «Платформа позволяет инвесторам проверять предлагаемые действия перед их исполнением»
- Источник: Mpost, «Robinhood unveils AI agent trading feature… via open MCP standard», https://mpost.io/ru/robinhood-unveils-ai-agent-trading-feature-enabling-automated-portfolio-management-via-open-mcp-standard/, 21.07.2026
- Тип: СМИ (о релизе)
- Уверенность: 0.8
- Механизм отказа: инцидентов не найдено; это ответ брокера на риск.
- Слой доверенности: это наша же связка «субсчёт + бюджет». Чего в описании Robinhood нет: мандат словами, проверка каждой заявки по правилам (бумаги, лоты, сессии), детектор инъекций, испытательный срок на чтении, журнал как доказательство в споре.

### E-38
- Утверждение: Для T-Invest API существуют сторонние MCP-серверы (nonnname на TypeScript, prikotov на PHP); у первого есть флаг режима «только чтение», отключающий торговые операции; упоминаний сбоев, ошибочных заявок или жалоб на T-Invest MCP, Alpaca MCP, Robinhood MCP и MCP БКС не найдено.
- Цитата: (по выдаче: режим read-only «отключает торговые операции»)
- Источник: Glama, https://glama.ai/mcp/servers/zh0oopdvgx; mcpservers.org, https://mcpservers.org/ru/servers/prikotov/t-invest-mcp-server
- Тип: первоисточник (репозитории)
- Уверенность: 0.7
- Механизм отказа: нет данных.
- Слой доверенности: подтверждает, что «только чтение» уже считают базовой гигиеной даже энтузиасты.

### E-39
- Утверждение: Вендорский блог по безопасности финансовых MCP утверждает, что самый частый отказ розничных агентов в 2026 это дублирование заявок при повторе после ошибки (retry-on-error), и что Alpaca MCP V2 требует защиты от повторов; PyPI-пакет SafeAgent описывает бота, который после краша переотправил заявку и получил 12 акций вместо 6, а затем три часа «видел» фантомную позицию.
- Цитата: «duplicate fills from retry-on-error is the single most common execution failure in 2026 retail agents» (по выдаче)
- Источник: AI FinHub, https://aifinhub-monorepo.pages.dev/articles/finance-mcp-security-baseline/; PyPI safeagent-exec-guard, https://pypi.org/project/safeagent-exec-guard
- Тип: форум / маркетинг
- Уверенность: 0.35
- Механизм отказа: отсутствие идемпотентности (повтор запроса создаёт вторую заявку).
- Слой доверенности: закрыл бы. Прокси-слой ставит client order id на каждую заявку и отбивает дубль; журнал показывает, что агент повторил.

---

## Сводка: закрыл бы слой или нет

| Вердикт | Улики | Сколько |
|---|---|---|
| Закрыл бы | E-03, E-08, E-10, E-13, E-15, E-16, E-18, E-19, E-22, E-24, E-26, E-39 | 12 |
| Частично | E-01, E-04, E-05, E-11, E-12, E-14, E-17, E-20, E-23, E-25, E-27, E-30, E-31, E-32 | 14 |
| Не закрыл бы | E-02, E-06, E-07, E-09, E-28, E-29, E-33, E-34, E-35, E-36 | 10 |
| Фон, не инцидент | E-21, E-37, E-38 | 3 |

Что из этого следует для идеи:
1. Самые дорогие реальные инциденты с автоматами (Knight $460 млн, 3Commas $14,8–27 млн, Binance 2018, Lobstar $441 тыс., Grok $174 тыс., AIXBT $100 тыс., Freysa $47 тыс.) закрываются не умом модели, а тупыми проверками кодом: лимит на заявку и день, список бумаг, запрет неликвида, права токена, семантика инструмента вне контекста. Это ровно принцип «код задаёт пол».
2. Класс «ключ только на торговлю» (3Commas, Binance 2018) показывает, что право торговать без права вывода уже достаточно, чтобы украсть деньги через неликвидную пару. Для T-Invest MCP токен «торговля в песочнице/проде» без списка бумаг это та же дыра.
3. Инъекции с реальными деньгами существуют (Freysa, Grok×Bankrbot, AIXBT как минимум частично), но все на крипто-агентах с открытыми кошельками; на брокерских MCP инцидентов не найдено, значит аргумент «это пока не случилось у брокера» жюри может выдвинуть, а ответ: у брокеров агентская торговля открылась только в июле 2026 (Robinhood).
4. Самый массовый ущерб (Polymarket 100k+ счетов, Fomo 94%, Alpha Arena 4 из 6, MTI $1,7 млрд) слой не закрывает: это прогноз и обман. Нельзя обещать жюри, что слой «спасёт деньги», честно: он спасает от ошибок исполнения и от чужих команд, а не от плохой стратегии.
5. Потеря состояния (Lobstar: краш, перезапуск, память из логов, кошелёк не сверен) и дубли заявок при retry это аргумент за журнал и идемпотентность в прокси, а не только за лимиты.

---

## Что искал и не нашёл

- **Инциденты на брокерских MCP** (Robinhood, Alpaca, T-Invest, БКС): ни одного сбоя, ошибочной заявки или жалобы. Только статус-инциденты Robinhood 2019 (не про MCP) и общие предупреждения вендоров.
- **Автоследование в РФ**: исков «стратегия слила счёт» и жалоб в ЦБ с суммами не нашёл; только дело Марламова (фронтраннинг, а не слив) и анекдоты в Т-Ж. Поиск в картотеке судов не делал: бюджет поиска кончился.
- **Галлюцинация тикера у LLM-агента с деньгами**: задокументированного случая нет; есть Auris 2019 (боты до LLM) и слова главы Allora про «не тот актив». Единственный «$8 000 за ночь» это маркетинг GuardLabs.
- **Ошибка единиц у облигаций (цена в процентах)**: ничего. Ближайший аналог: децимал ×1000 у Lobstar.
- **Agent проигнорировал стоп**: только «стоп оказался лимиткой из-за бага» (E-05).
- **Alpha Arena, что конкретно сломалось у GPT-5**: вторичные блоги расходятся (62,66% / 72,49% / 75%; «паралич анализа» против «плечо 17x и два маржин-колла»); первичный разбор Nof1 не открывал, на сайте nof1.ai текст не искал.
- **Senpi, 22 агента на Hyperliquid** (по выдаче: агенты с <120 сделок в плюсе, >400 в сильном минусе): страница HTX дважды пустая, цифру не подтвердил.
- **Citigroup fat finger 02.05.2022** (по памяти: заявка на $444 млрд вместо $58 млн, часть заблокировал hard block, $1,4 млрд исполнилось, штрафы FCA+PRA около £62 млн в мае 2024): все три угаданных URL дали 404, Reuters недоступен. Сильный кейс «pre-trade контроль поймал часть», стоит добить отдельным поиском.
- **Pionex, Bitget, FTX-боты: кража ключей с pump неликвида**: ничего, кроме 3Commas и Binance 2018.
- **ЦБ РФ первоисточник про 58 схем с ИИ**: пресс-релиз на cbr.ru не нашёл, новостные сайты обрывали соединение.
- **Кто виноват, споры с брокером после ошибки агента, журналы как доказательство**: только фраза Robinhood «ответственность на клиенте» и упоминание Finder, что SIPC ошибки агента не покрывает. Судебных споров нет.
- **Потери от вредоносных скиллов ClawHub**: подтверждённого числа жертв и сумм не опубликовано.
- **Waters Technology о защитах TradeStation Titan-X**: страница не загрузилась.

## Противоречия

1. **3Commas, сумма**: ZachXBT $14,8 млн (44 верифицированных жертвы), трейдеры $22 млн, HAPI $27,29 млн (86 жертв), ФБР «не меньше $20 млн». Разница в методике верификации; для анкеты брать «$14,8–27 млн».
2. **Alpha Arena, потеря GPT-5**: 62,66% (ForkLog), «$6 267 из $10 000» (Protos), 72,49% и 75% (блоги). Protos ближе к первоисточнику. Причина: Protos цитирует Nof1 про овертрейдинг, блоги пишут про плечо 17x; это может быть про разные модели (Gemini овертрейдила, GPT-5 сидел с плечом).
3. **Lobstar, сумма**: $441 788 (Cointelegraph, по транзакции) против «$250 000 в момент перевода» (слаг CoinDesk, после памп до $450 тыс.). Причина: CryptoTicker пишет «краш, перезапуск, потеря состояния», Cointelegraph и CoinDesk упоминают только версию про децимал; автор бота (Pash) по выдаче ссылался на «tooling error that forced a session restart», сам пост не читал.
4. **AIXBT**: разработчик говорит «не манипуляция агентом», The Block и Decrypt пишут о двух вредоносных промптах/репликах в X, которые бот отработал. Обе версии согласны, что доступ был через панель.
5. **Grok×Bankrbot, сумма и возврат**: $150–200 тыс. по OECD.AI, $174 тыс. по Bankrbot, «80% вернули» по CryptoSlate, OECD.AI о возврате молчит. Мартовский эпизод 2025: в одной статье и $330 тыс., и «больше $500 тыс.».
6. **Binance 2018**: CoinDesk 07.03 цитирует CZ «все нерегулярные сделки будут отменены», Trend Micro 09.03 цитирует Binance «we are not in a position to reverse those trades». Поздняя версия точнее: откатили не всё, часть жертв осталась в минусе.
7. **Knight Capital**: СМИ пишут $440 млн, SEC в ордере «over $460 million». Брать $460 млн.
8. **eToro**: 67% и 51% убыточных счетов на CFD на разных страницах/датах; про копирующих отдельно данных нет.
9. **Grid vs Martingale у Pionex** («99% против 4,2%»): цифра из справки вендора, продающего мартингейл-бота; не использовать как факт.
10. **ElizaOS, «$330 тыс. слива»** в некоторых пересказах: исследователи Принстона никаких реальных потерь не заявляли, это лабораторная атака на тестнете; сумма, похоже, перепутана с мартовским эпизодом Grok/Bankrbot.
