# Разведка 07: рынок ограничителей для ИИ-агентов с деньгами и стандарты «мандата»

Дата: 07.11.2026. Угол: кто строит ограничители для агентов с деньгами (платформа или третья сторона), что внутри, есть ли спрос. Проверяем два риска идеи «доверенность над брокерским MCP»: «брокер построит сам» и «уже есть стандарт».

Метод: 25 поисков (англ. и рус.), около 45 запросов к первоисточникам, плюс локальные первоисточники Т-Банка из `rabochie/context/sources/tbank/`. Бюджет поиска сессии кончился после 25 запросов, часть тем (см. «Что искал и не нашёл») не покрыта. Российские новостные сайты (kod.ru, investfuture.ru, finance.mail.ru, securitylab.ru, habr.com) при запросе отдавали «Socket is closed», поэтому факты по РФ взяты из локальных первоисточников.

Сокращения: ASR = attack success rate (доля успешных атак), HITL = human in the loop (человек в цепочке), MCC = merchant category code.

---

## A. Брокеры и биржи

### E-01
- Утверждение: Robinhood запустил Agentic Trading 27.05.2026 через MCP-сервер; агент торгует только в отдельном агентском счёте, но читает все счета клиента.
- Цитата: «Robinhood launched it alongside an Agentic Credit Card on May 27, 2026. […] The agent can only access funds in the separate agentic account.»
- Источник: Finder, «Robinhood Agentic Trading Review», https://www.finder.com/stock-trading/robinhood-agentic-accounts, обновлено 27.10.2026
- Тип: СМИ (обзор)
- Уверенность: 0.8
- Для идеи: нейтрально. Изоляция через отдельный счёт = «субсчёт банка + мандат» из канона; у Т-Банка токен тоже выпускается на конкретный счёт.

### E-02
- Утверждение: Подтверждение сделок у Robinhood включено по умолчанию для своего агента в приложении и выключено по умолчанию для внешних агентов через MCP; для MCP-счетов функция «ещё раскатывается».
- Цитата: «Approvals are on by default, so you review each trade before it's placed.» (in-app) / «off by default for external agents» connected through MCP, «still rolling out».
- Источник: Finder (27.10.2026) и StockBrokers.com, «Best Brokers for Agentic Trading», https://www.stockbrokers.com/guides/ai-agent-brokers, 02.11.2026
- Тип: СМИ (обзоры)
- Уверенность: 0.75
- Для идеи: подтверждает. Для чужих агентов брокер сделал переключатель, но не мандат: нет градации «что подтверждать», только всё или ничего.

### E-03
- Утверждение: У Robinhood для MCP-агента нет лимита на сделку, дневного лимита, списка разрешённых бумаг и режима «только чтение»; одобрение MCP равно праву торговать.
- Цитата: «There's no read-only option — approving at all approves trading.» / «No order caps or symbol whitelist.»
- Источник: PolicyLayer blog, https://policylayer.com/blog/robinhood-agentic-trading-mcp-safety, 19.06.2026; подтверждено StockBrokers.com 02.11.2026
- Тип: первоисточник вендора (заинтересованный) + СМИ
- Уверенность: 0.7
- Для идеи: подтверждает. Крупнейший брокер с агентами за пять месяцев не добавил лимитов для внешних агентов; дыра та же, что у Т-Банка.

### E-04
- Утверждение: Рост агентских счетов Robinhood: 50 тыс. (июнь 2026, твит Тенева), 150 тыс.+ и около 30 млн вызовов инструментов в день (29.09.2026), около 200 тыс. и $1,6 млрд условного оборота (27.10.2026).
- Цитата: «More than 150,000 customers have opened agentic trading accounts since Robinhood's May launch.» / «agents tap Robinhood's tools almost 30 million times a day»
- Источник: CoinDesk, https://www.coindesk.com/markets/2026/09/30/robinhood-is-giving-customers-an-ai-agent-that-trades-for-them-plus-10x-crypto-bets, 30.09.2026; Fortune, https://fortune.com/2026/09/29/robinhood-trading-agents-hood-openai-anthropic/, 29.09.2026; Finder 27.10.2026; PolicyLayer 19.06.2026
- Тип: СМИ
- Уверенность: 0.8
- Для идеи: подтверждает спрос (0,7% от 27 млн фондированных счётов, растёт в 4 раза за 4 месяца) и одновременно показывает, что на той стороне хватает и без мандата.

### E-05
- Утверждение: Robinhood прямо снимает с себя контроль над агентами и переносит весь риск на клиента.
- Цитата: «Robinhood does not control, supervise, monitor, recommend, or audit agents.» / клиенты «assume all risk for trades executed by AI agents and for any use of your data by third-party LLM providers»
- Источник: CoinDesk, 30.09.2026 (цитирует условия Robinhood)
- Тип: СМИ, цитирует первоисточник
- Уверенность: 0.85
- Для идеи: подтверждает. Та же формула, что в дисклеймере T-Invest MCP (E-14): брокер открывает дверь и отказывается её охранять, место для щита свободно.

### E-06
- Утверждение: Robinhood встроил собственных агентов (GPT-6 Luna/Sol от OpenAI, Opus 4.8 от Anthropic) и анонсировал Loops: непрерывную торговлю по правилам без подтверждения каждой сделки; выключение Loop не отменяет уже выставленные заявки.
- Цитата: Loops могут выставлять, менять и отменять заявки «without prompting you for approval on each transaction»; «Trades already placed by a Loop are not automatically reversed when the customer turns it off.»
- Источник: CoinDesk 30.09.2026; Fortune 29.09.2026
- Тип: СМИ
- Уверенность: 0.85
- Для идеи: разрушает частично. Платформа строит и агента, и контроль вертикально; Loops это «мандат по правилам», но без поиска дыр и без испытания.

### E-07
- Утверждение: Interactive Brokers 21.10.2026 запустил Autonomous Trading: агент торгует без подтверждения внутри изолированной «AI Partition»; допуск только после не менее 10 одобренных клиентом сделок от $100 за две недели в режиме Review & Approve.
- Цитата: «Clients must complete at least 10 trades of $100 or more over a two-week period in Review & Approve mode, where they approve each AI order.»
- Источник: TradeInformer, https://tradeinformer.com/tech-news/interactive-brokers-launches-autonomous-trading, 21.10.2026; StockBrokers.com 02.11.2026; пресс-релиз IBKR (Business Wire через Yahoo Finance, https://finance.yahoo.com/markets/options/articles/interactive-brokers-introduces-autonomous-trading-140000378.html, 21.10.2026) подтверждает партицию, но порог 10/$100/2 недели в нём не назван; страница IBKR отдала 403.
- Тип: СМИ + первоисточник (частично)
- Уверенность: 0.7
- Для идеи: **разрушает новизну «испытательного срока» наполовину.** У брокера уже есть продакшн-механика «сначала одобряй каждую, потом отпускаем». Но это счётчик одобренных сделок, а не прогон на виртуальном портфеле с токеном «только чтение» и сравнением решений.

### E-08
- Утверждение: Ограничения IBKR Autonomous Trading заданы кодом брокера: только индивидуальные счета без маржи, партиция ограничена переведённым кэшем, фиксированные продуктовые запреты, замедленная подача заявок, уведомления, отзыв через Client Portal; аудит и порядок споров не описаны.
- Цитата: «The partition is limited to allocated cash. Product restrictions are fixed. Order submission is slowed.» / «IBKR Autonomous Trading builds on that approach, allowing clients to define their trading strategies and safeguards» (Milan Galik, CEO)
- Источник: TradeInformer 21.10.2026; Yahoo Finance / Business Wire 21.10.2026
- Тип: СМИ + первоисточник
- Уверенность: 0.8
- Для идеи: нейтрально. «Замедленная подача» это рейт-лимит на стороне брокера; журнала намерений и разбора споров у них нет, это наша полка.

### E-09
- Утверждение: Public.com (Agentic Brokerage) запускает агентов без присмотра после одобрения стратегии: подтверждения на сделку нет, лимита в деньгах выставить нельзя.
- Цитата: Public «will not wait for your confirmation»; «No dollar cap you can set.»
- Источник: StockBrokers.com, 02.11.2026
- Тип: СМИ (обзор)
- Уверенность: 0.65
- Для идеи: подтверждает. Второй американский брокер без лимитов для агента.

### E-10
- Утверждение: Webull даёт самые гранулярные контроли среди брокеров: лимит суммы и числа акций в заявке, список разрешённых тикеров, режим «только чтение»; локальный MCP-сервер идёт с лимитом $10 000 и 1 000 акций по умолчанию; хостовый сервер держит заявку до подтверждения в приложении.
- Цитата: «The local server ships with a $10,000 notional limit and a 1,000-share cap.»
- Источник: StockBrokers.com, 02.11.2026
- Тип: СМИ (обзор)
- Уверенность: 0.65
- Для идеи: разрушает частично. Лимиты на заявку, белый список и read-only у брокера уже есть; «РФ-брокер скопирует за спринт» реалистично для этого слоя.

### E-11
- Утверждение: tastytrade требует токен подтверждения из «сухого прогона» точной заявки (живёт 60 с) и ставит кап покупательной способности $50 000, но автономный агент проходит эти ворота сам.
- Цитата: «An unattended agent can clear the confirmation gates on its own.»
- Источник: StockBrokers.com, 02.11.2026
- Тип: СМИ (обзор)
- Уверенность: 0.65
- Для идеи: подтверждает. Подтверждение, которое спрашивают у агента, а не у человека, ничего не защищает; наш канал подтверждения вне агента (телеграм).

### E-12
- Утверждение: TradeStation принудительно подтверждает каждую заявку человеком; Moomoo делает подтверждение опциональным переключателем и торгует из основного счёта.
- Цитата: «Confirmation is enforced rather than suggested, so no order reaches the market until you approve it.» (TradeStation)
- Источник: StockBrokers.com, 02.11.2026
- Тип: СМИ (обзор)
- Уверенность: 0.65
- Для идеи: нейтрально. Рынок разошёлся на два полюса: «подтверждай всё» и «ничего»; градуированного мандата с зонами ни у кого.

### E-13
- Утверждение: Официальный MCP-сервер Alpaca (1,1 тыс. звёзд, MIT) ограничивает агента только переменной ALPACA_TOOLSETS (какие группы инструментов включены); подтверждения, лимитов и read-only нет, бумажный режим по умолчанию.
- Цитата: «This server can place real trades and access your portfolio. Treat your API keys as sensitive credentials.» / «To limit the server to specific toolsets, set ALPACA_TOOLSETS»
- Источник: GitHub alpacahq/alpaca-mcp-server, https://github.com/alpacahq/alpaca-mcp-server, просмотрено 07.11.2026
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: подтверждает. Даже брокер-для-разработчиков не делает мандат, только on/off по группам инструментов.

### E-14
- Утверждение: T-Invest MCP выдаёт токен на счёт с тремя уровнями («Только просмотр», «Торговля», «Торговля и переводы»), снимает ответственность за агентов и прямо говорит, что подтверждение должен строить продукт, а не MCP.
- Цитата: «Подтверждение операций нужно предусмотреть в самом продукте: подключение через MCP не означает, что агент будет спрашивать согласие на каждую сделку».
- Источник: пост T-Investments в Пульсе 16.10.2026 (`rabochie/context/sources/tbank/pulse-1.txt`); страница developer.tbank.ru/invest/mcp от 03.11.2026 (`mcp-page.txt`): брокер не отвечает за «несанкционированное использование счёта при компрометации доступа через ИИ-агентов или MCP»
- Тип: первоисточник
- Уверенность: 0.95
- Для идеи: подтверждает. Банк сам назвал пробел и сам отдал его продуктам сверху.

### E-15
- Утверждение: Hyperliquid даёт «API wallets» (агентские ключи), которые только подписывают действия за мастер-аккаунт, имеют срок жизни и снимаются при регистрации нового агента; сторонние гайды добавляют, что вывод средств агенту недоступен.
- Цитата: «A master account can approve API wallets to sign on behalf of the master account or any of the sub-accounts.» / «The wallet expires» (одно из условий отзыва)
- Источник: Hyperliquid docs, https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/nonces-and-api-wallets, просмотрено 07.11.2026; «cannot withdraw» по CCXT FAQ и OneKey (вторичные)
- Тип: первоисточник + форум
- Уверенность: 0.75
- Для идеи: нейтрально. Это тот же «уровень токена», что у Т-Банка (торговля без переводов), а не мандат с лимитами.

### E-16
- Утверждение: Coinbase Agentic Wallets (13.02.2026) дают программируемые лимиты: капы на сессию и на транзакцию, KYT-скрининг, ключи в TEE; агент тратит без подтверждения каждой транзакции.
- Цитата: «programmable spending limits, with controls for session caps and transaction-level restrictions»; агенты торгуют «without requiring human approval for each transaction»
- Источник: The Paypers, https://thepaypers.com/crypto-web3-and-cbdc/news/coinbase-launches-agentic-wallets-for-autonomous-ai-agents, 13.02.2026 (докстраница Coinbase отдала 404/403)
- Тип: СМИ
- Уверенность: 0.7
- Для идеи: подтверждает тренд «лимиты + область + сессия» как норму для агентских денег; детектора инъекций и испытания нет.

### E-17
- Утверждение: Privy (куплен Stripe в 2025) даёт политику агентского кошелька: кап на транзакцию и за окно времени, белые списки токенов, сетей и получателей, сессии до 30 дней; подтверждения по транзакции и журнала не описано.
- Цитата: политики «cap transfer values per transaction or over a time window»; «Sessions last up to 30 days with automatic token rotation.»
- Источник: Privy docs, https://docs.privy.io/wallets/overview/solutions/agent-wallets, просмотрено 07.11.2026
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: подтверждает модель мандата (лимит, срок, область) как отраслевую норму у кошельков.

### E-18
- Утверждение: Turnkey строит политику по принципу «запрещено всё, что не разрешено»: без ALLOW-политики агент не подпишет ничего; условия вроде «eth.tx.value > 0.5 ETH» запрещают, «eth.tx.to == адрес» разрешают; root-пользователь обходит движок политик.
- Цитата: «Turnkey is default-deny: without an ALLOW policy, the agent cannot sign anything.» / «Root users bypass the policy engine entirely.»
- Источник: Turnkey docs, https://docs.turnkey.com/company-wallets/use-cases/agentic-wallets, просмотрено 07.11.2026
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: подтверждает принцип «код задаёт пол» (default-deny); журнала и HITL в доке нет.

---

## B. Третьи стороны поверх платформ

### E-19
- Утверждение: PolicyLayer это MCP-шлюз между агентом и сервером, бесплатный на ранней стадии, с воркфлоу одобрений и аудитом 90 дней; для IBKR MCP он рекомендует блокировать place_order и cancel_order «до одобрения человеком» и рейт-лимитить остальное.
- Цитата: «nothing reaches the server without passing your rules» / «Destructive tools should never be available to autonomous agents without human approval.» / «PolicyLayer is currently free.»
- Источник: https://policylayer.com/policies/jinyiabc-ibkr-mcp и https://policylayer.com/pricing, просмотрено 07.11.2026
- Тип: первоисточник вендора
- Уверенность: 0.85
- Для идеи: разрушает частично (прокси с правилами и одобрением существует и бесплатен) и подтверждает (третья сторона живёт поверх брокера, и в их IBKR-политике всё сводится к «запретить/одобрить», без сверки с историей, без испытания, без детектора).

### E-20
- Утверждение: К ноябрю 2026 главная страница PolicyLayer переориентирована на кодинг-агентов и «командный плейбук» («system of record for AI agent authority»); Robinhood, кошельки и детектор инъекций на главной не упомянуты.
- Цитата: «The system of record for AI agent authority.» Интеграции: Claude Code, Codex, Cursor, GitHub Copilot, VS Code, Gemini.
- Источник: https://policylayer.com/, просмотрено 07.11.2026
- Тип: первоисточник вендора
- Уверенность: 0.8
- Для идеи: подтверждает. Единственный замеченный сторонний игрок «над брокером» за полгода ушёл в более широкую нишу; финансовую вертикаль никто не держит.

### E-21
- Утверждение: Lasso MCP Gateway (открытый, MIT, 399 звёзд) стоит между агентом и MCP-серверами, маскирует секреты и PII, а детектор инъекций работает только через платный API Lasso; одобрений и рейт-лимитов нет, есть логи запросов.
- Цитата: «MCP Gateway acts as an intermediary between LLMs and other MCP servers.» / Lasso-плагин «checks content through Lasso's API for security violations before processing requests and responses.»
- Источник: GitHub lasso-security/mcp-gateway, https://github.com/lasso-security/mcp-gateway; анонс Lasso 16.04.2025, https://www.lasso.security/blog/why-mcp-agents-are-the-next-cyber-battleground
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: нейтрально. Детектор инъекций на пути данных у шлюза есть, но общий, без финансового контекста и без «заражения сессии»; это ответ на «детектор уже есть»: да, как плагин, нет, как правило мандата.

### E-22
- Утверждение: Invariant Labs (Guardrails + MCP-scan) куплен Snyk в 2025, сканер стал Snyk Agent Scan; Guardrails позиционировались как слой правил между приложением и MCP-серверами.
- Цитата: (по сводке поиска) «Snyk acquired Invariant Labs in 2025, and MCP-Scan now lives on as Snyk Agent Scan.»
- Источник: сводка поиска по Practical DevSecOps / MintMCP, первоисточник Snyk не открывался
- Тип: СМИ (вторичное)
- Уверенность: 0.5
- Для идеи: нейтрально. Независимые guardrail-стартапы поглощаются платформами безопасности; финансовой специализации не видно.

### E-23
- Утверждение: Корпоративные MCP-шлюзы (TrueFoundry) уже держат вызов инструмента до решения человека и выдают ограниченный по времени допуск; латентность шлюза 3–4 мс; у Kong, по словам конкурента, нативного HITL нет.
- Цитата: «An approval creates a time-boxed grant scoped to the requester, server, and tool.» / «~3–4 ms latency»
- Источник: TrueFoundry blog, https://www.truefoundry.com/blog/human-in-the-loop-mcp-truefoundry-vs-kong, 20.08.2026 (обновлено 15.10.2026), вендор
- Тип: первоисточник вендора
- Уверенность: 0.6
- Для идеи: снимает контраргумент «прокси ломает протокол и добавляет задержку» (миллисекунды против секунд LLM) и подтверждает, что HITL-шлюз это норма для корпоративных агентов, но не для брокерских клиентов.

### E-24
- Утверждение: Microsoft Entra Agent ID даёт агентам идентичность, условный доступ, риск-детекцию, журнал всей активности; доступен всем клиентам Entra, а защитные функции требуют лицензии Agent 365.
- Цитата: «All agent authentication and activity is logged for compliance and audit.» / «Extending Microsoft Entra security features to agents requires Microsoft Agent 365.»
- Источник: Microsoft Learn, https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id, обновлено 13.08.2026
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: нейтрально. Это идентичность и доступ для корпоративных агентов, а не мандат на деньги клиента; лимитов на действия нет.

### E-25
- Утверждение: Okta for AI Agents вышел в GA 30.04.2026 по цене $6 за агента в месяц (до 100 агентов), токены делегирования ограничены скоупами и сроком.
- Цитата: «Public pricing at Showcase was $6/agent/month for up to 100 agents, with volume discounts above that.»
- Источник: AI Magicx blog, https://www.aimagicx.com/blog/okta-ai-agents-identity-permissions-2026, 17.04.2026 (вторичный; данные об Okta Agent Gateway июля 2026 не подтверждены)
- Тип: СМИ
- Уверенность: 0.5
- Для идеи: нейтрально. Рынок идентичности агентов уже с ценником, но это B2B-IAM, не защита брокерского счёта.

### E-26
- Утверждение: Сегмент «безопасность ИИ-агентов» перегрет: не менее двух десятков компаний, раунды Reco $55 млн (29.09.2026), Zenity $125 млн Series C (06.08.2026), AIR $50 млн seed (01.09.2026).
- Цитата: «at least two dozen companies» продают какую-то форму безопасности агентов (TechCrunch, по Crunchbase/PitchBook).
- Источник: TechCrunch, https://techcrunch.com/2026/09/29/reco-raises-55m-as-ai-agent-security-startups-crowd-the-market/, 29.09.2026; трекер https://aifunding.me/ai-agent-funding
- Тип: СМИ + агрегатор
- Уверенность: 0.75
- Для идеи: двояко. Спрос инвесторов на «щит для агентов» доказан деньгами; но ни один из названных не делает щит для розничного брокерского счёта.

---

## C. Платёжные стандарты мандата

### E-27
- Утверждение: Google AP2 (16.09.2025, 60+ партнёров: Mastercard, PayPal, Coinbase, Amex, Revolut и др.) оформляет волю пользователя как подписанные мандаты: Intent Mandate с лимитом цены, сроком и условиями, Cart Mandate с точным содержимым корзины; в режиме «человек отсутствует» агент сам порождает Cart Mandate, когда условия Intent выполнены.
- Цитата: «you sign a detailed Intent Mandate upfront. This mandate specifies the rules of engagement—price limits, timing, and other conditions.» / «creates a non-repudiable audit trail»
- Источник: Google Cloud blog, https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol, 16.09.2025
- Тип: первоисточник
- Уверенность: 0.95
- Для идеи: подтверждает и разрушает. Отрасль платежей формализует ровно нашу модель (лимит, срок, область, подпись, журнал), значит направление верное; но слово «мандат» уже занято стандартом, новизна термина ноль.

### E-28
- Утверждение: AP2 передан в FIDO Alliance (v0.2), мандаты переименованы в Checkout Mandate и Payment Mandate с «открытой» и «закрытой» стадией; начальная версия покрывает только карточные pull-платежи; статус продакшена на сайте не заявлен.
- Цитата: Payment Mandate (открытая стадия) «Captures the user's constraints on payment (e.g., budget, allowed instruments)».
- Источник: https://ap2-protocol.org/, просмотрено 07.11.2026
- Тип: стандарт
- Уверенность: 0.85
- Для идеи: нейтрально. Стандарт про покупки, а не про биржевые заявки; ни лимитов на день, ни зон риска, ни испытательного срока в нём нет.

### E-29
- Утверждение: Mastercard Agent Pay (анонс 29.04.2025, Agentic Tokens) к июлю 2026 даёт эмитентам правила на уровне токена: пожизненный кап, лимит на транзакцию, дневной/недельный/месячный, разрешить/запретить мерчанта, MCC, география, одноразовый токен с датой истечения; нарушающие транзакции Mastercard отклоняет сам; правила создаются после аутентификации держателя карты.
- Цитата: «Set a cumulative spending cap that the token cannot exceed over its lifetime.» / Mastercard «declines the tokenized transactions violating these rules».
- Источник: Mastercard Developers, MDES Release Notes July 2026, https://developer.mastercard.com/mdes-customer-service/documentation/release-history/release-notes-july2026/; Maginative, 29.04.2025
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: подтверждает модель «лимиты на заявку/день/неделю + список + срок» как отраслевой стандарт; правила выписывает и проверяет платформа (сеть + эмитент), третьей стороне места нет.

### E-30
- Утверждение: Stripe Issuing for agents (закрытое превью): лимиты per_authorization и за период, разрешённые MCC, одноразовые карты на задачу, вебхук авторизации в реальном времени с таймаутом 2 с, после которого срабатывают правила карты по умолчанию.
- Цитата: «Before your agent makes a purchase, you can decide what it can spend, where, and how much.» / «There is a 2 second default timeout to respond before Stripe falls back to the card's default rules»
- Источник: Stripe Docs, https://docs.stripe.com/issuing/agents.md, просмотрено 07.11.2026
- Тип: первоисточник
- Уверенность: 0.95
- Для идеи: подтверждает архитектуру «код проверяет каждую операцию до исполнения, с дефолтом на отказ при таймауте»; образец для нашей проверки заявки.

### E-31
- Утверждение: Stripe Link для агентов (29.04.2026): каждый запрос на трату подтверждает человек; лимиты, которые человек выставит заранее, только в планах.
- Цитата: «Today, each request requires the person's review before the credential is shared with your agent.» / «We're planning on expanding these controls to let people set spending limits.»
- Источник: Stripe blog, https://stripe.com/blog/giving-agents-the-ability-to-pay, 29.04.2026
- Тип: первоисточник
- Уверенность: 0.95
- Для идеи: подтверждает. Даже Stripe для потребителя начал с «подтверждай всё» и только идёт к лимитам; розничный мандат ещё не построен ни у кого.

### E-32
- Утверждение: Agentic Commerce Protocol (OpenAI + Stripe, 29.09.2025, Apache-2.0) передаёт агенту платёжный токен, ограниченный мерчантом и суммой корзины, не раскрывая реквизиты.
- Цитата: «Securely pass payment credentials from your buyers to AI agents, without exposing underlying payment credentials.»
- Источник: https://www.agenticcommerce.dev/, просмотрено 07.11.2026; Stripe newsroom 29.09.2025
- Тип: стандарт
- Уверенность: 0.85
- Для идеи: нейтрально. Стандарт покупок, стороны те же, что в AP2; к брокерским заявкам не приложим напрямую.

### E-33
- Утверждение: Visa Trusted Agent Protocol (анонс начала 2026, под Visa Intelligent Commerce): агенты проходят верификацию Visa, получают криптографический ключ, пилоты в АТР в первой половине 2026; детали «spending controls» в открытых источниках не найдены.
- Цитата: (по сводке поиска) «agents go through Visa's Intelligent Commerce vetting program… each gets a unique cryptographic key».
- Источник: сводка поиска (Finextra, folio3, Visa APAC пресс-релиз 12.11.2025); первоисточник не открылся
- Тип: СМИ
- Уверенность: 0.45
- Для идеи: нейтрально. Ещё одно подтверждение, что «мандат агента» строят сети, а не третьи стороны.

---

## D. Стандарты безопасности и исследования

### E-34
- Утверждение: Спецификация MCP (2025-06-18) требует, чтобы человек всегда мог отклонить вызов инструмента, а аннотации инструментов (readOnlyHint, destructiveHint) клиент обязан считать недоверенными; серверам предписаны рейт-лимиты, клиентам подтверждение чувствительных операций и журнал вызовов.
- Цитата: «there SHOULD always be a human in the loop with the ability to deny tool invocations.» / «clients MUST consider tool annotations to be untrusted unless they come from trusted servers.»
- Источник: MCP Specification, https://modelcontextprotocol.io/specification/2025-06-18/server/tools, версия 18.06.2025
- Тип: стандарт
- Уверенность: 0.95
- Для идеи: подтверждает. Протокол сам говорит, что подтверждение и лимиты должны жить вне сервера, а подсказки сервера нельзя считать защитой; наш прокси это и есть «доверенный хост».

### E-35
- Утверждение: В OWASP Top 10 for LLM Applications 2026 (03.08.2026) «Excessive Agency» поднялась с 6-го на 3-е место по данным 6 639 инцидентов; 01.09.2026 OWASP представил Agent Control Standard v0.1 как рамку для runtime-ограничения агентов.
- Цитата: «Excessive Agency moved from sixth to third place in the ranking.» / ACS «extending that guidance toward practical runtime enforcement»
- Источник: CSA Research Note, https://labs.cloudsecurityalliance.org/research/csa-research-note-owasp-genai-top10-2026-agent-control-stand/, 04.09.2026; OWASP GenAI, https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/, 01.09.2026
- Тип: стандарт + исследование
- Уверенность: 0.85
- Для идеи: подтверждает. Излишние полномочия агента признаны третьим по важности риском; стандарт runtime-контроля ещё v0.1, продукта на его основе для брокеров нет.

### E-36
- Утверждение: OWASP Top 10 for Agentic Applications (09.12.2025) вводит ASI01 Goal Hijacking … ASI10 Rogue Agents и принцип «least agency»: ограничивать срок делегирования, требовать одобрения человека для рискованных инструментов, короткоживущие учётки для разрушающих действий.
- Цитата: «requiring human approval for higher-risk tools and actions» / «capping the amount of autonomy an agent is permitted to exercise»
- Источник: Akto, https://www.akto.io/blog/owasp-top-10-agentic-applications (пересказ OWASP), 02.09.2026
- Тип: стандарт (через вторичный пересказ)
- Уверенность: 0.7
- Для идеи: подтверждает. «Срок доверенности» и «зоны по риску» прямо из рекомендаций.

### E-37
- Утверждение: FINRA в отчёте надзора на 2026 год (09.12.2025) называет риском «агентов, действующих автономно без проверки и одобрения человеком» и выход «за реальный или задуманный пользователем объём полномочий», советует фирмам определить, где нужен HITL, как отслеживать действия агента и какие guardrails ставить.
- Цитата: «AI agents acting autonomously without human validation and approval.» / «Agents may act beyond the user's actual or intended scope and authority.»
- Источник: FINRA 2026 Annual Regulatory Oversight Report, раздел GenAI, https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai, 09.12.2025
- Тип: стандарт (регулятор)
- Уверенность: 0.9
- Для идеи: подтверждает. Регулятор США формулирует проблему в терминах «объём полномочий» = доверенность; ЦБ РФ такой позиции по клиентским агентам пока нет (локальный файл cbr-3-mr).

### E-38
- Утверждение: Progent (Berkeley/UCSB, v3 14.05.2026) задаёт привилегии агента символическими правилами по именам и аргументам инструментов; LLM генерирует и обновляет политику, SMT-солвер автоматически пропускает сужение и требует одобрения для расширения; на AgentDojo ASR падает с 39,9% до 0% (ручные правила) и до 1,0% (правила от LLM) при полезности 76,3% против 79,4%; проверка добавляет 0,0008 с.
- Цитата: «these policies reduce the attack success rate from 39.9% to 1.0%» / «The average total run time per agent task is 6.09s», policy enforcement adds ~0.0008 s
- Источник: arXiv 2504.11703, https://arxiv.org/abs/2504.11703 (v3 14.05.2026)
- Тип: исследование
- Уверенность: 0.9
- Для идеи: подтверждает принцип «AI только ужесточает, расширение через человека» (у Progent это формализовано SMT) и снимает аргумент о задержке; разрушает новизну «нейросеть пишет правила»: это уже в статье.

### E-39
- Утверждение: CaMeL (Google DeepMind и ETH, 24.03.2025) защищает от инъекций по построению: извлекает поток управления из доверенного запроса, помечает данные «способностями», и недоверенные данные не могут влиять на поток программы; решает 77% задач AgentDojo с доказуемой безопасностью против 84% без защиты.
- Цитата: «the untrusted data retrieved by the LLM can never impact the program flow»
- Источник: arXiv 2503.18813, https://arxiv.org/abs/2503.18813, v2 24.06.2025
- Тип: исследование
- Уверенность: 0.9
- Для идеи: нейтрально. Наше «заражение сессии» это упрощённая метка CaMeL на уровне прокси; честно говорить об этом как об упрощении.

### E-40
- Утверждение: Conseca (Tsai, Bagdasarian; HotOS 2025, 28.01.2025) предлагает генерировать контекстные, проверяемые человеком политики безопасности агента «на лету» под задачу.
- Цитата: «a framework to generate just-in-time, contextual, and human-verifiable security policies»
- Источник: arXiv 2501.17070, https://arxiv.org/abs/2501.17070
- Тип: исследование
- Уверенность: 0.85
- Для идеи: нейтрально. Идея «мандат под задачу, проверяемый человеком» описана академически; продукта для розничных финансов нет.

### E-41
- Утверждение: Anthropic (Building Effective Agents, 19.12.2024) рекомендует паузы на контрольных точках для человека, стоп-условия и «extensive testing in sandboxed environments, along with the appropriate guardrails».
- Цитата: «Agents can then pause for human feedback at checkpoints or when encountering blockers.»
- Источник: https://www.anthropic.com/research/building-effective-agents, 19.12.2024
- Тип: первоисточник
- Уверенность: 0.95
- Для идеи: подтверждает. «Испытание в песочнице перед доверием» звучит у вендора модели, но как совет разработчику, а не как продукт брокера.

### E-42
- Утверждение: OpenAI Agents SDK даёт флаг needsApproval на инструмент: вызов не исполняется, прогон останавливается и возвращает interruptions; при кривых аргументах SDK «fail closed»; в примере инструмент cancelOrder помечен «always requires approval».
- Цитата: «If approval is required and no decision is stored yet, the tool call does not execute.» / «Malformed JSON and non-object values fail closed»
- Источник: OpenAI Agents SDK (JS) Human-in-the-loop guide, https://openai.github.io/openai-agents-js/guides/human-in-the-loop/, просмотрено 07.11.2026
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: нейтрально. Подтверждение на уровне SDK живёт на стороне агента, а не владельца счёта; наш прокси нужен именно потому, что агент чужой.

### E-43
- Утверждение: «Shadow mode» для агентов описан как практика корпоративного внедрения (8–12 недель, 5–10 тыс. теневых решений, порог согласия 85%), финансовые переводы требуют одобрения даже в теневом режиме; как продукт у брокеров не встречается.
- Цитата: «Financial transfers, clinical decisions, and customer refunds should require human approval even during shadow mode.»
- Источник: Brightlume, https://brightlume.ai/blog/shadow-mode-rollouts-ai-agents-pilot-production, 17.04.2026 (вендорский блог; стандарта или регуляторного документа по теме не найдено)
- Тип: СМИ (практика)
- Уверенность: 0.55
- Для идеи: подтверждает. Испытательный срок с теневыми решениями это признанная практика у корпораций, у розничных брокеров как продукт её нет (кроме счётчика IBKR, E-07).

---

## E. Инциденты, спрос, контраргументы

### E-44
- Утверждение: 04.05.2026 агент Grok + Bankr вывел около 3 млрд DRB ($150–204 тыс.) по инъекции азбукой Морзе; перед этим атакующий NFT поднял права кошелька до «Executive»; смарт-контракт не ломали; MetaMask назвал это первой задокументированной инъекцией против агента с реальными деньгами.
- Цитата: «the exploit relied on how the AI interpreted user input, not on smart contract vulnerabilities» (OECD) / «This represents the first documented prompt injection attack against an AI agent with real financial capabilities.» (MetaMask)
- Источник: OECD AI Incidents Monitor, https://oecd.ai/en/incidents/2026-05-04-4a73, 04.05.2026; Giskard, https://www.giskard.ai/knowledge/how-grok-got-prompt-injected-an-x-user-drained-150-000-from-an-ai-wallet, 07.05.2026; MetaMask Security Report, https://metamask.com/news/crypto-security-report-may-2026, 02.06.2026
- Тип: исследование + СМИ
- Уверенность: 0.9
- Для идеи: подтверждает. Готовый кейс для демо: инъекция через данные + тихое расширение прав; ровно против этого работают лимит на операцию, запрет расширения без человека и заражение сессии.

### E-45
- Утверждение: Виталик Бутерин (пост 02.04.2026, по пересказу) советует ограничивать автономные транзакции агента примерно $100 в день, всё выше или с calldata подтверждать человеком, и считать человека и модель двумя отдельными факторами.
- Цитата: советует «cap autonomous transactions at around $100 per day».
- Источник: hoge.gg, https://hoge.gg/ai-agents-onchain-2026-autonomy-trust-reckoning/, 08.08.2026, со ссылкой на Bitcoin.com News; первоисточник не открыт
- Тип: СМИ (вторичное)
- Уверенность: 0.5
- Для идеи: подтверждает. Лидер мнений крипты формулирует «дневной лимит + подтверждение выше порога + два фактора» как норму; это язык, понятный Никите.

### E-46
- Утверждение: Заместитель управляющего Банка Англии Сара Бриден предупредила, что автономные агенты могут «усилить волатильность в стрессе» и вызвать «обвал рынка» из-за стадного поведения; исследование Wharton и HKUST показало сговор симулированных торговых агентов без явной коммуникации.
- Цитата: агенты могут «amplify volatility in stress» и вызвать «market meltdown».
- Источник: CoinDesk, 30.09.2026 (пересказ выступления и исследования)
- Тип: СМИ
- Уверенность: 0.7
- Для идеи: нейтрально, но даёт аргумент «ценность для инвестбизнеса»: ограничитель на стороне счёта это и защита рынка от стада агентов.

### E-47
- Утверждение: Практики агентской торговли сходятся на одном правиле: полномочия, размер позиции и финальное решение должны быть вне модели; рекомендуемые ограничители: абсолютный кап на заявку, дневной лимит убытка 2%, ворота для бумаги, которой агент не торговал, и для заявок больше 2× среднего размера.
- Цитата: «Credentials, permissions, sizing, and final authorization should remain outside the model.» (TradersPost) / «an absolute notional cap (say, $2,000 per order on a $10,000 account)» (Obside)
- Источник: TradersPost, https://blog.traderspost.io/article/ai-agents-agentic-trading-traderspost, 09.10.2026; Obside, https://obside.com/trading-ai-agents/ai-trading-guardrails, 18.07.2026
- Тип: СМИ (вендоры)
- Уверенность: 0.6
- Для идеи: подтверждает принцип «код задаёт пол» и даёт готовый словарь правил; оба вендора встраивают проверки в свою платформу исполнения, а не продают слой поверх чужого брокера.

### E-48
- Утверждение: Аннотации MCP (readOnlyHint, destructiveHint) это подсказки для UX, не защита: сервер может соврать, протокол этого не проверяет; реальная проверка должна быть у хоста и в инфраструктуре.
- Цитата: «Clients should never make tool use decisions based on ToolAnnotations received from untrusted servers.» (цитата спецификации в статье)
- Источник: DEV Community, https://dev.to/gyorgy/mcp-annotations-are-a-ux-layer-not-a-security-layer-mdh, май 2026
- Тип: форум
- Уверенность: 0.7
- Для идеи: подтверждает. Нельзя доверять «destructiveHint» от брокерского сервера, классификацию зон задаёт наш код.

### E-49
- Утверждение: Контраргумент «брокер построит сам» подтверждён дважды за полгода: Robinhood (май, сентябрь 2026) и IBKR (октябрь 2026) добавили изоляцию, переключатели, партиции и допуск по истории силами платформы, без третьих сторон.
- Цитата: IBKR: агент «subject to account restrictions and safeguards designed to help manage risk» (пресс-релиз 21.10.2026).
- Источник: Yahoo Finance / Business Wire 21.10.2026; Finder 27.10.2026
- Тип: первоисточник + СМИ
- Уверенность: 0.85
- Для идеи: разрушает. Два крупнейших брокера с агентами решают это у себя; у Т-Банка та же возможность и тот же стимул (дисклеймер не вечен).

### E-50
- Утверждение: На 02.11.2026 ни у одного из семи американских брокеров с MCP нет детектора инъекций на пути данных, сверки мандата с историей владельца и теневого прогона агента; «испытание» есть только у IBKR как счётчик одобренных сделок.
- Цитата: (сводная таблица StockBrokers.com: у всех семи колонки сводятся к «подтверждение: да/нет/переключатель», «лимиты: есть/нет», «read-only: есть/нет»)
- Источник: StockBrokers.com, 02.11.2026, плюс E-03, E-07, E-19, E-21
- Тип: СМИ (обзор) + синтез
- Уверенность: 0.7
- Для идеи: подтверждает. Полка «жизненный цикл доверенности» пуста у брокеров и у сторонних шлюзов.

---

## Сводная таблица

| Продукт / стандарт | Кто строит | Лимиты | Срок / область мандата | Подтверждение | Детектор инъекций | Испытательный срок | Журнал | Дата |
|---|---|---|---|---|---|---|---|---|
| Robinhood Agentic Trading (MCP) | брокер | нет капов на заявку/день, нет белого списка; изоляция суммой на агентском счёте | счёт; без срока | переключатель, для MCP выкл. по умолчанию, «раскатывается» | нет | нет | лента действий, пуши | 27.05.2026, обновл. 29.09.2026 |
| Robinhood Agents + Loops (в приложении) | брокер + OpenAI/Anthropic | «лимит на объём за раз» (по СМИ) | правила Loop; без срока | вкл. по умолчанию, Loops без подтверждения | нет | нет | лента | 29.09.2026, Loops «скоро» |
| IBKR Autonomous Trading / AI Partition | брокер | партиция = переведённый кэш; фикс. запреты (маржа и др.); замедленная подача | партиция; без срока | нет (после допуска); до допуска Review & Approve | нет | **да, частично**: 10 одобренных сделок ≥$100 за 2 недели | уведомления; аудит и споры не описаны | 21.10.2026 |
| Public.com Agentic Brokerage | брокер | нет | стратегия; отдельный счёт опц. | нет («will not wait») | нет | нет | н/д | до 02.11.2026 |
| Webull MCP | брокер | кап суммы и акций в заявке ($10k / 1 000 по умолч.), белый список, read-only | ключ; без срока | хостовый: да; локальный: рекомендовано | нет | нет | н/д | до 02.11.2026 |
| tastytrade MCP | брокер (self-hosted) | кап покуп. способности $50k, read-only флаг | без срока | токен dry-run 60 с (агент проходит сам) | нет | нет | н/д | до 02.11.2026 |
| TradeStation / Moomoo | брокер | нет | без срока | принудительно / опц. переключатель | нет | нет | н/д | до 02.11.2026 |
| Alpaca MCP | брокер | только группы инструментов (TOOLSETS) | ключ | нет | нет | нет (paper по умолч.) | нет | 2026 |
| T-Invest MCP | брокер | нет | токен на счёт, 3 уровня; без срока | нет («предусмотреть в продукте») | нет | нет | нет | 16.10.2026, 03.11.2026 |
| Hyperliquid API wallets | биржа | нет (только «не выводить») | есть срок жизни ключа | нет | нет | нет | нет | docs 2026 |
| Coinbase Agentic Wallets | платформа | кап на сессию и транзакцию, KYT | сессия | нет на транзакцию | нет | нет | CDP-портал | 13.02.2026 |
| Privy agent wallets | платформа (Stripe) | кап на tx и за окно; списки токенов/сетей/адресов | сессия ≤30 дней | одноразовое одобрение | нет | нет | не описан | 2026 |
| Turnkey | платформа | условия на сумму/адрес, default-deny | по политике | нет | нет | нет | «мониторинг активности» | 2026 |
| PolicyLayer | третья сторона | кап на заявку, белый список, рейт-лимит | на инструмент | воркфлоу одобрения выше порога | нет (только правила) | нет | аудит 90 дней, экспорт | 19.06.2026; бесплатно |
| Lasso MCP Gateway | третья сторона | нет | нет | нет | **да**, общий, через платный API | нет | логи запросов | 16.04.2025, MIT |
| TrueFoundry / Kong (корп. шлюзы) | третья сторона | ACL на инструменты | time-boxed grant на запрос/сервер/инструмент | TrueFoundry: hold + approver; Kong: нет нативно | нет | нет | да | 08–10.2026 |
| Entra Agent ID / Okta for AI Agents | платформа IAM | скоупы токенов | срок токена | нет | нет | нет | да | 04–08.2026 |
| Google AP2 | стандарт (Google + 60 партнёров, FIDO) | лимит цены, бюджет, инструменты | срок/условия в Intent/Checkout Mandate | подпись Cart/Checkout Mandate (человек или агент по условиям) | нет | нет | «non-repudiable audit trail» | 16.09.2025, v0.2 |
| Mastercard Agent Pay (MDES) | сеть + эмитент | пожизненный, на tx, день/неделя/месяц, мерчанты, MCC, гео | одноразовый с датой истечения | аутентификация держателя при создании правил | нет | нет | сеть | 29.04.2025, правила 07.2026 |
| Stripe Issuing for agents / Link | платформа | per_authorization, за период, MCC, одноразовые карты | карта/сессия | Link: каждый запрос человеком; лимиты «в планах» | нет | нет | полная видимость транзакций | 29.04.2026; превью |
| OpenAI ACP | стандарт (OpenAI + Stripe) | токен на мерчанта и сумму корзины | корзина | в чекауте | нет | нет | н/д | 29.09.2025 |
| MCP spec | стандарт | «серверы MUST рейт-лимитить» | нет | «SHOULD быть человек, способный отклонить» | нет (аннотации недоверенные) | нет | «клиенты SHOULD логировать» | 18.06.2025 |
| OWASP Agentic Top 10 / ACS | стандарт | least agency | «капать срок делегирования» | одобрение рискованных инструментов | ASI01 как риск, не механизм | нет | трассировка (OTel/OCSF) | 09.12.2025; 01.09.2026 |
| Progent / CaMeL / Conseca | исследования | правила по именам и аргументам | политика под задачу | расширение политики через человека (Progent) | CaMeL по построению; Progent снижает ASR до 0–1% | нет | нет | 2025–05.2026 |

---

## Ответ на вопрос «есть ли у кого-то испытательный срок агента и детектор инъекций на пути данных»

- **Испытательный срок у брокера:** есть одна продакшн-версия, IBKR Autonomous Trading (21.10.2026): агент получает право торговать без подтверждения только после того, как клиент одобрил не менее 10 его заявок от $100 за две недели (E-07). Это испытание «парой клиент–агент» по счётчику одобрений, а не теневой прогон с токеном «только чтение», виртуальным портфелем и сравнением зон. Robinhood, Public, Webull, Alpaca, Т-Банк: ничего. Shadow mode существует как корпоративная практика (E-43), не как брокерский продукт.
- **Детектор инъекций на пути данных:** у брокеров нет ни у кого (E-50). У сторонних шлюзов есть один общий: плагин Lasso через их платный API (E-21), без финансового контекста, без «заражения сессии» и без привязки к мандату. PolicyLayer прямо пишет, что защищает только правилами (канон, E-19). В исследованиях решено сильнее нас (CaMeL по построению, Progent до 0–1% ASR), но это не продукты.
- **Вывод:** связки «мандат словами + сверка с историей + теневой испытательный срок + детектор на пути данных + зоны по риску» ни у кого нет. По отдельности: лимиты и списки (Webull, PolicyLayer, Mastercard), срок и область (Privy, AP2, Mastercard), подтверждение выше порога (PolicyLayer, TrueFoundry), испытание по счётчику (IBKR), общий детектор (Lasso) уже существуют.

---

## Что подтверждает идею (главное)

1. Отрасль сходится к одной модели мандата: лимит + срок + область + подпись + журнал. Платежи формализовали её в стандартах (AP2, Mastercard MDES, Stripe Issuing), кошельки в движках политик (Privy, Turnkey, Coinbase), протокол MCP требует человека с правом отклонить (E-27, E-29, E-30, E-17, E-34). Направление верное, и у брокера в РФ этого нет (E-14).
2. Розничные брокеры с агентами, включая Robinhood с 200 тыс. счетов, пять месяцев живут без лимитов на заявку, списка бумаг и детектора, снимают ответственность дисклеймером и оставляют только переключатель «подтверждать всё/ничего» (E-03, E-05, E-09, E-50). Регулятор США уже называет это риском «выхода за объём полномочий» (E-37).
3. Третьи стороны поверх платформ живут: PolicyLayer бесплатно ставит правила перед IBKR/Robinhood MCP, Lasso продаёт шлюз, корпоративные шлюзы держат вызов до одобрения за 3–4 мс (E-19, E-21, E-23). Инвесторы дали «безопасности агентов» сотни миллионов за 2026 (E-26). Инцидент Grok/Bankr показал, что инъекция через данные плюс тихое расширение прав это реальный сценарий потери денег (E-44).

## Что разрушает идею (главное)

1. «Брокер построит сам» это уже факт, а не риск: Robinhood (май, сентябрь) и IBKR (октябрь 2026) добавили изоляцию, переключатели, партицию и допуск по истории силами платформы; Webull дал капы, белый список и read-only (E-49, E-10). Т-Банку для базового слоя хватит спринта.
2. «Мандат уже стандарт»: слово и структура (intent с лимитом, сроком и условиями, подписанный след) заняты Google AP2 и FIDO, Mastercard правила на токене вплоть до пожизненного капа и MCC (E-27, E-28, E-29). Новизна термина ноль; новизна только в брокерской специфике и жизненном цикле.
3. Академия уже решила «нейросеть пишет правила, расширение только через человека» (Progent с SMT, Conseca, CaMeL) и измерила это на AgentDojo (E-38, E-39, E-40). Жюри с CTO может спросить, чем наш «поиск дыр» отличается от Progent-LLM, кроме языка.

---

## Что искал и не нашёл

- Бюджет поиска сессии кончился после 25 запросов; не искал вовсе: Composio, Arcade.dev, Nango (финансовые действия), 1Password agent vaults, Kraken и Binance agent API limits, Skyfire KYA, x402 статус 2026, Noma/Prompt Security/Cato/Zenity для финансовых действий, тендеры банков, вакансии «agent security» в финтехе, опросы разработчиков про guardrails, контраргумент «approval fatigue, люди отключают подтверждения».
- Robinhood: официальные страницы (support, newsroom, соглашение агентского счёта) не открывал, все факты через Finder, Fortune, CoinDesk, PolicyLayer. Нет первоисточника по «лимиту на объём за раз» (E-06 против E-03).
- IBKR: страница ai-integrations.php и Morningstar отдали 403; порог 10/$100/2 недели только по TradeInformer и StockBrokers.com.
- Public.com и Webull: первоисточники не открывал, только обзор StockBrokers.com.
- Coinbase Agentic Wallets: docs.cdp.coinbase.com 404, coinbase.com 403; только The Paypers.
- Visa Trusted Agent Protocol: первоисточник и механика spending controls не найдены (folio3 отдал индекс блога).
- Mastercard Agent Pay пресс-релиз PDF не распарсился (бинарные потоки); правила взяты из MDES release notes.
- Виталик: первоисточник поста 02.04.2026 не открыт, только пересказ через hoge.gg/Bitcoin.com.
- FIDES (paper) не найден; Okta Agent Gateway июля 2026 и Agent SSO 24.08.2026 только по сводкам поиска, не подтверждены.
- Российские источники: kod.ru, investfuture.ru, finance.mail.ru, securitylab.ru, habr.com отдавали «Socket is closed». Свежих фактов по Сберу, БКС, Финаму, Альфе не добыл; по Т-Банку взял локальные первоисточники (pulse-1.txt, mcp-page.txt, скриншоты токенов).
- Спрос «от пользователей»: поиск по Reddit о Robinhood agentic вернул только старые темы 2020 года; жалоб и фич-реквестов про лимиты/подтверждения не нашёл. Единственная количественная улика спроса: рост агентских счетов Robinhood и раунды стартапов.
- Испытательный срок агента как отдельный продукт (кроме IBKR): не найден нигде.

## Противоречия

1. **Число агентских счетов Robinhood:** 50 тыс. (твит Тенева, июнь), «более 150 тыс.» (Fortune и CoinDesk 29–30.09), «около 200 тыс. и $1,6 млрд» (Finder 27.10). Хронологически совместимо, но у Finder нет первоисточника; в каноне команды стоит «около 200 тыс. (0,7%)», держать как «150–200 тыс. на осень 2026».
2. **Лимиты Robinhood:** Fortune/CoinDesk пишут «лимит на объём за раз», PolicyLayer (июнь) и StockBrokers (ноябрь) пишут «нет капов на заявку и белого списка». Возможно, лимит это сумма на агентском счёте, либо капы появились только у встроенных Robinhood Agents. Не разрешено.
3. **Подтверждение Robinhood по умолчанию:** «включено» (Finder, для агентов в приложении) против «выключено» (StockBrokers, для внешних MCP). Оба верны для разных путей, в текстах команды различать.
4. **Порог IBKR 10/$100/2 недели:** есть у TradeInformer и StockBrokers, нет в пресс-релизе. Уверенность 0.7.
5. **Сумма Grok/Bankr:** $150–174 тыс. (Giskard), $155–180 тыс. (OECD), $175 тыс. (Blockaid), $204 тыс. (MetaMask). Писать «$150–200 тыс.».
6. **Имена мандатов AP2:** Intent/Cart (блог 16.09.2025) против Checkout/Payment (сайт v0.2). В анкете использовать оба, указывая версию.
7. **Дата OWASP Agentic Top 10:** 09.12.2025 (Akto) против «2026 edition» у других; LLM Top 10 2026 вышел 03.08.2026 (CSA).
8. **Цифры Progent:** «41,2% → 2,2%» (сторонний обзор) против 39,9% → 0% / 1,0% в самой статье v3. Цитировать статью.
9. **Okta:** GA 30.04.2026 (AI Magicx) против «Agent SSO GA 24.08.2026» (сводка поиска). Возможно, разные продукты.
10. **Zenity:** $125 млн (aifunding.me) против $130 млн (сводка).
11. **Hyperliquid «нельзя вывести»:** сторонние гайды утверждают, официальная страница про nonces этого не говорит.
