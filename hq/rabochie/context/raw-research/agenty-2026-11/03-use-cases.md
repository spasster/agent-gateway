# 03. Для чего розница реально использует ИИ-агентов и LLM в 2025–2026: исследование, мониторинг, исполнение, частота

Дата: 2026-11-07. Разведчик: угол «сценарии и частота». 31 поиск (WebSearch standard и extended), около 45 загрузок страниц. Бюджет поиска сессии кончился на 31-м запросе, дальше только прямые загрузки.

Вопрос команды: есть ли у розницы агенты, которые реально совершают сделки, и как часто; или ИИ у людей это только «спроси про акцию».

Короткий ответ: и то и другое. Исполнение есть и растёт (Robinhood около 200 тыс. агентских счетов и 1,6 млрд $ оборота за 5 месяцев, Public и IBKR запустили автономное исполнение, самодельные агенты на Claude Code и OpenClaw торгуют по расписанию), но массовый сценарий по-прежнему исследование: 62% инвесторов спрашивают ИИ про бумаги, 4,5% пользуются автоматической торговлей, Тенев сам говорит, что многие используют агентские счета «как образовательный инструмент». Типичная частота у розничного агента с исполнением: от «пара сделок в месяц» до «несколько сканов в день». Десятки торговых решений в день встречаются только у самодельных крипто-агентов и в экспериментах (Alpha Arena, тесты на бумажных счетах).

---

## Улики

### E-01
- Утверждение: К концу сентября 2026 более 150 тыс. клиентов Robinhood открыли агентские торговые счета, а агенты обращаются к инструментам брокера почти 30 млн раз в день.
- Цитата: «over 150,000 customers have opened agentic trading accounts» … агенты используют инструменты Robinhood «almost 30 million times a day».
- Источник: Robinhood Newsroom, HOOD Summit 2026, https://robinhood.com/newsroom/hood-summit-2026/, 29.09.2026
- Тип: первоисточник
- Уверенность: 0.9
- Для идеи: подтверждает. Агенты с доступом к счёту массовые, объём вызовов инструментов огромный; но 30 млн это вызовы (чтение котировок, портфеля), а не заявки.

### E-02
- Утверждение: По итогам 3 кв. 2026 около 200 тыс. клиентов открыли агентские счета, в них более 250 млн $ и 1,6 млрд $ накопленного номинального оборота.
- Цитата: «200,000 customers have opened accounts, resulting in over $1.6 billion in notional trading volume» … «customers have over 250 million in Agentic accounts».
- Источник: Robinhood Q3 2026 Earnings Call Transcript (The Motley Fool), https://www.fool.com/earnings/call-transcripts/2026/10/28/robinhood-hood-q3-2026-earnings-call-transcript/, 28.10.2026
- Тип: первоисточник (стенограмма)
- Уверенность: 0.85
- Для идеи: подтверждает. Исполнение через агентов реально и измеримо. Но средний баланс около 1 250 $ на счёт, оборот около 8 тыс. $ на счёт за 5 месяцев: это не частый трейдинг на большие суммы.

### E-03
- Утверждение: Тенев признаёт, что многие клиенты используют агентские счета как образовательный инструмент, а не для исполнения сделок.
- Цитата: «a lot of our customers are using that as an education tool because these AI agents are really good … just explaining things, not even just placing the trade or fully trading autonomously».
- Источник: Robinhood Q3 2026 Earnings Call Transcript (The Motley Fool), https://www.fool.com/earnings/call-transcripts/2026/10/28/robinhood-hood-q3-2026-earnings-call-transcript/, 28.10.2026
- Тип: первоисточник
- Уверенность: 0.85
- Для идеи: разрушает. Глава крупнейшей площадки агентской торговли говорит, что заметная часть использования это «объясни», а не «торгуй».

### E-04
- Утверждение: В Robinhood Agents подтверждение каждой сделки включено по умолчанию, но его можно выключить, а Loops (стоячие инструкции) торгуют без подтверждения каждой транзакции.
- Цитата: «With approvals on, your agent cannot place an order until you approve it» … Loops «may place, modify, or cancel trades in your account automatically, without prompting you for approval on each transaction».
- Источник: Robinhood Newsroom, HOOD Summit 2026, https://robinhood.com/newsroom/hood-summit-2026/, 29.09.2026; CoinDesk, https://www.coindesk.com/markets/2026/09/30/robinhood-is-giving-customers-an-ai-agent-that-trades-for-them-plus-10x-crypto-bets, 30.09.2026
- Тип: первоисточник + СМИ
- Уверенность: 0.9
- Для идеи: подтверждает. Брокер сам проектирует путь «сначала подтверждай, потом выключи»: сценарий «частый агент без подтверждения» заложен в продукт.

### E-05
- Утверждение: Robinhood не раскрывает, сколько клиентов выключили подтверждение, и не измерял результаты агентских счетов против обычных.
- Цитата: «Robinhood did not say how many customers have turned off approval and let agents trade without confirmation» (пересказ 24/7 Wall St.); «hasn't yet measured or compared the investment outcomes of customers using agentic accounts» (Yahoo Finance).
- Источник: 24/7 Wall St., https://247wallst.com/investing/2026/10/28/200000-robinhood-customers-now-let-ai-trade-for-them/, 28.10.2026; Yahoo Finance, https://finance.yahoo.com/markets/stocks/article/robinhood-is-rolling-out-agentic-ai-trading-accounts-for-the-masses-230517174.html, 30.09.2026
- Тип: СМИ
- Уверенность: 0.8
- Для идеи: нейтрально. Главная цифра (доля автономных агентов) не опубликована никем.

### E-06
- Утверждение: Для внешних агентов, подключённых через MCP, переключатель подтверждения в Robinhood выключен по умолчанию, и нет ни лимита на заявку, ни белого списка бумаг на стороне брокера.
- Цитата: «off by default for external agents connected through MCP» … «There is still no broker-enforced order cap or symbol whitelist».
- Источник: StockBrokers.com, Best Brokers for Agentic Trading, https://www.stockbrokers.com/guides/ai-agent-brokers, обновлено 02.11.2026
- Тип: исследование (обзор брокеров)
- Уверенность: 0.7 (противоречит странице поддержки Robinhood, см. «Противоречия»)
- Для идеи: подтверждает. Именно та дыра, которую закрывает слой доверенности: внешний агент торгует без подтверждения и без лимитов.

### E-07
- Утверждение: Webull с 29.09.2026 держит каждую заявку из хостинг-MCP до подтверждения в приложении, а локальный сервер ставит лимит 10 000 $ и 1 000 акций на заявку.
- Цитата: «now holds every order until you confirm it in Webull» … «The local server ships with a $10,000 notional limit and a 1,000-share cap already set».
- Источник: StockBrokers.com, https://www.stockbrokers.com/guides/ai-agent-brokers, 02.11.2026
- Тип: исследование
- Уверенность: 0.7
- Для идеи: подтверждает. Лимиты на заявку уже стандарт у конкурентов; наша новизна должна быть выше простого лимита (мандат словами, испытательный срок, детектор).

### E-08
- Утверждение: Public.com (с 31.03.2026) просит одобрить стратегию, а не каждую сделку; после запуска агент исполняет сам и не ждёт подтверждения.
- Цитата: «Nothing goes live until the user reviews and clicks "create agent"» … агент «monitors the relevant market conditions continuously and acts only when the user's defined criteria are met»; пример: «rolls brokerage cash into the highest-yield account on the first of every month».
- Источник: AI News, https://www.ainews.com/p/public-com-launches-ai-investing-agents-bringing-agentic-trading-to-retail-investor, 14.04.2026; StockBrokers.com: «will not wait for your confirmation».
- Тип: СМИ + исследование
- Уверенность: 0.8
- Для идеи: подтверждает. Модель «одобрил правило один раз, дальше агент сам» уже на рынке; но пример частоты «раз в месяц», не десятки в день.

### E-09
- Утверждение: IBKR в стандартной интеграции требует ручной отправки каждой заявки, а автономное исполнение (с 21.10.2026) выдаёт только после испытательного срока: минимум 10 одобренных ИИ-заявок от 100 $ за две недели.
- Цитата: «The agent drafts an instruction and you submit it yourself from an IBKR platform» … «IBKR requires at least 10 AI-drafted trades of $100 or more over two weeks, each one approved by you».
- Источник: StockBrokers.com, https://www.stockbrokers.com/guides/ai-agent-brokers, 02.11.2026; Finance Magnates: «Every order still needs a manual approval», https://www.financemagnates.com/forex/brokers/interactive-brokers-opens-accounts-to-claude-letting-ai-draft-trades-for-client-sign-off/, 01.06.2026
- Тип: исследование + СМИ
- Уверенность: 0.75 (первоисточник IBKR отдал 403)
- Для идеи: подтверждает и одновременно опасно. Испытательный срок агента перед выдачей полномочий уже реализован у IBKR; надо честно сослаться и показать, чем наш карантин (виртуальный портфель, токен только чтение, сверка зон) отличается.

### E-10
- Утверждение: Розничный пользователь, подключивший Claude к агентскому счёту Robinhood с 500 $, получил 8 сделок за три недели, первые три дня агент не торговал вовсе.
- Цитата: «Over three weeks, Claude made eight trades total in the $500 sandbox» … «For the first three days, Claude didn't trade at all».
- Источник: SavingToInvest, https://savingtoinvest.com/i-let-claude-trade-my-robinhood-agentic-account-heres-what-happened/, обновлено 02.11.2026
- Тип: форум / личный блог
- Уверенность: 0.6
- Для идеи: разрушает. Типичный розничный «агент по стратегии» делает пару сделок в неделю, не десятки в день.

### E-11
- Утверждение: В том же тексте собраны жалобы пользователей на отказ Claude выставлять заявки через Robinhood MCP, при этом один пользователь сообщает, что торгует через Claude ежедневно.
- Цитата: Claude «wasn't allowed to execute real trades» … тред Reddit: Claude Code делает анализ и «then refuse the final order-placement call» … другой пользователь: «still placing trades through Claude daily with no issue at all».
- Источник: SavingToInvest, https://savingtoinvest.com/i-let-claude-trade-my-robinhood-agentic-account-heres-what-happened/, 02.11.2026
- Тип: форум (пересказ Reddit)
- Уверенность: 0.5
- Для идеи: нейтрально. Есть ежедневные торговцы через Claude, но единичные; модель сама иногда отказывается, то есть «пол» задают не только правила.

### E-12
- Утверждение: Туториал по автономному агенту на Robinhood MCP предлагает сканы шесть раз в торговый день и прямо советует отключить подтверждение каждой сделки.
- Цитата: «create scan agents that fire at key windows: pre-market, market open, mid-morning, midday, power hour, and close» … «If Claude checks with you before every order, you've built a chatbot».
- Источник: HackerNoon, How to Build an Autonomous AI Trading Agent on Robinhood, https://hackernoon.com/how-to-build-an-autonomous-ai-trading-agent-on-robinhood, 24.09.2026
- Тип: СМИ / туториал
- Уверенность: 0.75
- Для идеи: подтверждает. Пример нашего «частого агента» существует как рецепт: 6 сканов в день, явный грант автономии, правила в файле, который Claude читает при старте (место для инъекции).

### E-13
- Утверждение: Туториал MindStudio строит агента на Claude Code Routines и Alpaca, который каждый торговый день в 9:45 исследует, в 10:00 выставляет заявки без участия человека, по умолчанию на бумажном счёте.
- Цитата: «Every market day at 9:45 AM ET: Run the research routine» … «Every market day at 10:00 AM ET: Evaluate research and place trades» … «without manual intervention» … «This is a paper trading setup by default».
- Источник: MindStudio, https://www.mindstudio.ai/blog/build-ai-trading-agent-claude-code-alpaca, 18.04.2026
- Тип: СМИ / туториал
- Уверенность: 0.8
- Для идеи: подтверждает. Ежедневный автономный агент на расписании с правилами в CLAUDE.md («не больше 5% в позицию», «только лимитные заявки») это ровно мандат словами, который сейчас никто не проверяет кодом.

### E-14
- Утверждение: Реальный счёт на 50 тыс. $ «под управлением Claude» (@theaiportfolios) на деле ведёт человек: Claude делает исследование, оператор выбирает сделки, пересмотр около 15 позиций дважды в неделю.
- Цитата: «every pick inside those rails is mine» … «size limits, a turnover ceiling, a required written thesis that can be proven wrong».
- Источник: explainx.ai, https://explainx.ai/blog/claude-portfolio-autopilot-ai-trading-experiment-august-2026, август 2026 (пост X от 04.08.2026)
- Тип: СМИ (пересказ X)
- Уверенность: 0.55
- Для идеи: разрушает. Самый громкий «портфель Claude» это исследование плюс человек на кнопке, частота пара раз в неделю.

### E-15
- Утверждение: Опрошенный CNBC розничный инвестор, экспериментирующий с агентской торговлей с марта 2026, настаивает, что на исполнении человек должен оставаться в петле.
- Цитата: «They have to provide some ground truth, and they have to make sure that for the execution, the human is in the loop».
- Источник: CNBC Make It, https://www.cnbc.com/make-it/2026/11/05/ai-agentic-trading-investing.html, 05.11.2026
- Тип: СМИ
- Уверенность: 0.8
- Для идеи: разрушает частично. Даже ранние пользователи хотят подтверждать; с другой стороны, это аргумент за «правила кодом вместо кнопки».

### E-16
- Утверждение: Опрос 938 розничных инвесторов США (март 2026): 62% используют ИИ, из них 62,4% для исследования бумаг, 34,4% для торговых идей, 21,7% для решений по портфелю и лишь 4,5% пользуются автоматическими торговыми алгоритмами; 43,7% ни разу не действовали по идее ИИ.
- Цитата: «62% are already using AI tools to help inform their investment decisions» … «4.5% using automated trading algorithms» … 43.7% «have never acted on one».
- Источник: Investing.com, How Retail Investors Are Using AI in 2026, https://www.investing.com/blog/how-retail-investors-are-using-ai-in-2026-339, опрос 3–10.03.2026
- Тип: опрос
- Уверенность: 0.75 (выборка из базы Investing.com, самоотчёт)
- Для идеи: разрушает. Массовый сценарий это «спроси про акцию»; исполнение у единиц процентов.

### E-17
- Утверждение: Глобальный опрос EY (апрель 2026): 49% использовали ИИ для сбережений или инвестиций за полгода, 11% позволяют ИИ управлять финансами почти без участия человека.
- Цитата: «49% of respondents used AI within the past six months to help with saving or investing» … «11% of consumers globally say they let AI manage their finances with little or no human input».
- Источник: InvestmentNews, https://www.investmentnews.com/transformation/half-of-investors-now-turning-to-ai-for-financial-decisions-as-autonomy-accelerates-study-finds/266315, 26.04.2026
- Тип: опрос (пересказ СМИ, методика не раскрыта)
- Уверенность: 0.6
- Для идеи: подтверждает. Десятая часть уже готова к автономии; это целевая аудитория слоя доверенности.

### E-18
- Утверждение: По Anthropic Economic Index (срез май 2026) тема «покупки и инвестиции» занимает 2,57% разговоров с Claude в США, инвестиционное исследование 1,20%; это разговоры, а не действия.
- Цитата: «Buying and investing (US): 2.57% … the largest single money topic in the US» … «Investment research (US): 1.20%, which … is larger than all trading, tax, and accounting topics combined».
- Источник: StablecoinInsider, How LLMs are Being Used for Finance (пересказ Anthropic Economic Index, срез опубликован 24.06.2026), https://stablecoininsider.org/how-llms-are-being-used-for-finance/, июль 2026
- Тип: исследование (вторичное; первоисточник anthropic.com/economic-index не загрузился)
- Уверенность: 0.55
- Для идеи: разрушает. В чате про финансы доминирует исследование, а не торговля.

### E-19
- Утверждение: Пользователи Claude Code одобряют 93% запросов разрешений, то есть ручное подтверждение превращается в штамп; Anthropic ввела «auto mode» с классификатором вместо кнопки.
- Цитата: «in practice users accept 93% of them anyway» … «The 17% false-negative rate on real overeager actions is the honest number».
- Источник: Anthropic Engineering, How we designed Claude Code auto mode, https://www.anthropic.com/engineering/claude-code-auto-mode, 25.03.2026
- Тип: первоисточник
- Уверенность: 0.85
- Для идеи: подтверждает. Прямой аналог для сделок: «подтверждай каждую» не работает, нужен код-судья с явными правилами. Это ядро нашей жёлтой зоны.

### E-20
- Утверждение: Исследование «Oversight Has a Capacity» (июнь 2026) показывает, что избыток ручных подтверждений снижает безопасность, а атакующий может «затопить» уставшего проверяющего.
- Цитата: «more human oversight can make a system less safe» … «human attention is finite, and the guard's escalation policy spends it» … «a flooding attack that slips a malicious action past a fatigued reviewer».
- Источник: arXiv 2606.08919, Emre Turan, https://arxiv.org/abs/2606.08919, 08.06.2026
- Тип: исследование
- Уверенность: 0.8
- Для идеи: подтверждает. Обоснование принципа «код задаёт пол, человек подтверждает только жёлтую зону, а не всё подряд».

### E-21
- Утверждение: Обзор «AI Agents in Financial Markets» считает самым вероятным равновесием ограниченную автономию: агенты как контролируемые помощники и «модули исполнения с ограничениями».
- Цитата: «the most plausible equilibrium is bounded autonomy» … агенты как «supervised co-pilots, monitoring systems, and constrained execution modules».
- Источник: arXiv 2603.13942, Hui Gong, https://arxiv.org/abs/2603.13942, 14.03.2026 (v3 22.04.2026)
- Тип: исследование
- Уверенность: 0.7
- Для идеи: подтверждает концепцию «исполнитель с ограничениями», нейтрально по частоте.

### E-22
- Утверждение: По WealthStack (апрель 2026) только 16% управляющих капиталом внедрили агентов в прод, а автономному исполнению заранее одобренных действий доверяют 5%.
- Цитата: «only 16% of wealth managers had deployed AI agents in production» … «just 5% trusted agents to autonomously execute pre-approved actions».
- Источник: ScienceSoft, Q2 2026 Investment AI Trends (со ссылкой на WealthStack), https://www.scnsoft.com/investment/investment-ai-trends/q2-2026, обновлено 02.08.2026
- Тип: опрос (вторичный)
- Уверенность: 0.5
- Для идеи: разрушает. Даже профессионалы не доверяют агентам исполнение; у розницы доверия не больше.

### E-23
- Утверждение: FINRA в январе 2026 фиксирует, что часть фирм экспериментирует с агентами, которые «генерируют стратегии и исполняют заявки» с разной степенью надзора, и называет риск «действий за пределами полномочий пользователя».
- Цитата: агенты, которые «generate trading strategies and execute orders» … «with varying levels of human oversight» … «AI agents may operate with levels of autonomy and opacity that do not fit existing control frameworks».
- Источник: InvestmentNews, FINRA flags rise of agentic AI, https://www.investmentnews.com/regulation-and-legislation/finra-flags-rise-of-agentic-ai-seeks-member-firms-feedback/264996, 27.01.2026
- Тип: СМИ (пересказ поста регулятора)
- Уверенность: 0.75
- Для идеи: подтверждает. Регулятор формулирует именно проблему мандата: «агент вышел за рамки того, что ему поручили».

### E-24
- Утверждение: В Alpha Arena (nof1, 18.10–04.11.2025) шесть LLM с 10 тыс. $ каждая принимали решения каждые 2–3 минуты на Hyperliquid; самая активная модель сделала порядка 238 сделок за 17 дней (около 13 в день), самая пассивная 43; большинство в убытке.
- Цитата: «Each inference cycle (≈2‑3 minutes) supplied the model with a system prompt and the latest market/account state» … «Gemini 2.5 Pro was the most active, Grok 4 the least».
- Источник: BestHub, Can LLMs Trade Crypto Profitably, https://www.besthub.dev/articles/can-llms-trade-crypto-profitably-inside-the-alpha-arena-competition-ace3b75ceaa5, 04.11.2025; счётчики сделок (Qwen 43, Gemini 238) из вторичного пересказа, см. «Противоречия»
- Тип: исследование / эксперимент
- Уверенность: 0.6
- Для идеи: подтверждает существование частых LLM-агентов (десятки решений в день), но это эксперимент на деривативах крипты, не розничный клиент.

### E-25
- Утверждение: Тест пяти агентских платформ на бумажных счетах по 100 тыс. $ (29.09–16.10.2026) дал 347 сделок за 13 торговых дней (Grok 112, DeepSeek 89, ChatGPT 58, Gemini 47, Claude 41) и 0,6–2,9 ошибок исполнения на 100 заявок.
- Цитата: «We connected five AI platforms to simulated brokerage accounts» … ошибки исполнения «such as buying the wrong ticker or the wrong number of shares».
- Источник: FirstPageSage, Which AI Is Best for Agentic Trading, https://firstpagesage.com/seo-blog/which-ai-is-best-for-agentic-trading, 05.11.2026
- Тип: исследование (SEO-блог, методика слабая)
- Уверенность: 0.45
- Для идеи: подтверждает. По одинаковой инструкции агенты торгуют по 3–9 раз в день и ошибаются в тикере или количестве: это ровно то, что должна ловить красная зона кодом.

### E-26
- Утверждение: В феврале 2026 на ClawHub (маркет скиллов OpenClaw) нашли 386 вредоносных скиллов, замаскированных под автоматизацию крипто-трейдинга.
- Цитата: «McCarty found 386 malicious skills published on ClawHub» … они «masquerade as cryptocurrency trading automation tools».
- Источник: Infosecurity Magazine, https://www.infosecurity-magazine.com/news/malicious-crypto-trading-skills/, 03.02.2026
- Тип: СМИ (первичный отчёт Paul McCarty, OpenSourceMalware)
- Уверенность: 0.85
- Для идеи: подтверждает. Спрос на «торговые скиллы» для автономных агентов у розницы такой, что под него маскируют малварь; агент, читающий чужие скиллы и описания стратегий, это канал инъекции.

### E-27
- Утверждение: На ClawHub 311+ скиллов в категории финансов; торговый бот BankrBot исполняет «DCA 100 $ в ETH каждую неделю» без подтверждения и без встроенного лимита размера сделки.
- Цитата: «311 or more in the finance and investing category» … пример «DCA $100 into ETH every week» … BankrBot «no built-in maximum trade size limit».
- Источник: AurPay, OpenClaw AI Trading Skills: The Complete 2026 Guide, https://aurpay.net/aurspace/openclaw-ai-trading-skills-complete-guide-2026/, 07.03.2026
- Тип: СМИ / вендорский блог
- Уверенность: 0.5
- Для идеи: подтверждает. Реальный розничный сценарий «регулярные покупки по правилу без подтверждения» уже живёт в крипте и без лимитов.

### E-28
- Утверждение: На EliteTrader OpenClaw описывают как агента, который по cron создаёт, исполняет и адаптирует крипто-стратегии на Hyperliquid, стоимостью около 500 $ в месяц на Claude API.
- Цитата: «create, execute, and adapt crypto trading strategies automatically» … «OpenClaw can schedule strategies to run periodically using cron jobs» … «approx. $500/month in the presenter's case».
- Источник: EliteTrader, https://www.elitetrader.com/et/threads/using-openclaw-to-create-and-execute-crypto-trading-strategies.388638/, 05.02.2026
- Тип: форум (пересказ видео)
- Уверенность: 0.45
- Для идеи: подтверждает существование автономных частых агентов у энтузиастов; 500 $/мес на токены говорит, что это ниша, а не масса.

### E-29
- Утверждение: Т-Инвестиции в релизе сентября 2026 заявляют, что агент не может выполнять операции без подтверждения и участия человека, а разрешённые действия включают стоп-лоссы, заявки, учёт налогов и автоматические сценарии.
- Цитата: «агент не может выполнять операции без подтверждения человека и его участия» … «выставление стоп-лоссов и торговых заявок, учет налогов, исполнение автоматических торговых сценариев» … «принятие финальных решений о сделках остается за человеком».
- Источник: Finance Magnates (рус.), Брокер Т-Банка подключил счета клиентов к ИИ-помощникам, https://rus.financemagnates.com/broker-t-banka-podklyuchil-scheta-klientov-k-ii-pomoshhnikam/, 11.09.2026
- Тип: СМИ
- Уверенность: 0.7
- Для идеи: нейтрально. Банк декларирует «человек подтверждает», но техническая реальность MCP иная (см. E-30): подтверждение должен обеспечивать продукт поверх MCP, то есть мы.

### E-30
- Утверждение: Обзор T-Invest MCP отмечает, что модель сама может получить портфель, посмотреть стакан, выставить или отменить заявку, а подтверждение встречается только в самодельном примере (n8n-ребалансировка шлёт запрос в Telegram перед сделкой).
- Цитата: «модель может сама получить состояние портфеля, посмотреть стакан, выставить или отменить заявку» … «выбирается уровень доступа: только чтение, торговля или переводы».
- Источник: Dzen.guru, Что такое ИИ-агент на практике, https://dzen.guru/news/chto-takoe-ii-agent-na-praktike-t-investitsii-dali-modelyam-pryamoy-dostup-k-sch, 28.09.2026
- Тип: СМИ
- Уверенность: 0.6
- Для идеи: подтверждает. Токен «торговля» даёт агенту право выставлять заявки без промежуточного слоя; подтверждение люди лепят сами в Telegram.

### E-31
- Утверждение: Alpaca заявляет MCP как «слова в действие», но просит проверять каждую заявку до отправки и предупреждает о реальных потерях от непреднамеренных заявок; бумажный режим по умолчанию.
- Цитата: «See every prompt, parameter, and order payload before anything goes to market» … «Ensure you review any AI-generated order before confirming, as unintended orders can result in real financial loss» … «The MCP Server runs with ALPACA_PAPER_TRADE=true by default».
- Источник: Alpaca, https://alpaca.markets/agentic и https://docs.alpaca.markets/us/docs/trading-api-mcp и https://alpaca.markets/learn/mcp-trading-with-claude-alpaca-google-sheets (обновлено 04.06.2026)
- Тип: первоисточник
- Уверенность: 0.85
- Для идеи: нейтрально. Инфраструктурный брокер перекладывает проверку заявок на пользователя; долю заявок от агентов Alpaca не публикует.

### E-32
- Утверждение: Chainalysis: к 3 кв. 2026 протокол x402 на Base провёл более 138 млн агентских платежей, но 87% из них меньше 10 центов, то есть агенты платят за данные и API, а не торгуют.
- Цитата: «from about 1,500 in mid-2025 to more than 138 million by the third quarter of 2026» … «More than 87% of those payments were for less than 10 cents».
- Источник: AI Weekly (пересказ Fortune от 14.10.2026 и отчёта Chainalysis), https://aiweekly.co/alerts/chainalysis-base-x402-agentic-payments-hit-138m-in-q3-with-87-under-10-cents, 15.10.2026
- Тип: исследование (вторичное)
- Уверенность: 0.65
- Для идеи: разрушает частично. Громкие «миллионы агентских транзакций» Coinbase это микроплатежи, а не инвестиционные сделки; переносить их на розничный трейдинг нельзя.

### E-33
- Утверждение: Рост агентских счетов Robinhood: почти 100 тыс. и 100 млн $ к концу июля, 150 тыс. к концу сентября, 200 тыс. к концу октября 2026; среди активных пользователей 37% называют ИИ-платформы главным инструментом управления финансами.
- Цитата: «Nearly 100,000 agentic accounts by late July, with more than $100 million in assets» … «Among power users, 37% use AI platforms as their main tool for managing finances».
- Источник: PYMNTS, Robinhood Lets AI Agents Trade Without Customer Sign-Off, https://www.pymnts.com/news/investment-tracker/2026/robinhood-lets-ai-agents-trade-without-customer-sign-off/, 01.10.2026
- Тип: СМИ
- Уверенность: 0.7
- Для идеи: подтверждает. Кривая ускоряется (Тенев: «accelerating curve»), это около 0,7% от 28,6 млн клиентов за 5 месяцев.

### E-34
- Утверждение: Глава Webull формулирует продукт как «ко-пилот», где после анализа «человек подтверждает»; VP Robinhood ожидает, что мало кто положит в агентский счёт большую долю капитала.
- Цитата: Denier: «Then the human confirms» … «closer to an adaptive trading co-pilot than an app full of tools»; Fatehpuria: «very few people are going to go and put a large portion of their net worth in their agentic account».
- Источник: InvestmentNews, https://www.investmentnews.com/transformation/ai-powering-diy-investing-webull-ceo-anthony-denier-on-the-rise-of-the-trading-co-pilot/264884, 20.01.2026; Yahoo Finance, https://finance.yahoo.com/markets/stocks/article/robinhood-is-rolling-out-agentic-ai-trading-accounts-for-the-masses-230517174.html, 30.09.2026
- Тип: СМИ
- Уверенность: 0.8
- Для идеи: разрушает частично. Сами брокеры видят агента как помощника с маленьким субсчётом; это аргумент за «малую доверенность» для сберегателя.

### E-35
- Утверждение: Опрос Yahoo Finance/Ipsos (июнь 2023, 1 276 взрослых США): 20% инвесторов пользовались ИИ-чатботом, 63% американцев не доверяют ИИ советы по финансам.
- Цитата: «One in five investors report using AI chatbot in the past year» … 63% «do not trust AI to advise them on their finances».
- Источник: Ipsos, https://www.ipsos.com/en-us/one-five-investors-report-using-ai-chatbot-past-year, июнь 2023
- Тип: опрос
- Уверенность: 0.8 (данные устарели, нужны как базовая линия)
- Для идеи: нейтрально. База 2023: 20% пробовали; к 2026 (E-16, E-17) 50–62%. Рост в 3 раза за три года, но на уровне «спросить», не «поручить».

---

## Оценка частоты, которую можно вывести из цифр (расчёт мой, не источник)

- Robinhood: 1,6 млрд $ номинала за ~150 дней (27.05–27.10.2026) это около 10,7 млн $ в день на все 200 тыс. счетов. При средней заявке 500–1 000 $ это 10–20 тыс. заявок в день, то есть 0,05–0,1 заявки на счёт в день, или одна сделка в 10–20 дней на средний счёт. Даже если активна десятая часть счетов, выходит около одной сделки в 1–2 дня на активный счёт. 30 млн вызовов инструментов в день при этом означают, что 99%+ вызовов это чтение (котировки, портфель, новости).
- Самодельные агенты на расписании (E-12, E-13): 2–6 запусков в день, сделок обычно меньше, чем запусков.
- Эксперименты с LLM на деривативах (E-24, E-25): 3–13 сделок в день на модель, при цикле решений каждые 2–3 минуты, то есть «десятки решений в день, единицы сделок».
- Вывод: «агент с десятками торговых решений в день» реален как класс (сканы по расписанию, крипто-cron, Loops), но у розничного клиента на фондовом рынке сегодня это верхние проценты. Массовая частота: от одной сделки в неделю до одной в месяц, плюс регулярные правила вроде «перелить кэш в фонд первого числа».

---

## Что искал и не нашёл

1. Доля агентских счетов Robinhood, где подтверждение выключено. Не публикуется (E-05). Первоисточник Exhibit 99.1 на investors.robinhood.com не загружал.
2. Доля заявок от ИИ-агентов у Alpaca, Webull, Public, IBKR. Никто не раскрывает; Alpaca даёт только «600k+ daily orders» для всей платформы.
3. Статистика Coinbase Agentic Wallets (сколько кошельков, сколько транзакций именно у агентских кошельков). Есть только x402 (микроплатежи). Цифра «69 000 агентов» из вторичных источников не подтвердилась, другая вторичная цифра «480 000 агентов» тоже без первоисточника.
4. Первоисточник Anthropic Economic Index с долей финансовых тем: страница anthropic.com не загрузилась, использован вторичный пересказ (E-18). В отчёте OpenAI «How people use ChatGPT» (NBER, сентябрь 2025) доля финансов в результатах поиска не всплыла.
5. Треды Reddit (r/algotrading, r/ClaudeAI, r/wallstreetbets, r/options, r/Bogleheads, r/CryptoCurrency) напрямую: поисковик отдавал только пересказы (E-11) и листинги MCP-серверов. Hacker News тред про Robinhood MCP не нашёлся.
6. X/Twitter истории «мой агент за неделю» и YouTube «I let Claude trade my account»: бюджет поиска кончился до этих запросов.
7. Русский опыт: статья на Хабре от Т-Банка (habr.com/ru/companies/tbank/articles/1086714/, Telegram-ассистент и торговый робот на MCP), пост в Пульсе MoneySupply от 22.08.2026, тред smart-lab 1369048 и пересказ «Ведомостей» на smart-lab 1349862 не загрузились (socket closed, четыре попытки). В поисковой выдаче мелькал пользователь Пульса с результатом «+2,23% за месяц, пара небольших сделок ВТБ и МТС-Банк», но страницу открыть не удалось, в улики не включено.
8. Первоисточник IBKR (пресс-релиз 28.07.2026 и про Autonomous Trading 21.10.2026) отдаёт 403; взято из Finance Magnates и StockBrokers.com.
9. Истории «включил подтверждение каждой сделки и потом выключил от усталости» в трейдинге. Напрямую нет; есть только аналог из Claude Code (E-19, E-20) и рецепт «если Claude спрашивает перед каждой заявкой, вы построили чатбот» (E-12).
10. Данные по n8n/ElizaOS/Hermes/Cursor как торговым агентам у розницы: только шаблоны и туториалы без цифр использования.
11. Опросы «готовы ли вы дать ИИ исполнять сделки» (процент согласных): ближайшее это EY 11% «управляют финансами почти без участия человека» (E-17) и WealthStack 5% у профессионалов (E-22).
12. Robinhood Loops: на 07.11.2026 на странице поддержки не упоминаются, статус «coming soon» с 29.09; запустились ли, не проверено.

## Противоречия

1. Подтверждение по умолчанию для внешних MCP-агентов Robinhood. Страница поддержки говорит «Trade approvals are turned on by default» (про встроенных агентов). StockBrokers.com и ещё один обзор утверждают, что для внешних агентов через MCP переключатель по умолчанию выключен. Robinhood этого не опровергал и не подтверждал. Для анкеты формулировать осторожно: «для встроенных агентов подтверждение включено по умолчанию, для внешних агентов по данным обзоров выключено».
2. Счётчики сделок в Alpha Arena. Один вторичный источник: Qwen 43 сделки, Gemini 238 за 17 дней. KuCoin: Qwen 1 418 сделок в «одном раунде», Grok 158. Скорее всего разные сезоны (второй сезон на акциях, декабрь 2025). Использовать только порядок величины «единицы-десятки сделок в день».
3. Доля одобренных запросов Claude Code: 93% в первоисточнике Anthropic (E-19), 97% в нескольких вторичных пересказах. Брать 93%.
4. Цифра «30 млн в день»: Robinhood пишет «use Robinhood's tools», Fortune пересказывает как «transacting». Это вызовы инструментов, не сделки.
5. Т-Инвестиции декларируют «без подтверждения человека агент не может выполнять операции» (E-29), а техобзоры и собственная статья брокера на smart-lab говорят, что MCP сам по себе не заставляет агента спрашивать согласие на каждую сделку (E-30). Это не противоречие по сути, а разница между юридической позицией и техникой: подтверждение живёт в клиенте, а не в MCP. Для нас это и есть пробел.
6. Опросы адоптации: Investing.com 62% (март 2026), SoFi 75% (февраль 2026), EY 49% (глобально), Ipsos 20% (2023). Разные выборки и формулировки; общий тренд одинаковый, абсолютные цифры несопоставимы.
7. Robinhood $250 млн: в стенограмме Fool «over 250 million in Agentic accounts», в выжимке «account balances». 24/7 Wall St. трактует как балансы. Принимаю «балансы».
