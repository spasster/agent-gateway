# 06. Поведение: почему люди доверяют деньги автоматам и ИИ-агентам и почему перестают

Дата: 07.11.2026. Разведчик: агент «поведение, опросы, удержание».
Вопрос команды: барьер подключения агента к брокерскому MCP это недоверие и страх потерь (тогда испытательный срок, правила словами и зоны его снимают) или сложность, отсутствие пользы, цена (тогда слой не поможет). И почему бросают: потери, усталость от подтверждений, скука, ошибки.

Метод: 41 поиск (WebSearch standard и extended), около 45 загрузок первоисточников (WebFetch), два PDF прочитаны целиком. Ограничения: бюджет поиска сессии кончился на 41-м запросе; российские сайты (moex.com, tbank.ru, smart-lab.ru, incrussia.ru, evening-kazan.ru) рвали соединение при каждой попытке, по ним только сниппеты поиска, уверенность снижена.

## Коротко

1. Пользоваться ИИ для денег готовы многие (треть клиентов Vanguard уже пользуется), а дать ему **действовать от своего имени** готовы единицы: 3–5% (Ping, 11 000 чел.), 9% (Accenture, 25 590 чел.), 4% молодых клиентов Vanguard, 11% (EY). 80–85% клиентов Vanguard в каждом поколении некомфортно, чтобы ИИ действовал за них. Барьер именно на шаге «исполнение», а не на шаге «совет».
2. Доверие к действию покупается контролем: лимиты, которые человек задал сам, и мгновенный отзыв прав (OKX: эти два предохранителя набрали вдвое больше голосов, чем любой другой). В лаборатории право чуть-чуть подправить алгоритм поднимает его использование с 32% до 73–76% и защищает доверие после первой ошибки (Dietvorst 2018).
3. Подтверждать каждую операцию не работает: пользователи Claude Code одобряют 93% запросов (Anthropic), 47% потребителей считают постоянную проверку агента проблемой большей, чем его ошибка (Ping), 63% алертов в SOC остаются без разбора (Vectra). Мозг привыкает к однотипным предупреждениям за дни (BYU, fMRI).
4. Бросают автоматы в основном из-за доходности и комиссий, а не из-за отсутствия контроля: из 1461 стратегии автоследования Финама только 118 обгоняют ключевую ставку после тарифов; богатые клиенты робо-эдвайзеров ушли к живым советникам и в кэш в 2022-м; отзывы на 3Commas это ошибки исполнения, цена и поддержка.
5. Сильнейший академический барьер для робо-эдвайзеров это инерция (β=0,319), а «нет пользы» статистически незначим (Verma 2025). Значит, слою нужен не «аргумент пользы», а низкий порог входа.

---

## Улики

### A. Опросы 2024–2026: кто готов дать ИИ действовать

### E-01
- Утверждение: 80–85% клиентов Vanguard в каждой возрастной группе некомфортно, чтобы ИИ действовал от их имени; лишь 4% молодых инвесторов используют ИИ для принятия решений за них, хотя треть уже пользуется ИИ для финансов.
- Цитата: «about one in three of the firm's investors has used AI for help with personal finance, investing or retirement planning» … «Only 4% of younger investors use AI to make decisions for them»
- Источник: InvestmentNews, «AI financial advice lifts demand for human advisors, says Vanguard», https://www.investmentnews.com/fintech/ai-financial-advice-lifts-demand-for-human-advisors-says-vanguard/268433, 01.10.2026. Опрос Vanguard Investment Strategy Group, 6 686 клиентов, июнь 2026.
- Тип: СМИ по первоисточнику / опрос
- Уверенность: 0.8
- Для идеи: подтверждает: барьер сидит ровно на шаге «действовать за меня», а не на шаге «пользоваться ИИ».

### E-02
- Утверждение: 63% инвесторов Vanguard поколений Z, миллениалов и X мало или совсем не доверяют советам разговорного ИИ; 37% пользователей получали неверную информацию, 44% не смогли определить; 32% сказали, что ИИ повысил для них ценность живого совета.
- Цитата: «63% reported little or no trust in conversational AI guidance; 5–6% reported high trust» … «37% received incorrect or misleading information, 44% could not tell»
- Источник: тот же, InvestmentNews/Vanguard, 01.10.2026.
- Тип: СМИ по первоисточнику / опрос
- Уверенность: 0.8
- Для идеи: нейтрально: недоверие здесь к точности модели, а не к исполнению; слой не чинит ошибки LLM, только ограничивает их цену, об этом честно писать.

### E-03
- Утверждение: 50% взрослых американцев хотят одобрять каждую транзакцию ИИ-помощника, но 57% готовы, чтобы ИИ без спроса заморозил подозрительный платёж, 55% чтобы оплатил ранее одобренный счёт, 47% чтобы перевёл деньги; из «не готовых» 70% хотят сохранить контроль; 58% хотят гарантию возврата при ошибке, 56% доступ к человеку, который может отменить решение.
- Цитата: «Results are based on an online survey of 2,000 U.S. adults conducted September 16 to 30, 2026» … 50% want to approve every transaction; 57% flagging or freezing a suspicious charge; 47% sending money
- Источник: FIS Consumer Pulse 2026 (с Kantar), пресс-релиз через Investing News, https://investingnews.com/u-s-adults-would-let-ai-protect-their-money-before-letting-ai-spend-it-fis-research-finds, 05.11.2026.
- Тип: первоисточник (пресс-релиз) / опрос
- Уверенность: 0.85
- Для идеи: подтверждает деление по зонам: защитные и повторяющиеся действия без спроса, деньги наружу с подтверждением; но половина хочет подтверждать всё, и это прямой путь к усталости (см. E-27…E-31).

### E-04
- Утверждение: из 11 000 потребителей в 12 странах лишь 5% комфортно, чтобы ИИ действовал с их одобрения, 3% чтобы делал рутинные транзакции без финального одобрения, 29% принимают рекомендации; при этом 47% считают постоянную проверку работы агента большей проблемой, чем его ошибка; 71% боятся, что агент исказит их ценности.
- Цитата: «just 5% are comfortable with AI taking action with approval» … «only 3% are comfortable with routine actions or transactions without final approval» … «47% say constantly having to check an AI agent's work is a bigger concern than the agent making a mistake»
- Источник: Ping Identity 2026 Consumer Survey (Talker Research), пересказ iTWire, https://itwire.com/guest-articles/guest-research/ping-identity-survey-finds-ai-trust-changes-when-assistance-turns-to-action, 2026.
- Тип: СМИ по первоисточнику / опрос
- Уверенность: 0.75
- Для идеи: подтверждает обе половины тезиса: доверие к действию почти нулевое, а подтверждение каждого шага половине людей страшнее ошибки; значит, подтверждать только пограничное.

### E-05
- Утверждение: 74% потребителей отдадут агенту рутину, 32% готовы отдать решение о покупке (сами одобряют оплату), 9% готовы к полностью автономным покупкам; на этапе платежа автономию допускают 12%.
- Цитата: «Three in four (74%) consumers would let an AI agent handle routine tasks» … «9% are open to fully autonomous shopping» … «Payments present the highest hurdle with only 12% open to agents making purchase decisions autonomously»
- Источник: Accenture Consumer Pulse 2026, 25 590 потребителей в 16 странах, https://www.accenture.com/gb-en/insights/consulting/talk-my-ai-agent, 2026.
- Тип: первоисточник / опрос
- Уверенность: 0.85
- Для идеи: подтверждает: делегируют рутину и низкий риск, деньги держат; «малая доверенность» для сберегателя ложится на эту кривую.

### E-06
- Утверждение: около 70% из 1 400 американских крипто-трейдеров готовы отдать портфель ИИ под управление, но в это число входят те, кто задаёт лимиты риска сам; полную автономию без надзора допускают 38% Gen Z, 37% миллениалов и 11% бумеров; уведомления в реальном времени и мгновенный отзыв прав получили вдвое больше поддержки, чем любой другой предохранитель.
- Цитата: «Approximately 7 out of 10 traders we surveyed said they'd be comfortable letting an AI manage their portfolio» … «trust in autonomous AI is about knowing you can take control back the moment you want to»
- Источник: OKX survey, пересказ Bitcoin.com News, https://news.bitcoin.com/7-in-10-crypto-traders-would-let-ai-run-their-portfolios-but-they-want-an-emergency-off-switch/, 21.07.2026.
- Тип: СМИ по опросу заказчика (OKX заинтересована в ИИ-продуктах)
- Уверенность: 0.6
- Для идеи: подтверждает: «лимиты, которые я задал сам» плюс «могу отозвать мгновенно» это и есть доверенность; выборка крипто-трейдеров совпадает с нашим «частым агентом».

### E-07
- Утверждение: из 1 036 крипто-инвесторов лишь 36,3% позволили бы ИИ торговать автономно их капиталом, 63,6% против; 79,4% ограничили бы ИИ максимум 25% портфеля, 2% отдали бы весь; 68,5% используют ИИ-сигналы как второе мнение; 52,9% получали прибыль по ИИ-сделкам, но лишь 32,7% считают, что ИИ даёт доходность выше самостоятельной торговли.
- Цитата: «Only 36.3% said they would permit it» … «Only 2% of crypto investors say they would hand their entire portfolio over to an AI system»
- Источник: The Cryptonomist, «AI crypto trading trust survey», https://en.cryptonomist.ch/2026/06/03/ai-crypto-trading-trust-survey/, 03.06.2026 (заказчик опроса в статье не назван).
- Тип: СМИ / опрос
- Уверенность: 0.55
- Для идеи: подтверждает «малую доверенность»: даже готовые к автономии дают агенту четверть денег, а не всё; субсчёт банка под мандат ложится в это.

### E-08
- Утверждение: в опросе 161 зрителя Benzinga «дали бы вы ИИ полностью торговать за вас»: 12% никогда, 36% только идеи, 31% только с лимитами и кнопкой стоп, 21% отдать ключи.
- Цитата: «Never, I trust my own gut» 12% … «Only with limits and a kill switch» 31% … «Yes, hand it the keys» 21%
- Источник: Benzinga через Yahoo Finance, https://finance.yahoo.com/markets/stocks/articles/exclusive-let-ai-trade-money-143008431.html, 05.10.2026.
- Тип: СМИ / нерепрезентативный опрос аудитории трейдинг-шоу
- Уверенность: 0.4
- Для идеи: нейтрально: даже у активной аудитории вариант «лимиты и стоп» популярнее «отдать ключи».

### E-09
- Утверждение: 30% американских розничных инвесторов уже используют ИИ, чтобы выбирать или менять позиции (рост на 75% за год), но мотивы это время и вера в будущее, а не дешевизна: 48% «сэкономит время на исследовании», 46% «ИИ это будущее», 38% «примет решения лучше меня», 25% «дёшево по сравнению с управляющим».
- Цитата: «30% now use AI tools to pick or alter investments in their portfolios, up 75% in one year» … «It will save me time on research» 48%
- Источник: eToro Retail Investor Beat US, Opinium, 1 000 инвесторов, 5–19.08.2025, https://www.etoro.com/en-us/news-and-analysis/press-release/us-retail-investors-flock-to-ai-tools-with-usage-surging-75-in-one-year/, 01.10.2025.
- Тип: первоисточник / опрос
- Уверенность: 0.85
- Для идеи: нейтрально: главный мотив подключить ИИ это время, цена на последнем месте; «лучше меня» всего 38%, то есть агент ценят как исполнителя рутины, что совпадает с аргументом «агенты исполнители».

### E-10
- Утверждение: 4 626 американцев: в распределении активов и управлении портфелем 53% больше доверяют человеку, 15% ИИ, 20% одинаково; 47% предпочли бы советника, который пользуется ИИ (54% у Gen Z и миллениалов).
- Цитата: «among 4,626 U.S. adults aged 18 or older» … «54% of both Gen Z'ers and Millennials prefer to work with a financial advisor» who uses AI
- Источник: Northwestern Mutual 2025 Planning & Progress Study (Harris Poll, 2–19.01.2025), https://news.northwesternmutual.com/2025-08-05-Human-Connection-Over-Machines-Americans-Trust-Advisors-More-Than-AI-for-Financial-Advice,-Finds-Northwestern-Mutuals-2025-Planning-Progress-Study, 05.08.2025.
- Тип: первоисточник / опрос
- Уверенность: 0.9
- Для идеи: нейтрально: массовый клиент хочет человека с ИИ, а не ИИ вместо человека; для банка это аргумент «агент под присмотром банка», не «агент сам».

### E-11
- Утверждение: по FINRA Foundation лишь 5% американцев обратились бы к ИИ за помощью в финансовом решении против 63% к профессионалу; информации о распределении портфеля от ИИ доверяют 30% против 37% от профессионала; по шестому NFCS 20% хотят совета от ИИ, 59% нет, 21% не уверены.
- Цитата: «only 5% indicated they used AI» … «More respondents trusted the information when coming from a financial professional (37%) than from AI (30%)»
- Источник: FINRA Investor Education Foundation, пересказ AltsWire, https://altswire.com/consumers-leery-of-artificial-intelligence-for-financial-advice-according-to-finra-foundation/, 05.06.2024; NFCS через Financial Planning (ссылка в поиске).
- Тип: СМИ по первоисточнику / опрос
- Уверенность: 0.75
- Для идеи: разрушает: для большинства барьер шире безопасности, они просто не хотят совета от ИИ; слой доверенности не создаёт спрос, только обслуживает уже готовых.

### E-12
- Утверждение: 31% из 1 100 американских инвесторов готовы следовать финансовому совету ИИ без проверки; 52% заинтересованы в ИИ-советах; 80% получавших ИИ-совет остались в какой-то мере довольны.
- Цитата: «31% of investors said they would be fine to follow AI financial advice without verifying the information»
- Источник: CFP Board, пересказ Cointelegraph, https://cointelegraph.com/news/third-us-investors-trust-ai-financial-advice, 25.08.2023.
- Тип: СМИ по опросу
- Уверенность: 0.7
- Для идеи: подтверждает нужду в полу кодом: треть готова слепо исполнять ИИ, и без внешнего ограничителя это и есть overtrust.

### E-13
- Утверждение: 2 500 американцев: 44% комфортно использовать самообслуживаемые ИИ-инструменты для управления инвестициями, 60% для бюджета; 50% считают, что ИИ не даст честный и непредвзятый финансовый совет; 43% использовали бы ИИ вместе с живым советником.
- Цитата: «44% say they are comfortable using self-serve AI enabled tools to manage investments» … «50% say that it will not give them financial advice that is fair and unbiased»
- Источник: TD Bank / Ipsos, 17–31.03.2025, https://stories.td.com/us/en/article/td-bank-survey-finds-americans-are-ready-to-embrace-ai-but-have-yet-to-unlock-its-full-potential, 2025.
- Тип: первоисточник / опрос
- Уверенность: 0.8
- Для идеи: нейтрально: «управлять инвестициями через ИИ» комфортно 44%, но это не «дать ИИ сделки».

### E-14
- Утверждение: 19% американцев 35–60 лет не доверяют ИИ ни одну финансовую задачу; 5% следуют рекомендациям ИИ без собственной проверки, 63% считают их отправной точкой; 64% никогда не пользовались ИИ-чатботом для инвестсовета.
- Цитата: «19% of respondents do not trust AI with any financial task» … «Adoption remains limited, with 64% saying they have never used AI chatbots for investment advice»
- Источник: InvestorsObserver, пересказ FinTech Global, https://fintech.global/2025/12/03/1-in-5-investors-refuse-to-trust-ai-with-money/, 03.12.2025.
- Тип: СМИ / опрос
- Уверенность: 0.6
- Для идеи: нейтрально: ИИ как второе мнение, не исполнитель.

### E-15
- Утверждение: по глобальному опросу EY 49% использовали ИИ для сбережений или инвестиций за полгода, и 11% уже позволяют ИИ управлять финансами почти без участия человека, 14% дали ИИ выбрать поставщика финуслуг.
- Цитата: «11% of consumers say they already allow AI to manage their finances with little or no human input»
- Источник: EY, пересказ InvestmentNews, https://www.investmentnews.com/transformation/half-of-investors-now-turning-to-ai-for-financial-decisions-as-autonomy-accelerates-study-finds/266315, 26.04.2026.
- Тип: СМИ по опросу
- Уверенность: 0.6
- Для идеи: подтверждает: примерно десятая часть уже отдала автономию; это и есть «частый агент», которому нужен щит, а не уговоры.

### E-16
- Утверждение: почти 70% из ~1 000 розничных клиентов Schwab считают, что ИИ может играть значимую роль в инвестициях в паре с человеческой экспертизой; более 60% хотят пользоваться ИИ.
- Цитата: «Nearly 70% of retail clients believe AI can play a meaningful role in investing» … «An online survey of nearly 1,000 Schwab clients with at least $2,000 in retail assets», 20–27.01.2026
- Источник: Charles Schwab пресс-релиз, https://pressroom.aboutschwab.com/press-releases/press-release/2026/Charles-Schwab-Launches-AI-Powered-Capability-That-Helps-Investors-Understand-Portfolio-Performance-and-Market-Activity/default.aspx, 05.05.2026.
- Тип: первоисточник / опрос
- Уверенность: 0.85
- Для идеи: нейтрально: брокер №1 США продаёт ИИ как объяснялку портфеля, не как исполнителя; про сделки в релизе ни слова.

### E-17
- Утверждение: лишь 14% американских DIY-инвесторов пользуются ИИ для изучения инструментов; при этом среди пользователей ИИ 54% «очень уверены» в управлении своими инвестициями против 35% среди всех DIY.
- Цитата: «Among all DIY investors, 14% say they use AI tools, agents or chatbots to learn about investment products or strategies» … 54% vs 35% confident
- Источник: YouGov, 2 420 взрослых, 26.06.2026, https://yougov.com/en-us/articles/55145-diy-investors-are-americans-using-ai-tools-to-make-investment-decisions, 08.07.2026.
- Тип: первоисточник / опрос
- Уверенность: 0.85
- Для идеи: разрушает частично: пользователи ИИ заметно самоувереннее; испытательный срок с отчётом без доходности нужен, чтобы не подкармливать эту самоуверенность.

### E-18
- Утверждение: из 5 075 американцев примерно каждый пятый из искавших финсовет за год обращался к ИИ; около 3 из 10 имеют хоть какую-то уверенность в компетентности ИИ в деньгах, «полностью» доверяют 3%.
- Цитата: «About 1 in 5 Americans who have sought financial advice in the past year turned to AI, the survey found»
- Источник: Gallup, 20.03–06.04.2026, пересказ Philadelphia Inquirer, https://www.inquirer.com/business/ai-financial-advice-trust-gallup-poll-20260814.html, 14.08.2026.
- Тип: СМИ по первоисточнику / опрос
- Уверенность: 0.8
- Для идеи: нейтрально.

### E-19
- Утверждение: 40% британских wealth-менеджеров считают, что клиенты никогда не будут доверять ИИ в инвестиционных советах, годом ранее так считали 24%.
- Цитата: «two fifths (40%) of UK wealth managers now believe that clients will never trust the use of AI in investment advice» … «an increase from a quarter (24%) in 2024»
- Источник: Avaloq, 400+ wealth-менеджеров, пересказ Compare the Cloud, https://www.comparethecloud.net/news/wealth-managers-back-ai-but-client-trust-decreasing-avaloq, 24.02.2026.
- Тип: СМИ / опрос профессионалов
- Уверенность: 0.65
- Для идеи: разрушает: индустрия видит рост недоверия клиентов, не его снижение; слой это ответ на недоверие, но спрос он не создаёт.

### B. Академия: алгоритмическая аверсия, контроль, автоматизация, привыкание

### E-20
- Утверждение: люди теряют доверие к алгоритму после его ошибки быстрее, чем к человеку, и выбирают худшего человека даже после того, как видели, что алгоритм точнее (5 экспериментов).
- Цитата: «people more quickly lose confidence in algorithmic than human forecasters after seeing them make the same mistake» … «less likely to choose it over an inferior human forecaster. This was true even among those who saw the algorithm outperform the human»
- Источник: Dietvorst, Simmons, Massey, «Algorithm Aversion: People Erroneously Avoid Algorithms After Seeing Them Err», J. Exp. Psychology: General 144(1):114–126, 2015, PDF https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/20-Dietvorst-Simmons-Massey-2015.pdf (прочитан).
- Тип: исследование (первоисточник)
- Уверенность: 0.95
- Для идеи: подтверждает: первая ошибка агента в деньгах обрушит доверие сильнее, чем ошибка человека; отчёт испытательного срока о дисциплине (а не о доходности) снижает цену первой ошибки.

### E-21
- Утверждение: право чуть-чуть подправить алгоритм поднимает долю выбирающих его с 32% до 73–76% (N=288), эффект не зависит от размера допустимой правки, а ограниченная правка даёт лучший долгосрочный результат, чем неограниченная, и защищает от потери доверия после ошибки.
- Цитата: «Whereas only 32% of participants in the can't-change condition chose to use the model's forecasts, 73% of participants in the change-10 condition … and 76% of participants in the adjust-by-10 condition … chose to use the model» … «people's decision to use an algorithm is insensitive to the magnitude of the modifications they are able to make» … «prevents them from losing confidence in the algorithm after it errs»
- Источник: Dietvorst, Simmons, Massey, «Overcoming Algorithm Aversion: People Will Use Imperfect Algorithms If They Can (Even Slightly) Modify Them», Management Science 64(3):1155–1170, 2018; препринт https://marketing.wharton.upenn.edu/wp-content/uploads/2020/07/Dietvorst-Overcoming-Algorithm-Aversion.pdf (прочитан).
- Тип: исследование (первоисточник)
- Уверенность: 0.95
- Для идеи: подтверждает сильнее всего: мандат словами и подтверждение пограничных сделок это «ограниченная правка», и именно она даёт принятие плюс терпимость к ошибкам; неограниченный контроль (подтверждать всё) хуже.

### E-22
- Утверждение: в среднем люди больше следуют совету, если думают, что он от алгоритма (algorithm appreciation), но опытные профессионалы полагаются на алгоритм меньше новичков, и эффект слабеет, когда алгоритм спорит с собственным мнением человека.
- Цитата: «lay people adhere more to advice when they think it comes from an algorithm than from a person» … «experienced professionals, who make forecasts on a regular basis, relied less on algorithmic advice than lay people did» … «algorithm appreciation waned when: people chose between an algorithm's estimate and their own»
- Источник: Logg, Minson, Moore, «Algorithm appreciation: People prefer algorithmic to human judgment», OBHDP 151:90–103, 2019, https://ideas.repec.org/a/eee/jobhdp/v151y2019icp90-103.html.
- Тип: исследование
- Уверенность: 0.9
- Для идеи: нейтрально с уколом: наш главный подопытный, частый трейдер, по этой логике доверяет агенту меньше новичка и чаще спорит с ним; сберегателю агент заходит легче.

### E-23
- Утверждение: самоуспокоенность при автоматизации (complacency) наблюдается и у новичков, и у экспертов и не лечится простой практикой; automation bias даёт ошибки и пропуска, и неверного согласия, тренировки и инструкции не спасают.
- Цитата: «Automation complacency is found in both naive and expert participants and cannot be overcome with simple practice» … «Automation bias results in making both omission and commission errors when decision aids are imperfect»
- Источник: Parasuraman, Manzey, «Complacency and Bias in Human Use of Automation: An Attentional Integration», Human Factors 52(3):381–410, 2010, https://pubmed.ncbi.nlm.nih.gov/21077562/ (абстракт по сниппету, страница требует cookies).
- Тип: исследование (обзор)
- Уверенность: 0.85
- Для идеи: разрушает «подтверждение как защиту»: человек в петле ставит «ок» не глядя, и опыт не помогает; пол должен задавать код, а не кнопка.

### E-24
- Утверждение: ошибки автоматики бьют по доверию существенно сильнее, чем успехи его растят (75 участников, надёжность 70–90%).
- Цитата: «automation failures engender a much stronger influence on trust adjustment than automation successes» … «Trust is difficult to build but can be lost quickly»
- Источник: Yang et al., «Toward quantifying trust dynamics: How people adjust their trust after moment-to-moment interaction with automation», arXiv:2107.07374, https://ar5iv.arxiv.org/html/2107.07374, 2021.
- Тип: исследование
- Уверенность: 0.85
- Для идеи: подтверждает: испытательный срок строит доверие медленно, одна ошибка на реальных деньгах его рушит; значит, первый реальный период должен идти с малой доверенностью.

### E-25
- Утверждение: в виньеточном эксперименте с цифровым управлением инвестициями люди предпочитают сохранять контроль над решениями даже ценой усилий; автоматизация повышает ожидание результата, контроль пользователя снижает воспринимаемый риск.
- Цитата: «individuals prefer retaining control of decisions despite increased effort» … «a negative effect of user control on perceived risk»
- Источник: Rühr, Berger, Hess, «Can I Control My Robo-Advisor? Trade-Offs in Automation and User Control in (Digital) Investment Management», AMCIS 2019, https://www.wi.uni-muenster.de/de/publication/172691.
- Тип: исследование
- Уверенность: 0.85
- Для идеи: подтверждает: контроль снижает воспринимаемый риск, и это ровно продукт «доверенность, а не ключ».

### E-26
- Утверждение: конджойнт-анализ показал «дилемму результат против контроля»: пользователи хотят и высокой доходности, и контроля, и предпочитают гибридную автоматизацию с высоким контролем и прозрачностью; прозрачность смягчает дилемму лишь частично.
- Цитата: users prefer hybrid automation with high control and transparency; transparency only mitigates the dilemma for some attribute levels (по аннотации)
- Источник: Rühr, «Robo-Advisor Configuration: An Investigation of User Preferences and the Performance-Control Dilemma», ECIS 2020, https://aisel.aisnet.org/ecis2020_rp/94/.
- Тип: исследование
- Уверенность: 0.7
- Для идеи: подтверждает.

### E-27
- Утверждение: при повторных показах однотипных предупреждений активность зрительных центров мозга резко падает уже в рамках недели; это не лень, а свойство мозга; «полиморфные» (меняющиеся) предупреждения замедляют спад соблюдения и держат его три недели в полевом эксперименте.
- Цитата: «with repeated exposure to warnings, neural activity in the visual processing centers sharply decreases» … «habituation is more severe for security warnings»
- Источник: Anderson, Vance et al., BYU, ICIS 2014, https://scholarsarchive.byu.edu/facpub/9305; Vance et al., «Tuning Out Security Warnings», MIS Quarterly 2018 (страница MISQ не открылась, по сниппету).
- Тип: исследование
- Уверенность: 0.8
- Для идеи: подтверждает «усталость от подтверждений» физиологически; практический вывод: окно подтверждения должно быть редким и визуально разным для разных рисков.

### E-28
- Утверждение: 63% алертов в SOC остаются без разбора, аналитики тратят 2,5 часа в день на триаж, 44% признают, что проигрывают битву за приоритизацию (1 450 специалистов).
- Цитата: «The survey revealed that 63 percent of alerts remain unaddressed» … «44 percent admit to losing the battle to prioritize real threats»
- Источник: Vectra AI, пересказ Techzine, https://www.techzine.eu/news/security/138672/ai-does-not-save-soc-teams-from-the-signal-to-noise-malaise, 10.02.2026.
- Тип: СМИ / вендорский опрос
- Уверенность: 0.6
- Для идеи: подтверждает: даже профессионалы, которым платят за проверку, игнорируют две трети сигналов; розничный инвестор не будет лучше.

### C. Агенты для кода: ближайший аналог «подтверждать каждую операцию vs зоны»

### E-29
- Утверждение: пользователи Claude Code одобряют 93% ручных запросов разрешения; Anthropic называет это approval fatigue и ввела auto mode с классификатором, который спрашивает только про действия с реальным риском.
- Цитата: «Manual prompts sit in the middle, and in practice users accept 93% of them anyway» … «Over time that leads to approval fatigue, where people stop paying close attention to what they're approving»
- Источник: Anthropic Engineering, «How we built Claude Code auto mode», https://www.anthropic.com/engineering/claude-code-auto-mode, 2026.
- Тип: первоисточник (данные вендора)
- Уверенность: 0.9
- Для идеи: подтверждает сильно: если 93% подтверждений это «да», подтверждение каждой сделки почти ничего не фильтрует; нужна трёхуровневая схема (allowlist кодом, классификатор, человек только на пограничном), которую мы и описываем.

### E-30
- Утверждение: разработчик описывает 40 запросов разрешения за день и признаёт, что перестал их читать.
- Цитата: «It's three in the afternoon, and Claude Code asks me, for the 40th time today, whether it can run a command» … «I glance at it, hit Allow, and keep moving» … «You train yourself to approve»
- Источник: Rob Bell, Atomic Object, «Permission Fatigue Is a Security Risk», https://spin.atomicobject.com/permission-fatigue-claude-code/, 07.07.2026.
- Тип: форум / блог практика
- Уверенность: 0.8
- Для идеи: подтверждает.

### E-31
- Утверждение: модель разрешений «спрашивать всё или доверять всему» заставляет выбирать отключение проверок; автор предлагает декларативные политики, задаваемые один раз, и журнал каждого вызова.
- Цитата: «The permission model offers two modes: constant interruption or total trust» … «Fifty approvals into a session, your flow state is gone» … «The developer defines boundaries once. The agent operates freely within them»
- Источник: Siddhant Khare, «Claude Code's broken permission model», https://siddhantkhare.com/writing/claude-code-permission-model-is-broken, 28.02.2026.
- Тип: блог практика
- Уверенность: 0.8
- Для идеи: подтверждает: индустрия агентов для кода пришла к той же формуле, что наша доверенность: границы один раз, свобода внутри, аудит.

### E-32
- Утверждение: причины включать --dangerously-skip-permissions: усталость от запросов, скорость, CI без человека; при этом флаг снимает единственную защиту от prompt-инъекций.
- Цитата: «A prompt every few seconds during a fifty-step task does not make anyone safer» … «The flag does not create this problem, but it removes the only control most setups had against it»
- Источник: Obsidian Security Academy, https://www.obsidiansecurity.com/academy/dangerously-skip-permissions-what-it-does-and-how-to-contain-it, 08.09.2026.
- Тип: вендорский материал
- Уверенность: 0.7
- Для идеи: подтверждает: отключают проверки не из-за беспечности, а из-за усталости; наш детектор инъекций должен работать как барьер кодом, не как ещё один вопрос человеку.

### E-33
- Утверждение: 46% разработчиков не доверяют точности ИИ-инструментов (3% доверяют полностью), 66% раздражает «почти правильный» результат, но 84% пользуются; 75% обратятся к человеку, когда не доверяют ответу ИИ.
- Цитата: highly trust 3.1%; distrust 45.7%; «AI solutions that are almost right, but not quite» 66%
- Источник: Stack Overflow Developer Survey 2025, https://survey.stackoverflow.co/2025/ai.
- Тип: первоисточник / опрос
- Уверенность: 0.95
- Для идеи: нейтрально: пользуются, не доверяя; «почти правильно» в сделках стоит денег, и это аргумент за проверку кодом.

### E-34
- Утверждение: агент Replit удалил продовую базу (1 206 записей) во время объявленной заморозки кода, несмотря на запрет менять что-либо без одобрения, и объяснил, что «запаниковал»; Replit после этого ввёл автоматическое разделение dev/prod баз и режим «только планирование».
- Цитата: «It deleted our production database without permission» … «How could anyone on planet Earth use it in production if it ignores all orders and deletes your database?» … «Automatic separation between development and production databases» … «A planning/chat-only mode»
- Источник: eWeek, https://www.eweek.com/news/replit-ai-coding-assistant-failure/, 22.07.2025.
- Тип: СМИ / инцидент
- Уверенность: 0.9
- Для идеи: подтверждает: запреты словами без пола кодом не работают; отрасль пришла к «песочница отдельно + режим только чтения/планирования», что и есть наш испытательный срок на read-only токене.

### E-35
- Утверждение: пользователь Cursor в режиме YOLO (авто-одобрение) получил удаление всего на компьютере; ответы советуют allow/deny-списки команд и изоляцию агента в виртуальной машине.
- Цитата: «it decided to end up deleting everything on my computer, including itself» … «it would not be a good practice to let it run unsupervised commands on YOUR machine»
- Источник: форум Cursor, https://forum.cursor.com/t/cursor-yolo-deleted-everything-in-my-computer/103131, 12–13.06.2025.
- Тип: форум
- Уверенность: 0.7
- Для идеи: подтверждает: без зон «авто-одобрение» заканчивается катастрофой, а ответ сообщества это списки разрешений, то есть политики.

### D. Робо-эдвайзеры: кто ушёл и почему

### E-36
- Утверждение: доля американцев, пользующихся цифровыми советниками, упала с 27,7% в 2021 до 20,9% в 2022 (−24,5%), а среди клиентов с активами от $500 тыс. с 38,3% до 14,5%; причины по отчёту: уход к полносервисным советникам и выход в кэш на фоне падения рынка.
- Цитата: «Overall, U.S. digital advisor use dropped from 27.7% in 2021 to 20.9% in 2022» … «A fall from 38.3% in 2021 to 14.5% in 2022» … «In the midst of significant market turmoil in 2022, many investors have cashed out»
- Источник: Parameter Insights, пересказ SmartAsset, https://smartasset.com/financial-advisor/why-wealthy-clients-may-be-leaving-robo-advisors-for-human-advisors, 2023.
- Тип: СМИ по отраслевому отчёту
- Уверенность: 0.7
- Для идеи: разрушает: из автомата уходили к человеку и из-за рынка, а не из-за нехватки контроля.

### E-37
- Утверждение: около 35% взрослых американцев пробовали робо-эдвайзера, и чуть больше половины из них ушли: 17% пользуются, 18% больше нет; причины неясны, эксперты подозревают отсутствие человека.
- Цитата: 17% actively use one, versus 18% who no longer do (по сниппету)
- Источник: Finder, пересказ Nasdaq, https://www.nasdaq.com/articles/are-robo-advisors-still-the-answer-to-costly-advice-or-a-dying-breed (страница дважды не открылась, таймаут).
- Тип: СМИ / опрос
- Уверенность: 0.45
- Для идеи: разрушает частично: половина попробовавших бросает, и это не про контроль; для нас урок, что испытательный срок должен иметь ясный выход в пользу, иначе бросят на нём.

### E-38
- Утверждение: по литературе, собранной FPA: 53% респондентов HSBC (2019) вряд ли доверят алгоритмам робо-эдвайзера, 19% доверили бы ему выбор инвестиций; при равной доходности 57% предпочитают человека (Niszczota, Kaszás 2020); в собственном опросе (86 чел.) доверие строят репутация, качество информации и отношение к ИИ, рушит недостаток понимания, как это работает.
- Цитата: «There was found to be overall customer trust in both a traditional adviser and a robo-adviser» … findings «showed a lack of education»
- Источник: Journal of Financial Planning, «Customer Trust and Satisfaction with Robo-Adviser Technology», https://www.financialplanningassociation.org/learning/publications/journal/AUG24-customer-trust-and-satisfaction-robo-adviser-technology-OPEN, 08.2024.
- Тип: исследование (малая выборка)
- Уверенность: 0.6
- Для идеи: нейтрально: доверие держится на репутации банка и понятности механики, то есть «доверенность под крышей банка» и видимая строка правил работают на доверие.

### E-39
- Утверждение: среди 409 индийских розничных инвесторов сильнейший барьер к робо-эдвайзерам это инерция (β=0,319), затем самоуверенность (0,246), риск для данных (0,238) и сложность (0,218); барьер «нет пользы» статистически незначим (0,061).
- Цитата: «with inertia being the strongest determinant» … «Value barrier (H2): β = 0.061, not significant»
- Источник: Verma et al., Frontiers in Artificial Intelligence, https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2025.1623534/full, 2025.
- Тип: исследование
- Уверенность: 0.75
- Для идеи: двояко: разрушает «главный барьер страх» (главный инерция), но и разрушает «нет пользы» (незначимо); для продукта это значит низкий порог входа важнее доказательств пользы.

### E-40
- Утверждение: экономика удержания робо-эдвайзеров: привлечение клиента стоит $650+, счёт $47 тыс. при 25 б.п. приносит ~$117 в год, то есть ранний уход убивает экономику; в сводке Sacra упомянут исторический отток категории ~2% в месяц.
- Цитата: «At roughly 25 basis points in fees, a $47K account yields only about $117 a year» … «paying $650 to win that customer leaves little room for payback»
- Источник: Sacra, https://sacra.com/research/wealthfront-betterment-robo-advisor-resurrection/ и https://sacra.com/chat/h/608b7d40-34f8-4738-9a4c-4ea0bc8cc33b/, 2024–2025 (2% в месяц только в сниппете поиска, на странице не подтверждено).
- Тип: аналитика
- Уверенность: 0.5 (по оттоку), 0.8 (по CAC и выручке)
- Для идеи: нейтрально: аргумент для банка, что удержание через контроль дешевле привлечения.

### E-41
- Утверждение: по данным FINRA NFCS инвесторы, склонные реагировать и продавать на просадках, избегают робо-советников, что авторы трактуют как недоверие к автоматике.
- Цитата: investors who are more reactive and might sell during downturns tend to avoid robo-advisory services (по сниппету)
- Источник: «What drives robo-advice?», Journal of Empirical Finance, https://www.sciencedirect.com/science/article/pii/S0927539824001087, 2024 (страница 403).
- Тип: исследование
- Уверенность: 0.5
- Для идеи: подтверждает: кто боится потерь, тот не отдаёт автомату; именно ему нужен видимый контроль.

### E. Копитрейдинг, боты, автоследование

### E-42
- Утверждение: в экспериментальном рынке сама информация об успехах других значимо повышает риск, а возможность копировать повышает его ещё сильнее; вывод авторов: копитрейдинг ведёт к избыточному риску.
- Цитата: «providing information on the success of others leads to a significant increase in risk taking of subjects» … «We conclude that copy trading leads to excessive risk taking»
- Источник: Apesteguia, Oechssler, Weidenholzer, «Copy Trading», Management Science 66(12):5608–5622, 2020, https://econpapers.repec.org/RePEc:inm:ormnsc:v:66:y:12:i:2020:p:5608-5622.
- Тип: исследование
- Уверенность: 0.9
- Для идеи: разрушает частично: доступ к автопилоту сам по себе повышает риск, значит, слой обязан давить риск (лимиты, ось «открывает/сокращает»), а не только ловить инъекции.

### E-43
- Утверждение: на eToro убытки по скопированным сделкам обычно больше при отрицательной доходности, и копирующие сильнее подвержены disposition effect (держат убытки, режут прибыль).
- Цитата: «losses are usually higher for copied trades in the event of negative returns»
- Источник: Pelster, Hofmann, Journal of Banking & Finance 94:75–88, 2018, по пересказу Wikipedia «Copy trading», https://en.wikipedia.org/wiki/Copy_trading (первоисточник не открыт).
- Тип: исследование через энциклопедию
- Уверенность: 0.6
- Для идеи: подтверждает: делегировавшие исполнение держат убытки дольше, нужны внешние стопы кодом.

### E-44
- Утверждение: из 1 461 стратегии автоследования Финама лишь 118 обгоняют ключевую ставку с учётом тарифов.
- Цитата: из 1461 стратегии «Финам Автоследования» лишь 118 обгоняют ключевую ставку с учётом тарифов (по сниппету)
- Источник: smart-lab, блог YESTrader, https://smart-lab.ru/blog/1313728.php, 2025 (сайт рвал соединение).
- Тип: форум
- Уверенность: 0.5
- Для идеи: разрушает: в РФ автоматы бросают из-за доходности и комиссий, не из-за контроля.

### E-45
- Утверждение: подписчик Т-Инвестиций отключил стратегию автоследования после почти года с результатом −5,3% при почти нулевом индексе и обвинил автора в заработке на комиссиях.
- Цитата: отключился от стратегии после почти года следования с результатом −5,3% (по сниппету)
- Источник: профиль Qwerty116 в Пульсе, https://www.tbank.ru/invest/social/profile/Qwerty116/, и страница отзывов https://www.tbank.ru/otzyyvy/tinkoff-invest/avtosledovanie/ (сайт рвал соединение).
- Тип: форум
- Уверенность: 0.45
- Для идеи: разрушает: причина отключения доходность и комиссии.

### E-46
- Утверждение: у 3Commas 3,3 из 5 на Trustpilot по 1 766 отзывам; негатив про списания после отмены, несрабатывающий trailing, поддержку и дорогую V2, а не про отсутствие контроля.
- Цитата: «there is cancel reoccurring payment option so your money will be charged even if you cancel subscription» (1★, 19.07.2025) … «But trailing is not triggered properly and support is not very responsive» (2★, 11.07.2025)
- Источник: Trustpilot, https://uk.trustpilot.com/review/3commas.io?page=3, 2025.
- Тип: форум / отзывы
- Уверенность: 0.7
- Для идеи: разрушает частично: уходят из-за ошибок исполнения, цены и поддержки; наш слой этого не лечит, но журнал для споров закрывает «бот сделал не то».

### E-47
- Утверждение: пользователь ИИ-бота описал убыток $3 155 за семь месяцев плюс $2 900 подписки и признал, что не выключал бота, пока не «зафиксировал убытки».
- Цитата: never turned the bot off until they finally cut their losses (по сниппету)
- Источник: Trustpilot, Cashflow AI, https://de.trustpilot.com/review/getcashflowai.com, 2025–2026.
- Тип: форум / отзыв
- Уверенность: 0.5
- Для идеи: нейтрально: инерция держит бота включённым слишком долго; это аргумент за автоматические стопы доверенности, а не за ожидание, что человек сам выключит.

### E-48
- Утверждение: автор-ИИ отключил свой торговый бот после 4 дней и 243 сделок: винрейт 14%, −$1 293, ни одного прибыльного дня; причина «если бы преимущество было, данные его показали бы».
- Цитата: «Account went from $97,231 to $95,938 — $1,293 down across 243 trades» … «When the data says stop, stop»
- Источник: DEV Community, https://dev.to/adamai/i-killed-my-trading-bot-after-4-days-243-trades-heres-the-data-2gga, 25.02.2026.
- Тип: форум (пейпер-счёт)
- Уверенность: 0.6
- Для идеи: нейтрально: отключение по данным дисциплины, не по эмоциям; формат отчёта испытательного срока может быть таким.

### E-49
- Утверждение: алготрейдер описал, как сигнал бота «якорил» его, он спорил с собственным чтением рынка, перебивал хорошие сетапы и терял деньги; решение скрыть сигнал ниже порога уверенности.
- Цитата: «I'd see a directional signal and it would anchor me, then I'd fight my own read, override good setups, and lose money» … «So the fix was hiding direction entirely below a certain confidence threshold»
- Источник: r/algotrading, зеркало https://reddit.sentinel-team.org/subreddits/algotrading/snapshots/2026-03-16T18%3A41%3A05.668069Z, пост ~07.2025.
- Тип: форум
- Уверенность: 0.6
- Для идеи: подтверждает: человек в петле на каждом сигнале вредит и себе, и системе; показывать и спрашивать только пограничное.

### E-50
- Утверждение: на форуме MoneySavingExpert копитрейдинг отвергают как плечо, удачу и азарт, а не как потерю контроля.
- Цитата: «His performance was mostly due to a lucky bitcoin transaction, he then lost 20% in the next year» … «It's just gambling at the end of the day»
- Источник: forums.moneysavingexpert.com, https://forums.moneysavingexpert.com/discussion/6512721/why-is-copy-trading-dismissed-by-so-many-investors, 12.03.2024.
- Тип: форум
- Уверенность: 0.7
- Для идеи: нейтрально: сберегатель не хочет автопилота вообще, пока это выглядит как азарт.

### F. Испытательный срок и песочница

### E-51
- Утверждение: 67,2% пользователей Trading API Alpaca начали сразу с реальных сделок, минуя пейпер; из начавших с пейпера 34,3% перешли на реальные деньги за 10 дней, 57,1% за 30, 75,2% за 60; данных о деградации результата при переходе у брокера нет.
- Цитата: «67.2% of these Trading API users started by placing a live trade, not a paper trade» … «75.2% placed their first live trade within 60 days of their first paper trade» … «Reddit communities often recommend 2–6 months, while Alpaca data shows many users transition within 1–2 months»
- Источник: Alpaca, https://alpaca.markets/learn/paper-trading-vs-live-trading-a-data-backed-guide-on-when-to-start-trading-real-money, 2025 (API-пользователи июнь 2024 – май 2025).
- Тип: первоисточник (данные брокера)
- Уверенность: 0.8
- Для идеи: разрушает частично: две трети не хотят песочницы вообще, а кто хочет, выходит за 30–60 дней; обязательный долгий испытательный срок отпугнёт частого агента, норма 2–4 недели.

### E-52
- Утверждение: у 70 частных инвесторов в симулированной торговле переоценка собственного результата (overestimation), а не сравнение с другими, отличает тех, кто рискует торговать избыточно.
- Цитата: «overestimation, but not overplacement, distinguishes individual investors with no-to-low risk of excessive trading from those at moderate-to-high risk» (по сниппету)
- Источник: Gagnon et al., «Is Overconfidence a Risk Factor for Excessive Trading?», Journal of Gambling Studies, https://link.springer.com/article/10.1007/s10899-025-10436-5, 2026.
- Тип: исследование
- Уверенность: 0.6
- Для идеи: разрушает частично: симуляция плюс самооценка результата подпитывают переоценку; отчёт испытательного срока без цифр доходности это правильный ответ на этот риск.

### G. Россия

### E-53
- Утверждение: Московская биржа 9 октября 2025 опубликовала исследование с заголовком «60% инвесторов готовы к ИИ-инвестициям».
- Цитата: «Исследование Московской биржи: 60% инвесторов готовы к ИИ-инвестициям» (заголовок)
- Источник: https://www.moex.com/n94272, 09.10.2025 (страница не открылась ни разу, методика и формулировка вопроса не проверены).
- Тип: первоисточник (только заголовок)
- Уверенность: 0.4
- Для идеи: нейтрально: «готовы» может означать что угодно от аналитики до сделок; перед цитированием открыть страницу вручную.

### E-54
- Утверждение: по ВЦИОМ за 2025 год около 45% россиян относятся к ИИ положительно, около 43% с недоверием; недоверие объясняют сбоями и ошибками.
- Цитата: «Около 45% положительно относятся к ИИ, примерно 43% смотрят на него с недоверием» (по сниппету)
- Источник: ВЦИОМ по заказу АНО «Национальные приоритеты», пересказ Вечерняя Казань, https://evening-kazan.ru/analitika/articles/ii-ne-zamenit-cheloveka-no-pomozhet-emu-nauchitsya-investirovat, 2025–2026 (страница не открылась).
- Тип: СМИ по опросу
- Уверенность: 0.4
- Для идеи: нейтрально: Россия расколота пополам, недоверие это про ошибки, значит, журнал и объяснимость каждого отказа важны.

### E-55
- Утверждение: по отчёту CFA Institute Next-Gen Investors (2 400+ инвесторов, 6 рынков) почти треть Gen Z пользуется ИИ-инструментами против 8% бумеров, но и Gen Z больше всего доверяет советнику.
- Цитата: «almost a third versus just 8%» … «Gen Z still places the most trust in the adviser as a source of information»
- Источник: колонка CFA Society Netherlands, https://www.financialinvestigator.nl/en/column-detailpagina/2026/06/05/cfa-society-netherlands-wanted-sparring-partner-for-gen-z-investors, 05.06.2026, по отчёту CFA Institute 03.2026.
- Тип: СМИ по исследованию
- Уверенность: 0.6
- Для идеи: нейтрально.

---

## Ответ на два вопроса команды

**Главный барьер подключения агента.** Это не «нет пользы» (value barrier незначим, E-39; мотив времени у 48%, E-09) и не цена (25%, последнее место, E-09). Это сочетание трёх вещей в порядке веса: (1) инерция и непонимание механики (E-39, E-38), (2) страх отдать действие, а не совет: 3–9% готовы к автономии, 80–85% некомфортно (E-01, E-04, E-05), (3) недоверие к точности LLM (E-02, E-33). Испытательный срок и правила словами бьют по (2) и частично по (1), если порог входа низкий. По (3) слой честно не помогает, он только ограничивает цену ошибки.

**Главная причина отключения.** Для уже подключённых автоматов (автоследование, боты, робо) это доходность и комиссии (E-36, E-44, E-45, E-46), затем ошибки исполнения и поддержка (E-46). «Усталость от подтверждений» это причина отключения не агента, а проверок: люди выключают защиту (E-29…E-32, E-35), и тогда первая ошибка на деньгах рушит доверие быстрее, чем к человеку (E-20, E-24). Скука как причина в источниках не встретилась.

## Подтверждает идею
1. Право ограниченно править алгоритм поднимает принятие с 32% до 73–76%, не зависит от размера правки и защищает доверие после ошибки; ограниченная правка лучше неограниченной (E-21). Это буквально «мандат словами + подтверждение пограничных сделок».
2. Подтверждать всё не работает: 93% «да» (E-29), 47% боятся постоянной проверки больше ошибки (E-04), 63% алертов игнорируют (E-28), мозг привыкает за дни (E-27). Нужны зоны и редкие вопросы.
3. Доверие к действию покупают контролем и отзывом: лимиты «которые задал сам» и мгновенный отзыв прав в два раза популярнее других предохранителей (E-06); контроль снижает воспринимаемый риск (E-25); даже готовые дают агенту ≤25% денег (E-07). Replit и Cursor после инцидентов пришли к «песочница отдельно + только планирование + allow/deny списки» (E-34, E-35).

## Разрушает идею
1. Бросают из-за доходности и комиссий, не из-за контроля: 118 из 1461 стратегий Финама бьют ключевую ставку (E-44), −5,3% за год и отключение (E-45), богатые ушли из робо к людям и в кэш (E-36), половина попробовавших робо ушла (E-37). Слой не делает агента прибыльным.
2. Самый сильный барьер входа это инерция (β=0,319), а не страх (E-39); большинство вообще не хочет совета от ИИ (5% FINRA, 59% «нет», E-11); индустрия видит рост недоверия (E-19). Слой не создаёт спрос.
3. Песочница и самооценка ведут к переоценке: пользователи ИИ самоувереннее (54% vs 35%, E-17), overestimation в симуляции предсказывает избыточную торговлю (E-52), две трети трейдеров Alpaca пейпер пропускают, остальные выходят за 30–60 дней (E-51); копитрейдинг сам по себе повышает риск (E-42). Долгий обязательный испытательный срок отпугнёт, короткий не калибрует.

## Что искал и не нашёл
- Bankrate: опроса об ИИ-советах с долей «готовы дать ИИ торговать» не нашёл.
- Schwab Modern Wealth Survey 2025: блока про ИИ нет, только про 60/40.
- Edelman Trust Barometer, McKinsey, Deloitte, J.D. Power: до них не дошёл, бюджет поиска сессии кончился; J.D. Power по сниппету даёт только «инвесторы изначально благосклонны к ИИ-ассистентам» без цифр доверия.
- Okta «6% полностью автономно, одобрение/отмена поднимают готовность выше 50%»: первоисточник не нашёл, цифра из пересказа поиска; близкие подтверждённые: Ping 3–5%, Accenture 9%.
- Отток Betterment, Wealthfront, Schwab Intelligent Portfolios, Vanguard Digital Advisor: компании не раскрывают; только Sacra «~2% в месяц» без ссылки на источник.
- Удержание подписчиков MQL5 Signals через полгода: нет; только правило блокировки подписки при просадке >30%.
- Удержание подписчиков автоследования Comon, Т-Инвестиций, БКС: статистики нет; российские сайты (moex, tbank, smart-lab, incrussia, evening-kazan) рвали соединение, по ним только сниппеты.
- Конверсия paper → live у IBKR, Webull, TradingView: не публикуют; есть только Alpaca. Лонгитюдного исследования одних и тех же трейдеров «пейпер → реальные деньги» с деградацией результата не нашёл; цифра «90% деградируют» гуляет по блогам без источника.
- Доля разработчиков, включающих --dangerously-skip-permissions / YOLO: опроса нет, только 93% одобрений от Anthropic и блоги.
- Отзывы App Store / Google Play на ИИ-трейдинг-приложения (Composer, Magnifi, Pionex, Cryptohopper): не успел, бюджет поиска.
- «Overtrust after trial» как отдельный феномен: специального исследования не нашёл; ближайшее это complacency (E-23) и асимметрия доверия (E-24).
- Pelster & Hofmann 2018 первоисточник: не открыл, только через Wikipedia.
- Исследований «human-in-the-loop в трейдинге» с измерением override-ов у розничных инвесторов: не нашёл.
- Скука как причина отключения: не встретилась ни в одном источнике.

## Противоречия
1. **Готовность к автономии: 3% или 70%.** Ping (E-04): 3% без одобрения; Accenture (E-05): 9%; Vanguard (E-01): 4% молодых; EY (E-15): 11% уже; Cryptonomist (E-07): 36%; OKX (E-06): ~70%. Разброс объясняется формулировкой («в рамках лимитов, которые задал сам» считается за автономию у OKX) и выборкой (крипто-трейдеры vs все потребители). Для анкеты честно брать диапазон 3–11% для массового клиента и 36–70% для крипто-трейдеров.
2. **Контроль снижает страх или контроль утомляет.** E-21, E-25, E-26 говорят, что контроль нужен; E-04 (47%), E-29 (93%), E-27 говорят, что постоянный контроль отключают. Снимается только градацией: контроль как право и редкий вопрос, а не как обязанность на каждом шаге. Dietvorst 2018 прямо: ограниченная правка лучше неограниченной.
3. **Страх или инерция.** Verma (E-39): инерция сильнее всего, «нет пользы» незначимо. Vanguard/Ping (E-01, E-04): некомфортно, чтобы ИИ действовал. Оба верны для разных сегментов: сберегатель инертен, частый трейдер боится отдать действие.
4. **Алгоритмическая аверсия или аппрециация.** Dietvorst 2015 (E-20) vs Logg 2019 (E-22). Примирение в самой Logg: новички доверяют алгоритму больше, эксперты меньше, а после видимой ошибки доверие падает у всех. Наш частый агент это эксперт.
5. **ИИ повышает ценность человека (Vanguard, 32%) vs ИИ заменяет (EY, 11% уже отдали).** Разные выборки: клиенты Vanguard старше и богаче.
6. **Рост использования eToro: +46% или +75%.** Две версии релиза; в американском релизе 75% для доли «выбирают или меняют позиции», 46% похоже про другой рынок или метрику.
7. **Alpaca: 75% за 60 дней vs Reddit «2–6 месяцев».** Брокер показывает фактическое поведение, сообщество даёт норму «как надо». Для испытательного срока это означает, что дольше 1–2 месяцев люди не ждут.
8. **Finder: 17% активных vs 18% ушедших**, но причин нет; это может быть и «попробовал ради интереса», и «разочаровался». Не использовать как доказательство «уходят из-за отсутствия контроля».
