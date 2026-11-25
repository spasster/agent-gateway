# 08. Регуляторы, условия брокеров и ответственность за ИИ-агентов, торгующих от имени розницы (2025–2026)

Разведка от 07.11.2026. Угол: что регуляторы и брокеры требуют, разрешают или запрещают для агентов с правом сделки у розничных клиентов; кто отвечает за убытки; нужна ли лицензия слою «доверенности»; могут ли сторонние прокси держать токены клиентов.

Ограничения этой разведки (честно):
- Общий лимит WebSearch сессии кончился после 12 поисков (из плана 25+). Дальше работал только WebFetch по известным URL. Азия (SFC, CSRC, Япония, Корея), BaFin/AMF, NY DFS, юрфирмы (Debevoise/Skadden/Latham по агентам), SIFMA/Better Markets, FINRA-арбитражи, законопроекты РФ об ИИ, Мосбиржа, БКС — **не искались или не нашлись**, см. разделы в конце.
- Все российские хосты (cbr.ru, garant.ru, consultant.ru, naufor.ru, moex.com, developer.tbank.ru, cnews.ru, banki.ru, iz.ru, finance.mail.ru, rambler.ru, techora.ru, www1.ru, d-russia.ru, habr.com, tbank.ru) обрывали соединение («Socket is closed»). Что по ним известно, взято из сводок поиска и локальных копий в `rabochie/context/sources/tbank/`. Список для человека в РФ — в разделе «Не прогрузилось».
- Уверенность 0.9+ только там, где я прочитал первоисточник сам.

Контекст идеи: слой «доверенности» над брокерским MCP: мандат словами, испытательный срок на read-only токене, проверка каждой заявки кодом, подтверждение пограничных сделок человеком, детектор инъекций, журнал «намерение → прочитанные данные → правило → решение».

---

## A. США

### E-01
- Утверждение: 23.06.2026 восемь демократов Комитета по финуслугам Палаты представителей (Foster, Sherman, Lynch, Himes, Casten, Tlaib, Garcia, Pettersen) письменно спросили главу SEC Аткинса, требует или рекомендует ли SEC для агентной торговли на брокерских платформах лимиты, подтверждение сделок и журналы транзакций.
- Цитата: «Has the Commission required or recommended guardrails such as funding limits, position limits, order-size limits, trade approval procedures, transaction logs, customer dispute processes, or restrictions on model access to customer data?» (вопрос 5)
- Источник: Letter to SEC Chairman Atkins re agentic trading, https://foster.house.gov/sites/evo-subsites/foster-evo.house.gov/files/evo-media-document/foster_sherman-request-for-information-re-agentic-trading-6.23.2026.pdf, 23.06.2026
- Тип: первоисточник (письмо законодателей регулятору)
- Уверенность: 0.95
- Для идеи: подтверждает. Список вопроса 5 почти дословно совпадает с составом нашего слоя (лимиты, подтверждение, журнал, споры, ограничение доступа к данным); законодатели уже считают это ожидаемым набором.

### E-02
- Утверждение: То же письмо отдельно спрашивает SEC, оценила ли она риск prompt-injection и действий агента на галлюцинациях и манипулированных данных, и при каких условиях агент или его разработчик должен регистрироваться как брокер или инвестсоветник.
- Цитата: «Has the Commission assessed the risk that AI agents could act on hallucinated information, outdated information, manipulated information, prompt-injection attacks, or social media rumors?» (вопрос 12); «Under what circumstances would an AI agent or its developer be required to register as a broker, dealer, investment adviser…» (вопрос 7)
- Источник: там же, 23.06.2026
- Тип: первоисточник
- Уверенность: 0.95
- Для идеи: подтверждает детектор инъекций как регуляторно значимую функцию; по лицензии — вопрос открыт даже в США, ответа нет.

### E-03
- Утверждение: Письмо констатирует, что разработчики агентов пока работают вне периметра регулирования ценных бумаг, а дисклеймеры брокеров («не контролируем, не аудируем») создают неопределённость, кто отвечает.
- Цитата: «The AI firms developing and deploying these agents have thus far operated largely outside the securities regulatory framework, even though their systems are making or enabling consequential investment decisions on behalf of retail investors.»
- Источник: там же, 23.06.2026
- Тип: первоисточник
- Уверенность: 0.95
- Для идеи: подтверждает пробел: ни брокер, ни разработчик не несут ответственность, значит слой защиты клиента никем не предоставлен.

### E-04
- Утверждение: Публичного ответа SEC на письмо (срок был 31.07.2026) на 07.11.2026 не найдено ни в новостях SEC, ни в обзорах юрфирм.
- Цитата: «A written response was requested by July 31.» (Orrick, 10.07.2026; о самом ответе ни слова)
- Источник: Orrick InfoBytes, https://infobytes.orrick.com/2026-07-10/democratic-lawmakers-press-sec-on-broker-dealer-and-ai-developer-responsibilities-in-agentic-trading/, 10.07.2026; пресс-релиз Foster/Sherman, https://foster.house.gov/media/press-releases/foster-sherman-seek-regulatory-clarity-agentic-ai-trading, июнь 2026; повторная проверка поиском 07.11.2026 (август–октябрь 2026: ответа нет, SEC «did not respond to requests for comment»)
- Тип: юрфирма + отсутствие результата (два независимых поиска)
- Уверенность: 0.8
- Для идеи: разрушает частично: регулятор США молчит, обязательных требований нет, мотив «регулятор заставит» пока не работает.

### E-05
- Утверждение: SEC 12.06.2025 формально отозвала проект правила 2023 года о конфликтах интересов при использовании predictive data analytics (S7-12-23), единственный проект, который напрямую регулировал ИИ во взаимодействии брокера с инвестором.
- Цитата: «does not intend to issue final rules with respect to these proposals» (из уведомления SEC об отзыве 14 проектов, в пересказе Paul Hastings)
- Источник: Paul Hastings, https://www.paulhastings.com/insights/client-alerts/sec-withdraws-14-pending-rule-proposals, июнь 2025; Ropes & Gray, https://www.ropesgray.com/en/insights/alerts/2025/06/sec-clears-unfinished-rulemakings-from-regulatory-agenda
- Тип: юрфирма (о первоисточнике SEC)
- Уверенность: 0.85
- Для идеи: разрушает частично: SEC при Аткинсе уходит от ИИ-специфичных правил, курс на «технологическую нейтральность».

### E-06
- Утверждение: Аткинс 08.05.2026 на AI+ Expo заявил, что SEC рассматривает формальное нормотворчество по «automated financial applications» и ончейн-торговым системам, предпочитая правила, а не enforcement.
- Цитата: «Our job is to set the rules of play and referee the game, not to pick the winning team.»
- Источник: CoinDesk, https://www.coindesk.com/policy/2026/05/08/sec-chair-atkins-signals-new-rules-for-onchain-markets-ai-driven-finance, 08.05.2026
- Тип: СМИ
- Уверенность: 0.8
- Для идеи: нейтрально: правила возможны, но про агентов розницы конкретики нет.

### E-07
- Утверждение: FINRA в Годовом отчёте о надзоре 2026 (опубликован 09.12.2025) впервые выделила ИИ-агентов и назвала риски: действия без валидации человеком и выход за рамки полномочий пользователя.
- Цитата: «AI agents acting autonomously without human validation and approval»; «Agents may act beyond the user's actual or intended scope and authority»; «Complicated, multi-step agent reasoning tasks can make outcomes difficult to trace or explain.»
- Источник: FINRA 2026 Annual Regulatory Oversight Report, раздел Generative AI, https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai, 09.12.2025
- Тип: регулятор (первоисточник)
- Уверенность: 0.95
- Для идеи: подтверждает: «scope and authority» = мандат, «trace or explain» = журнал.

### E-08
- Утверждение: Тот же отчёт предлагает фирмам продумать человека в контуре, отслеживание действий агента и механизмы ограничения его поведения.
- Цитата: «where to have 'human in the loop' agent oversight protocols or practices; how to track agent actions and decisions; or how to establish guardrails or control mechanisms to limit or restrict agent behaviors, actions or decisions.»
- Источник: там же, 09.12.2025
- Тип: регулятор (первоисточник)
- Уверенность: 0.95
- Для идеи: подтверждает три из четырёх компонентов слоя (подтверждение, журнал, код-ограничитель).

### E-09
- Утверждение: Раздел FINRA про агентов адресован собственным агентам фирм-членов; про сторонних агентов, которых подключает клиент к своему счёту, в отчёте ничего нет.
- Цитата: (отсутствие) раздел «does not mention customer-facing agents or third-party agents trading on behalf of customers»
- Источник: там же, проверено чтением 07.11.2026
- Тип: регулятор (отсутствие нормы)
- Уверенность: 0.85
- Для идеи: разрушает частично: обязанность надзора за клиентским агентом на брокера FINRA пока не возлагает.

### E-10
- Утверждение: Юрфирма Snell & Wilmer трактует отчёт FINRA так: журнал агента должен фиксировать промежуточные вызовы инструментов и путь решения и храниться как регуляторная запись по Rule 17a-4.
- Цитата: «Firms should implement system-level audit trails capturing intermediate tool calls, data fetches, and decision pathways.»; «These logs should be treated as regulatory records»; «Outputs alone are insufficient.»
- Источник: Snell & Wilmer, https://www.swlaw.com/publication/finras-2026-oversight-report-signals-a-supervisory-reckoning-for-autonomous-ai/, декабрь 2025–2026
- Тип: юрфирма
- Уверенность: 0.85
- Для идеи: подтверждает формат журнала «намерение, прочитанные данные, правило, решение» как доказательную базу.

### E-11
- Утверждение: CFTC 05.12.2024 выпустила staff advisory об ИИ: новых обязанностей не вводит, правила «технологически нейтральны», участники должны оценить риски ИИ и обновить контроли, независимо от того, свой ИИ или сторонний.
- Цитата: «assess the risks of using AI and update policies, procedures, controls, and systems»; «whether the AI products, services, and solutions in question are developed internally or procured from a third party»
- Источник: Latham & Watkins Client Alert No. 3320 о CFTC Staff Advisory 05.12.2024, https://www.lw.com/admin/upload/SiteAttachments/CFTC-Issues-Staff-Advisory-on-the-Use-of-Artificial-Intelligence-in-CFTC-Regulated-Markets.pdf, 20.12.2024
- Тип: юрфирма (о первоисточнике CFTC)
- Уверенность: 0.9
- Для идеи: нейтрально: обязанностей для клиентских агентов нет, но ответственность за сторонний ИИ с регулируемой фирмы не снимается.

### E-12
- Утверждение: На первом Frontier Forum CFTC 28.10.2026 председатель Селиг публично поставил вопросы, кто отвечает за «взбесившегося» агента, должен ли разработчик регистрироваться, и предложил принцип «know-your-agent» по аналогии с KYC; решений нет.
- Цитата: «Who's liable if the agent goes rogue?»; «Does the developer of that agent become subject to registration?»; «How can regulators know who the agent or suite of agents is acting on behalf of?»
- Источник: CoinDesk, https://www.coindesk.com/policy/2026/10/28/cftc-chief-poses-questions-about-policing-ai-but-calls-it-a-road-to-autonomous-trading, 28.10.2026; PYMNTS, https://www.pymnts.com/news/artificial-intelligence/2026/cftcs-selig-sees-role-for-compute-futures-rules-for-ai-trading-agents/, 29.10.2026
- Тип: СМИ (цитаты регулятора)
- Уверенность: 0.85
- Для идеи: подтверждает: «know-your-agent» и «от чьего имени действует агент» это ровно доверенность с идентификацией агента; но это вопросы, не нормы.

### E-13
- Утверждение: SEC Rule 15c3-5 (Market Access, 17 CFR 240.15c3-5, принято 2010) требует от брокера pre-trade контроли: блокировать заявки сверх заданных кредитных/капитальных порогов и ошибочные заявки по цене/размеру; контроли должны быть под «прямым и исключительным контролем» брокера.
- Цитата: «Prevent the entry of orders that exceed appropriate pre-set credit or capital thresholds»; «direct and exclusive control»; передача части контролей допустима только клиенту, который сам зарегистрированный брокер-дилер, по письменному договору.
- Источник: 17 CFR § 240.15c3-5 (b), (c)(1), (c)(2), (d), https://www.law.cornell.edu/cfr/text/17/240.15c3-5; релиз SEC 34-63241 (ноябрь 2010), https://www.sec.gov/rules/final/2010/34-63241.pdf
- Тип: первоисточник (норма)
- Уверенность: 0.95
- Для идеи: подтверждает принцип «пол задаёт код, а не LLM» как давно обязательный для алго-доступа; и важное следствие: контроли по закону принадлежат брокеру, их нельзя делегировать нерегулируемой третьей стороне, значит слой естественно живёт внутри банка.

### E-14
- Утверждение: Robinhood 27.05.2026 открыл подключение сторонних агентов через свои MCP-серверы и в релизе прямо снял с себя контроль и аудит агентов, переложив весь риск на клиента.
- Цитата: «Robinhood does not control, supervise, monitor, recommend, or audit these AI agents.»; «You assume all risk for orders placed by your AI agent for execution»; «Once your data is shared with an AI provider of your choice, it leaves Robinhood's security environment»
- Источник: Robinhood Newsroom «Robinhood is Now Open to Agents», https://robinhood.com/newsroom/robinhood-is-now-open-to-agents/, 27.05.2026
- Тип: условия (первоисточник)
- Уверенность: 0.95
- Для идеи: двояко. Разрушает тезис «брокер отвечает» (брокер не отвечает ни за что). Подтверждает пробел: у клиента со сторонним агентом защиты нет, кроме выделенного счёта.

### E-15
- Утверждение: У Robinhood подтверждение сделок (trade approvals) включено по умолчанию для встроенных агентов и **выключено по умолчанию для внешних MCP-агентов**; клиент «в конечном счёте отвечает» за сделки агента.
- Цитата: «Trade approvals are turned on by default for Robinhood Agents (built-in agents)»; «are turned off by default for MCP accounts (external agents)»; «You are ultimately responsible for the trades your AI agent places in your Agentic account.»
- Источник: Robinhood Support «Trading with your agent», https://robinhood.com/us/en/support/articles/trading-with-your-agent/, 2026
- Тип: условия (первоисточник)
- Уверенность: 0.95
- Для идеи: подтверждает: брокер сам реализовал «подтверждение» как переключатель на своей стороне; для внешних агентов оно по умолчанию отключено, то есть ровно там, где риск выше, защиты меньше.

### E-16
- Утверждение: Robinhood обещает, что при спорной сделке поддержка «видит, что вы просили агента сделать и что он сделал на самом деле», то есть ведёт журнал намерения и действия на своей стороне.
- Цитата: «can review exactly what you asked the agent to do, see what it actually did»
- Источник: Robinhood Newsroom, https://robinhood.com/newsroom/robinhood-is-now-open-to-agents/, 27.05.2026
- Тип: условия
- Уверенность: 0.9
- Для идеи: подтверждает ценность журнала «намерение → действие» для споров; для сторонних агентов такого журнала у брокера нет (данные ушли из его периметра).

### E-17
- Утверждение: К июлю 2026 агентную торговлю для розницы запустили Robinhood (27.05), Public (Agents, 31.03), SoFi (Composer), Coinbase (Coinbase for Agents, 11.06, с лимитами на сделки и траты, которые задаёт пользователь); Kraken обещал «человека в контуре»; Public требует одобрения клиента перед запуском агента.
- Цитата: «Coinbase uses user-set trade and spending limits»; «Public requires customer approval before going live»; Тенев (CNBC): «every capability a human can do will be available to an AI agent.»
- Источник: Stacker/Finder via KQ2, https://www.kq2.com/stacker-personal-finance-investing/2026/07/29/is-agentic-trading-safe-what-the-sec-inquiry-means-for-investors/, 29.07.2026
- Тип: СМИ
- Уверенность: 0.75
- Для идеи: подтверждает рыночную норму «лимиты + одобрение», но все реализации на стороне брокера, сторонних слоёв в обзоре нет.

### E-18
- Утверждение: Interactive Brokers 01.06.2026 анонсировал интеграцию с Claude под лозунгом «Informed by Agentic Technology, Controlled by the Client» с одобрением каждой сделки клиентом, а 28.07.2026 открыл подключение любых MCP-инструментов; авторизация идёт через логин IBKR, учётные данные провайдеру ИИ не передаются, есть kill switch и «AI Partitions» (отдельные части счёта для агента).
- Цитата: (из сводки поиска) «clients authorize a third-party AI platform through IBKR's own login screen, and credentials are not shared with the AI provider»; «the client is responsible for all orders placed through the account»
- Источник: IBKR press releases https://www.interactivebrokers.com.hk/en/general/about/mediaRelations/6-1-26.php (01.06.2026) и https://www.interactivebrokers.com/en/general/about/mediaRelations/7-28-26.php (28.07.2026); AI Hub https://www.interactivebrokers.com/en/trading/ai-hub.php
- Тип: условия; страницы отдали 403 при WebFetch, содержание по сводке поиска
- Уверенность: 0.6
- Для идеи: подтверждает модель «доверенность + отсек счёта + подтверждение + рубильник» у крупного брокера; разрушает нишу стороннего слоя, потому что брокер делает это сам.

### E-19
- Утверждение: Alpaca документирует OAuth 2.0 для сторонних приложений, которые торгуют от имени пользователя: отдельные scopes `trading`, `account:write`, `data`; без scope доступ read-only; обмен токена должен идти на бэкенде приложения.
- Цитата: «Alpaca implements OAuth 2.0 to allow third party applications to access Alpaca Trading API on behalf of the end-users.»; «Read-only endpoint access is assumed by default.»
- Источник: Alpaca Docs «Using OAuth2 and Trading API», https://docs.alpaca.markets/us/docs/using-oauth2-and-trading-api, актуально на 2026
- Тип: условия (первоисточник)
- Уверенность: 0.95
- Для идеи: подтверждает, что в США сторонний слой с токенами клиентов это штатный сценарий (OAuth со scope'ами), в отличие от bearer-токена T-Invest; нейтрально для РФ.

### E-20
- Утверждение: Robinhood в 10-Q указывает, что агентная торговля зависит от доступности и условий сторонних агентных ИИ-платформ, которые могут ограничить или запретить такое использование.
- Цитата: (по сводке поиска) «depends on the continued availability of, and customers' compliance with the terms of service of, various independent third-party agentic AI platforms, which may restrict or prohibit use of their services»
- Источник: Robinhood Form 10-Q за 2 кв. 2026, https://www.sec.gov/Archives/edgar/data/0001783879/000178387926000114/hood-20260630.htm; раздел Risk Factors при WebFetch не прочитался (обрезка), цитата из сводки поиска
- Тип: первоисточник (SEC filing), но непроверенная цитата
- Уверенность: 0.5
- Для идеи: нейтрально: риск с другой стороны, условия LLM-провайдеров (Anthropic/OpenAI) тоже ограничивают финансовых агентов.

### E-21
- Утверждение: Исков, арбитражей FINRA или действий штатов именно по убыткам от ИИ-агентов на брокерских счетах не найдено; найденные дела против Robinhood (Massachusetts) касаются prediction markets (2025) и «геймификации» ($7,5 млн, 01.2024).
- Цитата: (отсутствие) поиск «Robinhood AI agents lawsuit OR subpoena Massachusetts 2026» вернул только дела по prediction markets и gamification
- Источник: проверка поиском 07.11.2026; Cointelegraph о $7,5 млн, https://cointelegraph.com/news/robinhood-settles-massachusetts-regulator
- Тип: отсутствие результата
- Уверенность: 0.6 (один поиск; лимит не дал повторить)
- Для идеи: нейтрально: прецедентов нет, доказательная база журнала пока не проверена судом.

### E-22
- Утверждение: Дело Moffatt v. Air Canada (2024 BCCRT 149, 14.02.2024): трибунал отверг довод, что чат-бот компании это отдельное юрлицо, отвечающее за свои слова, и обязал компанию возместить убыток.
- Цитата: «In effect, Air Canada suggests the chatbot is a separate legal entity that is responsible for its own actions. This is a remarkable submission.»
- Источник: Civil Resolution Tribunal BC, Moffatt v. Air Canada, 2024 BCCRT 149, https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html (403 при WebFetch, цитата по памяти, широко цитируется)
- Тип: первоисточник (решение), не перепроверен
- Уверенность: 0.8
- Для идеи: подтверждает для **собственных** агентов банка (банк отвечает за своего бота); для стороннего агента клиента аналогия слабая, там отвечает клиент.

---

## B. Европа и Великобритания

### E-23
- Утверждение: EU AI Act (Reg. 2024/1689) в Annex III относит к высокому риску в финансах только кредитный скоринг физлиц и оценку риска в страховании жизни и здоровья; инвестиционные советы, торговля и брокеридж в список не входят.
- Цитата: «AI systems intended to be used to evaluate the creditworthiness of natural persons or establish their credit score»; «risk assessment and pricing in relation to natural persons in the case of life and health insurance»
- Источник: Annex III п. 5(b), 5(c), https://artificialintelligenceact.eu/annex/3/ (зеркало текста регламента)
- Тип: первоисточник (норма)
- Уверенность: 0.9
- Для идеи: разрушает частично: в ЕС торговый агент розницы не «высокорисковая система», обязательных логов/надзора по AI Act для него нет.

### E-24
- Утверждение: ESMA 30.05.2024 выпустила заявление об ИИ в инвестуслугах: фирмы должны соблюдать MiFID II при любом использовании ИИ, включая обязанность действовать в интересах клиента; отдельно назван риск чрезмерной опоры клиентов на ИИ; про собственных ИИ-агентов клиентов ничего.
- Цитата: «ESMA expects firms to comply with relevant MiFID II requirements»; риск «Overreliance on AI by both firms and clients for decision-making»
- Источник: ESMA, https://www.esma.europa.eu/press-news/esma-news/esma-provides-guidance-firms-using-artificial-intelligence-investment-services, 30.05.2024
- Тип: регулятор (первоисточник)
- Уверенность: 0.9
- Для идеи: нейтрально: обязанности на фирме, клиентские агенты не описаны.

### E-25
- Утверждение: MiFID II RTS 6 (Delegated Reg. 2017/589) обязывает инвестфирмы с алготорговлей иметь pre-trade контроли (ценовые коридоры, максимальная стоимость и объём заявки, лимит сообщений), kill functionality с идентификацией алгоритма/клиента по каждой заявке и хранение записей заявок 5 лет.
- Цитата: «price collars, which automatically block or cancel orders that do not meet set price parameters»; «maximum order values, which prevent orders with an uncommonly large order value» (ст. 15); kill functionality (ст. 12); записи 5 лет (ст. 28)
- Источник: EUR-Lex, https://eur-lex.europa.eu/eli/reg_del/2017/589/oj, 2017
- Тип: первоисточник (норма)
- Уверенность: 0.95
- Для идеи: подтверждает: «пол из кода», рубильник и журнал обязательны для алго у фирм; к розничному клиенту с агентом норма напрямую не применяется, но даёт готовый эталон для банка.

### E-26
- Утверждение: FCA 27.01.2026 запустила обзор ИИ в розничных финуслугах (Mills Review), где отдельно рассматривались «автономные и агентные системы с минимальным контролем человека»; рекомендации Совету FCA летом 2026.
- Цитата: обзор рассмотрит «the development of more autonomous and agentic systems that can operate with minimal human oversight»
- Источник: FinTech Global, https://fintech.global/2026/01/27/fca-to-assess-agentic-ai-risks-and-competition-shifts/, 27.01.2026
- Тип: СМИ
- Уверенность: 0.8
- Для идеи: нейтрально/подтверждает внимание регулятора.

### E-27
- Утверждение: Итоговый Mills Review (опубликован FCA 06.07.2026) рекомендует FCA возглавить создание «доверенной рамки участия ИИ-агентов»: как агенты авторизуются, идентифицируются и несут ответственность; названы ключевые вызовы: доверие, контроль, согласие и ответственность, когда что-то идёт не так.
- Цитата: «lead the development of a trusted framework for AI agent participation»; «how agents can be authorised, identified and held accountable»; «Robust frameworks covering data access, identity, authority to act»; «Key challenges include consumer trust, control, consent and liability when things go wrong.»
- Источник: Norton Rose Fulbright Regulation Tomorrow о Mills Review, https://www.regulationtomorrow.com/2026/07/fca-publishes-mills-review-into-ai-and-the-future-of-retail-financial-services/, 06.07.2026
- Тип: юрфирма (о первоисточнике FCA)
- Уверенность: 0.85
- Для идеи: подтверждает сильнее всего: «authority to act» + «authorised, identified, accountable» это и есть доверенность; FCA планирует именно рамку, а не запрет.

### E-28
- Утверждение: По опросу в Mills Review около 20% потребителей готовы использовать ИИ, который действует автономно «в заранее заданных пределах»; 26% инвесторов доверяют публичным ИИ (ChatGPT, Claude, Gemini) в финансовых советах.
- Цитата: (по сводке поиска) «20% of consumers said they are likely to use AI that can act autonomously within preset limits»
- Источник: сводка по Mills Review (Investment Executive / Freeths), июль 2026; первоисточник FCA не прочитан
- Тип: СМИ
- Уверенность: 0.6
- Для идеи: подтверждает спрос ровно на «автономия в пределах мандата», а не на полную автономию.

### E-29
- Утверждение: FCA 19.10.2026 опубликовала примеры хорошей и плохой практики ИИ: фирма остаётся ответственной за результаты для потребителя, от агентных систем ждут «непрерывного условного подтверждения» вместо разовой проверки, и FCA будет строить с индустрией и frontier-лабораториями рамку agentic finance про идентичность агента, делегированные полномочия, ответственность и исполнение.
- Цитата: «Firms remain responsible for the consumer outcomes delivered through AI-supported products»; «continuous, conditional assurance»; рамка про «agent identity, delegated authority, accountability and execution»
- Источник: Freshfields, https://www.freshfields.com/en/our-thinking/briefings/2026/10/ai-in-financial-services-fca-good-and-poor-practice-and-the-road-to-agentic-finance, октябрь 2026
- Тип: юрфирма (о первоисточнике FCA)
- Уверенность: 0.85
- Для идеи: подтверждает: «delegated authority» и «continuous assurance» это мандат и испытательный срок; и даёт банку мотив (ответственность за исход остаётся на фирме).

### E-30
- Утверждение: DRCF (объединение FCA, ICO, Ofcom, CMA) 31.03.2026 выпустил foresight-paper «The Future of Agentic AI».
- Цитата: (только заголовок) «The Future of Agentic AI Foresight paper Publication date: 31 March 2026»
- Источник: https://www.drcf.org.uk/siteassets/drcf/pdf-files/drcf-the-future-of-agentic-ai-foresight-paper.pdf (403 при WebFetch)
- Тип: регулятор
- Уверенность: 0.7 (существование), содержание не прочитано
- Для идеи: нейтрально, прочитать руками.

---

## C. Азия

### E-31
- Утверждение: MAS 13.11.2025 выпустил консультацию P017-2025 по Guidelines on AI Risk Management для всех финансовых институтов; ответ на отзывы опубликован 07.10.2026.
- Цитата: Guidelines «apply to all financial institutions»; темы: «oversight of AI risk management», «key AI life cycle controls»
- Источник: MAS, https://www.mas.gov.sg/publications/consultations/2025/consultation-paper-on-guidelines-on-artificial-intelligence-risk-management, 13.11.2025 / 07.10.2026
- Тип: регулятор (страница первоисточника; сам PDF не прочитан)
- Уверенность: 0.85
- Для идеи: нейтрально: обязанности на стороне института; про клиентских агентов на странице нет.

SFC Гонконг (циркуляр о генеративном ИИ, ноябрь 2024), CSRC Китай, FSA Япония, FSC Корея: **не найдено/не искалось** из-за лимита поиска; ссылка SFC https://apps.sfc.hk/edistributionWeb/gateway/EN/circular/doc?refNo=24EC51 отдала пустую страницу.

---

## D. Россия

### E-32
- Утверждение: Банк России 20.11.2025 опубликовал консультативный доклад «Применение искусственного интеллекта на финансовом рынке: текущий статус» и придерживается риск-ориентированного, технологически нейтрального подхода; по итогам обсуждения (май 2026) регулятор сохраняет мягкое регулирование и готовит предложения по доверенным платформам обмена данными.
- Цитата: (по сводке поиска) «регулятор намерен сохранить технологически нейтральный подход к внедрению ИИ»
- Источник: ЦБ, http://www.cbr.ru/Content/Document/File/185193/Consultation_Paper_20112025.pdf (20.11.2025); итоги http://www.cbr.ru/Content/Document/File/191354/report_28052026.pdf (28.05.2026); пресс-релиз https://www.cbr.ru/press/event/?id=28102. Все три не открылись из-за границы.
- Тип: регулятор; содержание по сводке
- Уверенность: 0.6
- Для идеи: разрушает частично: обязательных требований к агентам ЦБ не готовит, курс на мягкое регулирование.

### E-33
- Утверждение: По позиции ЦБ (итоги обсуждения доклада, 2026) использование ИИ само по себе не освобождает финансовую организацию от ответственности за нарушение прав клиента.
- Цитата: (по сводке поиска) «использование ИИ само по себе не освобождает финорганизацию от ответственности за нарушение прав клиента»
- Источник: Рамблер/Финансы со ссылкой на ЦБ, https://finance.rambler.ru/business/56517390-ii-na-finansovom-rynke-zhdet-myagkoe-regulirovanie-i-sozdanie-doverennyh-platform-dlya-obmena-dannymi-tsb/ (не открылся)
- Тип: СМИ (цитата регулятора), не проверено
- Уверенность: 0.5
- Для идеи: подтверждает мотив банка: если банк даст клиенту своего агента или слой, отвечать будет банк; для стороннего агента клиента это не работает.

### E-34
- Утверждение: Методические рекомендации Банка России № 3-МР от 16.06.2026 «По обеспечению ИБ при разработке и применении ИИ на финансовом рынке» рекомендуют для критически важных процессов с высокими рисками ИБ (например, платёжных) валидацию человеком результатов операций, выполненных ИИ автоматически, с правом их изменить; документ рекомендательный.
- Цитата: (по сводке Гарант/КонсультантПлюс) «организации рекомендуется реализовать валидацию результатов операций, выполненных ИИ в автоматическом режиме, человеком с возможностью изменения таких результатов»
- Источник: Гарант, https://www.garant.ru/products/ipo/prime/doc/414292607/ (текст 3-МР); Информация ЦБ 16.06.2026 https://www.garant.ru/products/ipo/prime/doc/414292597/; КонсультантПлюс https://www.consultant.ru/law/hotdocs/94506.html; все не открылись
- Тип: регулятор; содержание по сводке
- Уверенность: 0.7
- Для идеи: подтверждает принцип «подтверждение человеком критичных операций» как позицию ЦБ, но адресат финорганизация и её внутренние процессы, не клиентские агенты. Одно СМИ (digestors.com) трактует как «полная автоматизация не допускается», это искажение.

### E-35
- Утверждение: 29.09.2026 начальник Центра экспертизы ИИ Департамента финтеха ЦБ Антон Степанов сообщил (круглый стол комитета Совета Федерации, по Интерфаксу), что Банк России изучает использование ИИ-агентов на финрынке, в частности в платежах; условия развития: доверие к технологии и доступность данных.
- Цитата: (по сводке) «регулятор исследует возможности для сбалансированного внедрения агентов на финансовом рынке, в частности, в платежах»
- Источник: Techora со ссылкой на Интерфакс, https://techora.ru/news/tsb-rf-izuchaet-ispolzovanie-ii-agentov-2026-09-29; www1.ru, https://www1.ru/news/2026/09/29/ii-agenty-mogut-nacat-provodit-platezi-vmesto-celoveka.html (оба не открылись)
- Тип: СМИ
- Уверенность: 0.6
- Для идеи: нейтрально/подтверждает: ЦБ «изучает», запрета не готовит, про брокерских агентов не высказывался.

### E-36
- Утверждение: Сбер 08.10.2026 (Ведяхин, Греф) объявил пять уровней автономии инвест-агента: на третьем у человека «красная кнопка» (делаем/не делаем), на четвёртом агент исполняет и уведомляет, на пятом управляет по цели доходности и риск-профилю; бета в конце 2026, клиентам в начале 2027, сначала «попробуем сами».
- Цитата: «У человека остаётся контроль, „красная кнопка“. Он может сказать: делаем или не делаем.»; «когда вы отдали агенту все полномочия, он исполняет и уведомляет вас о том, что исполнил»; «Сначала попробуем сами, получим опыт… и только потом будем делиться с клиентами»
- Источник: The Moscow Times (Reuters), https://ru.themoscowtimes.com/2026/10/08/sber-v-27g-nachnet-podklyuchat-ii-agentov-k-brokerskim-schetam-klientov-a208130, 08.10.2026
- Тип: СМИ (прямые цитаты)
- Уверенность: 0.9
- Для идеи: подтверждает: крупнейший брокер описывает продукт как уровни полномочий + кнопка подтверждения, то есть ту же лестницу доверенности. CNews (не открылся) добавляет: внешние агенты, подтверждение каждой сделки включается, доступ отключается мгновенно (уверенность 0.5).

### E-37
- Утверждение: Дисклеймер T-Invest MCP снимает с брокера ответственность за решения и убытки агентов, за нарушение клиентом правил биржи при использовании автоматизированных систем и за «несанкционированное использование торгового счёта при компрометации доступа через ИИ-агентов или MCP»; клиент «самостоятельно несёт полную ответственность за настройку, тестирование, эксплуатацию и контроль» агентов; брокер может в одностороннем порядке отключить MCP.
- Цитата: «несанкционированное использование торгового счёта в случае компрометации доступа через ИИ-агентов или MCP-подключение»; «Клиент самостоятельно несёт полную ответственность за настройку, тестирование, эксплуатацию и контроль всех подключаемых ИИ-агентов.»
- Источник: developer.tbank.ru/invest/mcp, локальная копия `rabochie/context/sources/tbank/mcp-page.txt` от 03.11.2026
- Тип: условия (первоисточник)
- Уверенность: 0.95
- Для идеи: двояко. Разрушает «банк отвечает»: не отвечает. Подтверждает: пункт про компрометацию через агента это буквально сценарий инъекции, и банк переложил его на клиента, значит клиенту нужен щит, а банку выгодно его дать (меньше споров, п. «нарушение правил биржи автоматизированными системами» это уже риск брокера перед биржей).

### E-38
- Утверждение: FAQ T-Invest API: публичный сервис на основе API делать нельзя, API «предоставляется только клиентам Т-Инвестиций без права на ретрансляцию данных»; юридически регулируется пользовательским соглашением (текст соглашения не получен).
- Цитата: «Можно ли сделать публичный сервис на основе T-Invest API? Нет, T-Invest API предоставляется только клиентам Т-Инвестиций без права на ретрансляцию данных.»
- Источник: developer.tbank.ru FAQ, локальная копия `rabochie/context/sources/tbank/tinvest-api-faq.md` от 03.11.2026
- Тип: условия (первоисточник)
- Уверенность: 0.95
- Для идеи: разрушает вариант «сторонний SaaS-слой держит токены клиентов»: это публичный сервис с ретрансляцией. Остаются два легальных варианта: слой внутри банка или self-hosted у самого клиента (прокси на его машине с его токеном).

### E-39
- Утверждение: Т-Инвестиции в анонсе конкурса (Пульс, 16.10.2026) прямо сказали, что подтверждение операций должно быть реализовано в самом продукте, потому что MCP-подключение само по себе согласия на каждую сделку не спрашивает.
- Цитата: «Подтверждение операций нужно предусмотреть в самом продукте: подключение через MCP не означает, что агент будет спрашивать согласие на каждую сделку.»
- Источник: пост T-Investments в Пульсе, локальная копия `rabochie/context/sources/tbank/pulse-1.txt`, 16.10.2026
- Тип: первоисточник (банк)
- Уверенность: 0.95
- Для идеи: подтверждает: банк ждёт слой подтверждения от участников, а не строит его в MCP; это прямое ТЗ на нашу идею.

### E-40
- Утверждение: По 39-ФЗ «О рынке ценных бумаг» (ст. 6.1–6.2) индивидуальная инвестиционная рекомендация (ИИР) это адресованная конкретному клиенту информация о ценных бумагах или сделках, предоставляемая в соответствии с его инвестпрофилем; давать ИИР вправе только инвестсоветник из реестра ЦБ, а программы автоконсультирования/автоследования должны быть аккредитованы СРО (НАУФОР/НФА). Указание ЦБ 5014-У и Базовый стандарт НАУФОР (ред. с 18.05.2024) требуют явно помечать ИИР и описывать риски.
- Цитата: (Базовый стандарт, по сводке) «Индивидуальная инвестиционная рекомендация должна включать в себя описание рисков…»; (5014-У) «включает в инвестиционную рекомендацию явное указание на то, что предоставляемая информация является индивидуальной инвестиционной рекомендацией»
- Источник: НАУФОР, https://naufor.ru/tree.asp?n=27200&hk=20231127; Указание 5014-У, https://base.garant.ru/72179742/daf75cc17d0d1b8b796480bc59f740b8/; 39-ФЗ на consultant.ru. Не открылись; часть по памяти.
- Тип: первоисточник (норма), не перепроверен
- Уверенность: 0.65
- Для идеи: нейтрально с оговоркой. Слой, который только **запрещает/ограничивает/просит подтвердить** и не говорит «купи X», под определение ИИР не подпадает (нет адресной рекомендации по сделке). Риск появляется, если LLM в объяснениях или «судье намерения» начнёт советовать альтернативные сделки. Практика рынка подтверждает осторожность: РСХБ заявляет, что не использует автоконсультирование без человека; у ВТБ «Робот-советник» оформлен как услуга инвестсоветника (приказ от 12.11.2025 № 3403).

### E-41
- Утверждение: Токен T-Invest API это bearer-токен уровня «Только просмотр / Торговля / Торговля и переводы» на все счета или один счёт; банк токены не хранит; отдельного OAuth-механизма для сторонних приложений со scope'ами (как у Alpaca) нет.
- Цитата: «Сохраните токен сразу после выпуска — банк не хранит токены, и получить его повторно не получится.»
- Источник: developer.tbank.ru/invest/mcp, локальная копия `mcp-page.txt`; скриншоты пользователя 03.11.2026 (описание в `sources/tbank/README.md`)
- Тип: условия (первоисточник)
- Уверенность: 0.9
- Для идеи: подтверждает «испытательный срок на read-only токене» как реализуемый штатными средствами; разрушает сторонний слой: кто держит bearer-токен «Торговля», тот и есть полный доступ, делегировать его третьей стороне условия не предусматривают.

---

## Итог по трём вопросам команды

**1. Требуют ли регуляторы лимиты, подтверждение и журнал для агентов?**
Обязательных норм для *клиентских* агентов нет нигде (США, ЕС, UK, РФ). Но: (а) для алго-доступа фирм они обязательны давно: SEC 15c3-5 и MiFID II RTS 6 (E-13, E-25); (б) FINRA в отчёте 2026 ожидает от фирм human-in-the-loop, трекинг действий и guardrails для агентов (E-07, E-08); (в) законодатели США спросили SEC именно про «funding limits, position limits, order-size limits, trade approval procedures, transaction logs» (E-01); (г) FCA строит рамку «authority to act / delegated authority / accountability» (E-27, E-29); (д) ЦБ в 3-МР рекомендует подтверждение человеком критичных операций ИИ (E-34). Вектор у всех один: не запрет, а рамка доверенности. Запретов агентов у розницы ни один регулятор не готовит.

**2. Может ли сторонний слой держать токены клиентов?**
США: да, это штатный OAuth-сценарий (Alpaca scopes, IBKR авторизация через свой логин без передачи учётных данных, Robinhood MCP). РФ: T-Invest API «только клиентам, без права ретрансляции», публичный сервис запрещён FAQ, токен bearer без scope'ов (E-38, E-41). Значит, слой как внешний SaaS с токенами чужих клиентов в РФ нельзя. Легальные формы: внутри банка (и тогда 15c3-5-логика «контроль у брокера» на нашей стороне) или self-hosted у клиента.

**3. Нужна ли лицензия?**
Слой, который только ограничивает, блокирует и просит подтвердить, не даёт ИИР (нет адресной рекомендации «купи/продай по профилю»), лицензия инвестсоветника не нужна (E-40, уверенность 0.65, нужна проверка 39-ФЗ ст. 6.1–6.2 руками). Линия риска: любые объяснения LLM с «лучше сделай вместо этого X». В США вопрос «должен ли разработчик агента регистрироваться» открыт (E-02, E-12), ответа нет.

## Подтверждает (топ)
1. Письмо Foster/Sherman 23.06.2026: список требуемых guardrails = состав нашего слоя, плюс prompt-injection отдельным вопросом (E-01, E-02).
2. FINRA 2026 Oversight Report 09.12.2025: «scope and authority», human in the loop, track actions, guardrails (E-07, E-08); юрфирмы трактуют журнал как регуляторную запись (E-10).
3. FCA Mills Review 06.07.2026 и практика 19.10.2026: рамка «authorised, identified, held accountable», «delegated authority», «continuous, conditional assurance» (E-27, E-29). Плюс Т-Инвестиции сами сказали «подтверждение предусмотрите в продукте» (E-39), а Сбер описал пять уровней полномочий с «красной кнопкой» (E-36).

## Разрушает (топ)
1. Везде это пока вопросы и рекомендации, не нормы: SEC не ответила (E-04) и отозвала PDA-правило (E-05), AI Act не считает трейдинг высоким риском (E-23), ЦБ за мягкое регулирование (E-32). Мотив «регулятор заставит» слабый; мотив банка только в снижении споров и ответственности за свои продукты (E-33).
2. Брокеры переложили всё на клиента: Robinhood «не контролирует, не аудирует», «вы принимаете весь риск» (E-14, E-15); Т-Инвестиции то же плюс компрометация через агента на клиенте (E-37). Регуляторы это пока терпят.
3. Сторонний слой в РФ нельзя: «без права ретрансляции», bearer-токен без scope'ов (E-38, E-41); а брокеры США строят щит сами (Robinhood trade approvals, IBKR partitions + kill switch, Coinbase лимиты) (E-15, E-17, E-18).

## Противоречия
- 3-МР: СМИ digestors.com пишет «полная автоматизация не допускается», сам документ и Гарант/Консультант говорят «рекомендуется валидация человеком». Верить документу.
- Robinhood: релиз говорит «does not audit these AI agents», но тут же обещает, что поддержка «видит, что вы просили и что агент сделал». Это журнал для споров, не аудит агента.
- Сбер: Moscow Times/Reuters описывает собственных агентов Сбера с уровнями автономии; CNews (не открылся) пишет про «внешних ИИ-агентов» с подтверждением каждой сделки. Нужно проверить, сторонние ли агенты.
- Robinhood 10-Q: цитата про зависимость от условий сторонних ИИ-платформ есть в сводке поиска, но при чтении файла раздел Risk Factors обрезался; не подтверждено.
- ИИР: оценка «слой не ИИР» это моя интерпретация определения, не позиция ЦБ или НАУФОР.

## Что искал и не нашёл
- Ответ SEC на письмо 23.06.2026; любые заявления SEC/Investor Advisory Committee именно про агентов розницы (кроме общих слов Аткинса 08.05.2026).
- Иски, арбитражи FINRA, действия штатов (NY DFS, Massachusetts) по убыткам от ИИ-агентов: ни одного (один поиск).
- Позиции SIFMA, FIA, ICI, Better Markets, Consumer Federation про агентную торговлю: не искал (лимит).
- Обзоры Debevoise/Skadden/Latham/Davis Polk по agentic AI в брокеридже 2026: не искал (лимит).
- FINRA Regulatory Notice 26-14 (модернизация Rule 2210 с упоминанием GenAI): есть в одной сводке, первоисточник не читал.
- ESMA 2025–2026 про агентов; BaFin; AMF: не искал.
- SFC Гонконг циркуляр по GenAI (ноябрь 2024, предположительно 24EC51): страница пустая; CSRC, FSA Япония, FSC Корея: не искал.
- MAS: полный текст Guidelines (PDF) не читал, только страницу консультации.
- DRCF «Future of Agentic AI» 31.03.2026: 403.
- IBKR: три страницы 403, данные только из сводки.
- Public.com/agents: страница пустая.
- Moffatt v. Air Canada: оба адреса (CRT, CanLII) 403, цитата по памяти.
- Robinhood: число агентных счетов (в прошлой разведке было «около 200 тыс., 0,7%»): в этот раз не перепроверял.
- Условия LLM-провайдеров (Anthropic/OpenAI) про финансовых агентов: не искал.
- Документ БКС о рисках MCP: не искал (лимит), URL неизвестен.
- Мосбиржа: правила/регистрация роботов: не искал (лимит).
- Законопроекты РФ об ИИ 2026 (sozd.duma.gov.ru, regulation.gov.ru): не искал (лимит).
- Реестр инвестсоветников и аккредитованных программ автоконсультирования ЦБ: cbr.ru не открывается.

## Не прогрузилось, нужен доступ из РФ

Все адреса ниже обрывали соединение из-за границы («Socket is closed») или не пробовались, потому что хост заведомо не открывается. Человеку в России: открыть, скопировать нужные фрагменты дословно с номерами пунктов и датами.

| # | URL | Что ожидаю найти | Зачем |
|---|-----|------------------|-------|
| 1 | http://www.cbr.ru/Content/Document/File/185193/Consultation_Paper_20112025.pdf | Консультативный доклад ЦБ «Применение ИИ на финансовом рынке: текущий статус» (20.11.2025). Нужны: раздел про ответственность финорганизаций за решения ИИ, объяснимость/журналирование, упоминание ИИ-агентов и автономных решений, инвестконсультирование с ИИ, формулировка подхода (риск-ориентированный, технологически нейтральный), перечень планируемых мер. | Официальная позиция ЦБ для ответа жюри «что говорит регулятор». |
| 2 | http://www.cbr.ru/Content/Document/File/191354/report_28052026.pdf | Документ ЦБ от 28.05.2026 (предположительно итоги общественного обсуждения доклада). Нужны: точная фраза про то, что ИИ не освобождает финорганизацию от ответственности перед клиентом; планы по регулированию (мягкое/рамочное); есть ли слово «агент». | Мотив банка: ответственность остаётся на нём. |
| 3 | https://www.cbr.ru/press/event/?id=28102 | Пресс-релиз «Банк России назвал ключевые условия для дальнейшего развития ИИ на финансовом рынке». Нужны: дата, формулировки про доверие, данные, ответственность, следующие шаги. | То же. |
| 4 | https://www.garant.ru/products/ipo/prime/doc/414292607/ | Полный текст Методических рекомендаций № 3-МР от 16.06.2026. Нужны: номер и текст пункта про валидацию человеком результатов операций ИИ в автоматическом режиме (критически важные процессы); пункты про журналирование/регистрацию событий ИИ, защиту от манипуляции входными данными (prompt injection), использование внешних (сторонних) ИИ-сервисов; статус документа (рекомендательный). | Самая близкая к нашей идее позиция ЦБ: «подтверждение человеком» и «журнал». Нужны номера пунктов для цитирования. |
| 5 | https://www.garant.ru/products/ipo/prime/doc/414292597/ и https://www.consultant.ru/law/hotdocs/94506.html | Информация ЦБ от 16.06.2026 к 3-МР и обзор КонсультантПлюс. | Дублирование п. 4, короткая официальная формулировка. |
| 6 | https://www.consultant.ru/document/cons_doc_LAW_10148/ (39-ФЗ «О рынке ценных бумаг»), статьи 6.1 и 6.2 | Дословное определение индивидуальной инвестиционной рекомендации; условие про программы автоконсультирования и автоследования (аккредитация СРО); кто вправе давать ИИР. | Ответ «нужна ли лицензия слою». Сейчас уверенность 0.65. |
| 7 | https://base.garant.ru/72179742/daf75cc17d0d1b8b796480bc59f740b8/ | Указание ЦБ от 17.12.2018 № 5014-У, глава 3: требования к форме ИИР, явная пометка «это ИИР». | Граница между «информированием» и ИИР. |
| 8 | https://naufor.ru/tree.asp?n=27200&hk=20231127 | Базовый стандарт НАУФОР по инвестконсультированию (ред. с 18.05.2024): раздел про программы автоконсультирования/автоследования, порядок аккредитации, что считается ИИР, оговорки про информирование без рекомендации. | То же. |
| 9 | https://www.cbr.ru/registries/RSCI/ (точный адрес уточнить на cbr.ru → Реестры → инвестиционные советники) | Реестр инвестсоветников и, если есть, список аккредитованных программ автоконсультирования и автоследования. | Понять, есть ли уже «ИИ-советники» в реестре и как они оформлены. |
| 10 | https://developer.tbank.ru/invest/mcp | Страница T-Invest MCP. Есть локальная копия от 03.11.2026; нужно проверить, не изменился ли дисклеймер, и найти ссылку на «пользовательское соглашение» T-Invest API. | Актуальность дисклеймера. |
| 11 | Пользовательское соглашение T-Invest API (ссылка со страницы FAQ developer.tbank.ru; точный URL неизвестен) | Пункты: передача токена третьим лицам, ответственность за операции по токену, запрет ретрансляции, автоматизированная торговля. | Ключевое для вопроса «может ли сторонний слой держать токен». |
| 12 | FAQ T-Invest API на developer.tbank.ru (раздел «Ответы на частые вопросы») | Есть локальная копия; проверить актуальность фразы «только клиентам без права на ретрансляцию данных». | То же. |
| 13 | Сайт БКС (bcs.ru / broker.ru): страница MCP-сервера БКС и документ о рисках ИИ-агентов (URL неизвестен, найти через меню «API / ИИ-агенты») | Кто отвечает за убытки, запрет передачи токена, лимиты, подтверждение сделок, уровни доступа. | Сравнить с Т-Инвестициями: есть ли у конкурента лимиты/подтверждение на стороне брокера. |
| 14 | moex.com: раздел про алгоритмическую торговлю / торговые роботы (пробовал https://www.moex.com/s1375, адрес не уверен) | Есть ли регистрация алгоритмов/роботов, требования к брокерам по клиентским роботам, лимиты на сообщения, тарифы за избыточные заявки. | Аналог «пола из кода» на уровне биржи в РФ. |
| 15 | https://www.cnews.ru/news/line/2026-10-08_k_brokerskomu_schetu_v_sberinvestitsiyah | Новость CNews 08.10.2026 про СберИнвестиции. Нужны: это внешние (сторонние) агенты или свои; фраза про подтверждение каждой сделки; мгновенное отключение доступа; сроки. | Проверить противоречие с Reuters/Moscow Times. |
| 16 | https://finance.mail.ru/article/ekspert-rasskazal-naskolko-bezopasno-pozvolyat-ii-pokupat-akcii-za-vas-69227866/ | Статья «ИИ-агенты для брокерских счетов: как безопасно давать доступ». Нужны: кто эксперт, что говорит об ответственности за убытки и о позиции ЦБ, какие контроли советует (лимиты, read-only, подтверждение), что предлагают брокеры. | Российская экспертная позиция по нашей теме. |
| 17 | https://techora.ru/news/tsb-rf-izuchaet-ispolzovanie-ii-agentov-2026-09-29 и https://www1.ru/news/2026/09/29/ii-agenty-mogut-nacat-provodit-platezi-vmesto-celoveka.html (а лучше первоисточник Интерфакс) | Точная цитата Антона Степанова (ЦБ) 29.09.2026 про ИИ-агентов; площадка; есть ли что-то про брокерские счета и ответственность. | Единственное публичное слово ЦБ именно про «агентов». |
| 18 | https://finance.rambler.ru/business/56517390-ii-na-finansovom-rynke-zhdet-myagkoe-regulirovanie-i-sozdanie-doverennyh-platform-dlya-obmena-dannymi-tsb/ | Цитата ЦБ про мягкое регулирование и «ИИ не освобождает от ответственности»; название и дата документа, на который ссылаются. | Проверка E-33. |
| 19 | https://www.banki.ru/news/lenta/?id=11025048, https://iz.ru/2116700/2026-06-17/bank-rossii-opublikoval-rekomendatcii-po-bezopasnomu-ispolzovaniiu-ii-v-finansakh, https://d-russia.ru/opublikovany-rekomendatsii-tsentrobanka-po-bezopasnomu-ispolzovaniyu-ii-v-finansovoy-sfere.html | Пресса про 3-МР: как СМИ передают пункт про подтверждение человеком. | Второстепенно, для цитат в удобной форме. |
| 20 | https://sozd.duma.gov.ru и https://regulation.gov.ru (поиск по «искусственный интеллект», 2025–2026) | Есть ли законопроекты об ИИ (ответственность за вред от ИИ, регистрация ИИ-систем, ИИ-агенты), номер, стадия, дата. | Не искал из-за лимита; важно, если готовится закон об ответственности. |
| 21 | https://www.tbank.ru/invest/social/profile/VYACHESLAV_SCHAVA/d0d93183-db2e-4d70-a76a-b30ba9d92e16/ | Пост в Пульсе 17.06.2026 «Как крупнейшие банки и брокеры России внедряют ИИ в 2026». | Второстепенно: обзор, что у ВТБ/БКС/Сбера с агентами. |
