# Возможности T-Invest MCP / API: сырые факты агента-разведчика

Собрано агентом workflow 31.10.2026. Это заготовка, факты не перепроверялись вручную.

## Сводка агента

Итоги исследования T-Invest MCP и T-Invest API (31.10.2026). Важное ограничение: портал developer.tbank.ru из моего окружения не открывался (цепочка сертификатов Минцифры), поэтому официальные страницы цитируются по поисковым сниппетам, статье команды API на Хабре и зеркалам документации на GitHub.

**T-Invest MCP (официальный).** Запущен в июне 2026 (анонс в News_June_2026), с 10.09.2026 открыт всем клиентам (Ведомости). Адреса: прод https://invest-public-api.tbank.ru/mcp, песочница https://sandbox-invest-public-api.tbank.ru/mcp; транспорт Streamable HTTP, авторизация Bearer тем же API-токеном; нужны сертификаты Минцифры в окружении. Группы инструментов (по статье команды на Хабре): счёт и портфель (позиции, деньги, доходность, операции), рыночные данные (стаканы, свечи, сделки, индикаторы, торговый календарь), торговля (лимит/рынок, стоп-лосс, тейк-профит, трейлинг, отмена и замена), справочник инструментов, аналитика (стратегии и сигналы, сделки инсайдеров, новости, фундаментал), выплаты (дивиденды, купоны, НКД, календарь), пополнения и переводы между своими счетами. Важно: MCP НЕ запрашивает подтверждение на каждую сделку — подтверждение надо строить в продукте (пост T-Investments 16.10.2026). Уровни токена: только чтение / полный доступ (торговля) / переводы. В июне 2026 введён индивидуальный лимит 15 запросов/мин на GetAssets.

**T-Invest API (gRPC + REST/gRPC-web + WebSocket-стриминг).** Адреса invest-public-api.tbank.ru:443 и sandbox-invest-public-api.tbank.ru:443; REST вида https://invest-public-api.tbank.ru/rest/tinkoff.public.invest.api.contract.v1.<Service>/<Method>. Сервисы: Users (GetAccounts, GetInfo, GetMarginAttributes — маржа и ликвидный портфель, GetUserTariff — личные лимиты), Instruments (Shares/Bonds/Etfs/Futures/Options, FindInstrument, TradingSchedules, GetDividends, GetBondCoupons, GetAccruedInterests, GetBondEvents, GetAssetFundamentals (до 100 активов; капитализация, 52w high/low и др.), GetAssetReports — даты отчётностей, GetConsensusForecasts/GetForecastBy, GetInsiderDeals, GetFuturesMargin, GetRiskRates, Favorites, Brands), MarketData (GetCandles 1м…1мес с лимитами по интервалу, GetLastPrices, GetOrderBook глубина 1–50, GetTradingStatus(es), GetLastTrades за последний час, GetClosePrices, GetTechAnalysis: SMA/EMA/RSI/MACD/Bollinger, GetMarketValues), стримы (MarketDataStream, PortfolioStream, PositionsStream, TradesStream, OrderStateStream), Operations (GetOperations/ByCursor, GetPortfolio с expected_yield и средними ценами, GetPositions, GetWithdrawLimits, GetBrokerReport), Orders (PostOrder/PostOrderAsync, ReplaceOrder, CancelOrder, GetOrders, GetOrderState, GetMaxLots, GetOrderPrice; типы LIMIT/MARKET/BESTPRICE, ключ идемпотентности order_id), StopOrders (PostStopOrder/GetStopOrders/CancelStopOrder; take-profit, stop-loss, stop-limit; GTC/GTD), Signal (GetStrategies, GetSignals — технические и фундаментальные стратегии), Sandbox.

**Песочница.** Отдельный токен; счета открываются OpenSandboxAccount, пополнение SandboxPayIn только в рублях до 30 млн; рыночные заявки исполняются по цене последней сделки без учёта объёма; лимитные — по лучшей встречной цене; комиссия 0,05%; плечо 2 всем; купоны/дивиденды/налоги не начисляются; GetBrokerReport и GetDividendsForeignIssuer пустые; маржинальные показатели фиктивны; счета живут 3 мес без активности; заявки хранятся 7 дней.

**Лимиты.** Unary в минуту: инструменты 200, счета 100, операции 200, котировки 300, стоп-ордера 50, ордера 100 (postOrder 300, getOrders 200), песочница 200; стримы по грейду (котировки 2–16, ∞ на грейде 5; ордера и операции по 1); 300 подписок на стрим; рекомендация ≤50 rps.

**Чего нет в API (брать снаружи):** новостей и Пульса в gRPC/REST нет (новости есть только как инструмент MCP; Пульс — лишь неофициальный эндпоинт api/invest-gw/social, обёртка tpulse); только биржевые инструменты (OTC-стаканы не стримятся, операции с заблокированными иностранными бумагами недоступны); ретрансляция данных запрещена; консенсус-прогнозы не фильтруются по инструменту. Сообщество также отмечает нестабильность стримов (Хабр 2025) и необходимость сверки статусов заявок (Хабр 2026).

**Репозитории и агенты.** RussianInvestments/investAPI (архив, контракты переехали на opensource.tbank.ru/invest/invest-contracts), SDK Go/Python/Java/C#, новый JS/TS SDK (2026). Примеры агентов: Habr-статья команды (Hermes Agent + Gemini в Telegram; n8n-робот с human-in-the-loop); community MCP: plasm-one/tinvest-mcp (35 tools, риск-лимиты в config), human-turn/t-invest-mcp, Sicness read-only (~50 tools), konstantinmk/market-mcp (MOEX ISS + T-Invest), nyxandro/t-invest-skill (skill для Claude Code/Codex), Habr «AI-ассистент на T-Invest API» (LangChain + SmartLab-новости). Конкурс «Инвест. Премаркет»: 4 номинации, фонд 2,5 млн, финал 05.12.2026.

## Факты с источниками

- Официальный MCP-сервер Т-Инвестиций анонсирован в новостях API за июнь 2026; тогда же введён индивидуальный лимит 15 запросов/мин для методов GetAssets  
  Источник: https://developer.tbank.ru/invest/release/News_June_2026
- Адреса MCP: прод https://invest-public-api.tbank.ru/mcp, песочница https://sandbox-invest-public-api.tbank.ru/mcp; протокол Streamable HTTP; Authorization: Bearer <API-токен>; нужны сертификаты Минцифры  
  Источник: https://habr.com/ru/companies/tbank/articles/1086714/
- Группы инструментов официального MCP: портфель и операции; стаканы, свечи, сделки, индикаторы, торговый календарь; лимитные/рыночные заявки, стоп-лосс, тейк-профит, трейлинг, отмена и замена; справочник инструментов; стратегии и сигналы, сделки инсайдеров, новости, фундаментал; дивиденды, купоны, НКД, календарь событий; пополнения и переводы между своими счетами  
  Источник: https://habr.com/ru/companies/tbank/articles/1086714/
- Статья команды API на Хабре (Алексей Кабанов, 26.09.2026): Telegram-ассистент на Hermes Agent + Gemini и торговый робот на n8n с human-in-the-loop (кнопки Подтвердить/Отклонить, таймаут 60 мин); расчёты вынесены из LLM в код; готовый workflow в Gist AlekseyKabanovTCS  
  Источник: https://habr.com/ru/companies/tbank/articles/1086714/
- Подключение через MCP не гарантирует запроса согласия на каждую сделку — подтверждение операций нужно реализовывать в продукте; уровни токена: Только чтение / Полный доступ / Переводы; токен показывается один раз  
  Источник: https://www.tbank.ru/invest/social/profile/T-Investments/84b31798-ee7d-4fc9-a7a6-f5c3774d3808/
- Конкурс «Инвест. Премаркет»: заявки до 11.11.2026, очный этап 21.11, разработка MVP 23.11–03.12, финал 05.12 в Москве; номинации: Гран-при 1 млн ₽, ИИ-агент 500 тыс., Новый пользовательский опыт 500 тыс., ИИ-торговый робот 500 тыс.; критерии: новизна, ценность для инвестбизнеса, качество реализации, потенциал  
  Источник: https://www.tbank.ru/invest/social/profile/T-Investments/84b31798-ee7d-4fc9-a7a6-f5c3774d3808/
- Организаторы ищут AI-сценарии, «которых пока нет на рынке»; цель — 7–9 работающих MVP; лучшие решения внедрят в продукты Т-Инвестиций  
  Источник: https://runet.news/news/83843
- С 10.09.2026 подключение ИИ-агентов доступно всем клиентам Т-Инвестиций; по умолчанию только просмотр; ограничения ЦБ для неквалов действуют; аналитики (Велес, Финам, White Stone) указывают на риски ликвидности, недостаточность финального подтверждения и невоспроизводимость ответов модели; аналогичные интеграции уже у БКС, Финама и ВТБ  
  Источник: https://www.vedomosti.ru/investments/articles/2026/09/10/1227646-t-investitsii-otkrili-ii-agentam-dostup-k-schetam
- Адреса gRPC: invest-public-api.tbank.ru:443 (прод) и sandbox-invest-public-api.tbank.ru:443 (песочница); REST-эндпоинты вида https://invest-public-api.tbank.ru/rest/tinkoff.public.invest.api.contract.v1.<Service>/<Method>  
  Источник: https://developer.tbank.ru/invest/intro/intro
- Репозиторий RussianInvestments/investAPI помечен Public archive; API на gRPC с gRPC-web, Swagger-прокси и WebSocket-стримингом (asyncapi.yaml); официальные SDK: Go, Python, Java, C#; поддержка в Telegram-чате и Issues  
  Источник: https://github.com/RussianInvestments/investAPI
- Proto-контракты теперь публикуются на opensource.tbank.ru/invest/invest-contracts; Go SDK переехал на opensource.tbank.ru/invest/invest-go  
  Источник: https://pkg.go.dev/github.com/acidsailor/tinvest@v0.2.0
- Лимиты unary (gRPC/REST в минуту): инструменты 200/100, счета 100/50, операции 200/100, отчёты 5, котировки 300/150, стоп-ордера 50/25, песочница 200/100, ордера 100/50, getOrders 200/100, postOrder 300/150, cancelOrder 100/50; стримы по грейду: котировки 2/4/5/16/без ограничений, ордера 1, операции 1; 300 подписок на одно stream-соединение; грейд пересчитывается ежедневно по заявкам за 30 дней  
  Источник: https://tinkoff.github.io/investAPI/limits/
- Рекомендация не превышать 50 запросов/сек по всем счетам и токенам; GetUserTariff возвращает текущие unary- и stream-лимиты пользователя  
  Источник: https://developer.tbank.ru/invest/intro/intro/limits
- Песочница: рыночные заявки исполняются по цене последней сделки независимо от объёма; лимитные — полностью по лучшей встречной цене при наличии хотя бы 1 лота; комиссия 0,05%; плечо 2 всем; купоны/дивиденды/налоги не начисляются; GetBrokerReport и GetDividendsForeignIssuer пустые; в GetMarginAttributes ликвидный портфель = стоимость портфеля, маржи = 0; пополнение только в рублях до 30 млн; счета хранятся 3 месяца с последнего использования  
  Источник: https://developer.tbank.ru/invest/intro/developer/sandbox/
- SandboxService: OpenSandboxAccount, GetSandboxAccounts, CloseSandboxAccount, PostSandboxOrder, ReplaceSandboxOrder, GetSandboxOrders, CancelSandboxOrder, GetSandboxOrderState, GetSandboxPositions, GetSandboxOperations(ByCursor), GetSandboxPortfolio, SandboxPayIn, GetSandboxWithdrawLimits; заявки хранятся 7 дней  
  Источник: https://tinkoff.github.io/investAPI/sandbox/
- Токен выпускается отдельно для биржи и/или песочницы; бывает полный (на все счета) или на один счёт; права «только чтение» или «полный доступ»; токен можно сохранить только один раз  
  Источник: https://developer.tbank.ru/invest/intro/intro/token
- UsersService: GetMarginAttributes возвращает маржинальные показатели и ликвидный портфель; GetUserTariff — лимиты по тарифу; рекомендуемый дедлайн 300 мс  
  Источник: https://developer.tbank.ru/invest/api/users-service
- InstrumentsService включает TradingSchedules, Shares/Bonds/Etfs/Futures/Options(By), FindInstrument, GetDividends, GetBondCoupons, GetAccruedInterests, GetFuturesMargin, GetAssets/GetAssetBy, Favorites, Brands, GetCountries  
  Источник: https://tinkoff.github.io/investAPI/instruments/
- GetAssetFundamentals возвращает показатели компании по активу (до 100 активов за запрос; в т.ч. market_capitalization, 52-недельные max/min); часть показателей может отсутствовать; GetAssetReports — расписание выхода отчётностей; GetConsensusForecasts/GetForecastBy — в списке методов InstrumentsService  
  Источник: https://developer.tbank.ru/invest/api/instruments-service-get-asset-fundamentals
- GetInsiderDeals — сделки инсайдеров по инструменту (InstrumentsService), с лимитом и курсором  
  Источник: https://developer.tbank.ru/invest/api/instruments-service-get-insider-deals
- GetTechAnalysis (MarketDataService) возвращает индикаторы Bollinger Bands, EMA, RSI, MACD, SMA по instrumentUid  
  Источник: https://developer.tbank.ru/invest/api/market-data-service-get-tech-analysis
- MarketDataService: GetCandles (интервалы 1,2,3,5,10,15,30 мин; 1,2,4 ч; день, неделя, месяц; окно запроса от 1 дня для минуток до 10 лет для месячных), GetLastPrices, GetOrderBook (глубина 1/10/20/30/40/50), GetTradingStatus(es), GetLastTrades (за последний час), GetClosePrices; стримы MarketDataStream и MarketDataServerSideStream (свечи только 1 и 5 мин)  
  Источник: https://tinkoff.github.io/investAPI/marketdata/
- GetCandles: максимальный limit зависит от интервала (2400/1200/750/120); доступная глубина по инструменту видна в first_1min_candle_date / first_1day_candle_date  
  Источник: https://developer.tbank.ru/invest/api/market-data-service-get-candles
- OperationsService: GetOperations, GetOperationsByCursor, GetPortfolio (expected_yield, average_position_price, FIFO-варианты), GetPositions, GetWithdrawLimits, GetBrokerReport, GetDividendsForeignIssuer; стримы PortfolioStream и PositionsStream  
  Источник: https://tinkoff.github.io/investAPI/operations/
- OrdersService: PostOrder, PostOrderAsync, ReplaceOrder, CancelOrder, GetOrders, GetOrderState, GetMaxLots (сколько лотов можно купить/продать), GetOrderPrice (предварительная стоимость заявки); типы LIMIT/MARKET/BESTPRICE; order_id — ключ идемпотентности до 36 символов; OrdersStreamService: TradesStream, OrderStateStream  
  Источник: https://developer.tbank.ru/invest/api/orders-service
- StopOrdersService: PostStopOrder, GetStopOrders, CancelStopOrder; типы take-profit, stop-loss, stop-limit; срок GOOD_TILL_CANCEL / GOOD_TILL_DATE; количество в лотах, цена за 1 инструмент  
  Источник: https://tinkoff.github.io/investAPI/stoporders/
- SignalService: GetStrategies (список стратегий с active_signals/total_signals) и GetSignals (фильтры по стратегии, инструменту, периоду; типы стратегий TECHNICAL и FUNDAMENTAL)  
  Источник: https://developer.tbank.ru/invest/api/signal-service-get-signals
- API рассчитан только на биржевые инструменты; внебиржевые стаканы (например TRRE) не стримятся; на внебиржевом рынке неприменима ClosePrice; данные предоставляются только клиентам без права ретрансляции  
  Источник: https://developer.tbank.ru/invest/intro/faq
- Через T-Invest API нельзя совершать операции с инструментами иностранных эмитентов, торгуемыми на внутрибиржевом рынке (заблокированные бумаги)  
  Источник: https://developer.tbank.ru/invest/intro/useful-info/weekend-trading/held_instruments
- Официального API для Пульса нет; существует только неофициальная Python-обёртка tpulse над эндпоинтами https://www.tinkoff.ru/api/invest-gw/social/v1/ (устаревшая, ~2021)  
  Источник: https://artydev.ru/posts/tinkoff-wrapper/
- Метода GetNews в T-Invest API (gRPC/REST) не найдено; новости присутствуют только как инструмент MCP; в community-прототипах новости берут снаружи (SmartLab)  
  Источник: https://habr.com/ru/articles/1021512/
- Habr (RadAI, апрель 2026): AI-ассистент на LangChain+Chainlit с двумя MCP-серверами (T-Invest API и парсер SmartLab); использованы get_portfolio, post_sandbox_order, share_by, get_tech_analysis, get_candles; работал только в песочнице, статусы ордеров не проверялись  
  Источник: https://habr.com/ru/articles/1021512/
- Обзор брокерских API России 2025 (Хабр, 07.11.2025): T-Invest API функционален и современен (gRPC, gRPC-web, REST+Swagger), но соединение регулярно рвётся — для консервативного боевого робота риск серьёзный; Алор и Finam Transaq оценены как более зрелые  
  Источник: https://habr.com/ru/articles/963856/
- Habr (Орешкин, 2026): при автономной торговле через T-Invest API критичны частичное исполнение, расхождение локальных и брокерских статусов, потеря ответа при принятой заявке; рекомендация — сверять состояние с брокером вместо повтора, синхронизироваться при запуске  
  Источник: https://habr.com/ru/articles/1067006/
- plasm-one/tinvest-mcp: неофициальный локальный MCP (Python, MIT, 35 tools): анализ портфеля, скрининг облигаций/акций/фондов, план ребалансировки с учётом комиссий/налогов/ЛДВ, черновик заявки + повторная сверка; риск-лимиты в config.toml (по умолчанию 1500 ₽/заявка, 3000 ₽/день); таблица отличий от официального MCP (официальный: streamable HTTP, заявка сразу при вызове, лимиты не настраиваются, есть новости и идеи)  
  Источник: https://github.com/plasm-one/tinvest-mcp
- human-turn/t-invest-mcp (Node 22, Apache-2.0, на @tinkoff/invest-js gRPC): read-only по умолчанию; TINKOFF_ALLOW_TRADING включает place_order/cancel_order с подтверждением; TINKOFF_SANDBOX; tools: get_portfolio, get_candles, get_order_book, get_dividends, get_bond_coupons, get_asset_fundamentals, get_forecasts, get_trading_schedules, download_history_archive и др.  
  Источник: https://github.com/human-turn/t-invest-mcp
- Sicness/t-bank-invest-mcp-read-only (Python, MIT, PyPI): ~50 read-only tools: счета, маржа, портфель, операции, фундаментал, консенсус-прогнозы, отчётности, свечи, стакан, индикаторы, get_stock_snapshot; консенсус-прогнозы собираются сканированием, т.к. API не фильтрует по инструменту  
  Источник: https://github.com/Sicness/t-bank-invest-mcp-read-only
- konstantinmk/market-mcp: read-only MCP на MOEX ISS (без токена, задержка 15 мин, скринер и индексы) + T-Invest API (котировки, стакан, дивиденды, портфель)  
  Источник: https://github.com/konstantinmk/market-mcp
- nyxandro/t-invest-skill: skill для Claude Code/Codex CLI (Node 20, MIT) с режимами sandbox/readonly/full; XIRR, YTM и дюрация облигаций, скринеры, новости, сделки инсайдеров, календарь отчётностей, сигналы стратегий; подтверждение --confirm на боевом счёте  
  Источник: https://github.com/nyxandro/t-invest-skill
- Sprytin/tinkoff-investments-mcp-server — Java MCP (STDIO) с getCandles, getOrderBook, getTradingStatuses для Claude Desktop  
  Источник: https://github.com/Sprytin/tinkoff-investments-mcp-server
- Официальный Python SDK invest-python (pip install tinkoff-investments, Apache-2.0) помечен Public archive; переключение контура через target INVEST_GRPC_API / INVEST_GRPC_API_SANDBOX  
  Источник: https://github.com/RussianInvestments/invest-python
- В 2026 году вышел новый официальный JS/TS SDK для T-Invest API (SDK для сервера и браузера, движок стратегий/бэктестинга, gRPC- и REST-клиенты)  
  Источник: https://www.tbank.ru/invest/social/profile/T_InvestAPI/e1c40aaa-72d3-4c75-9e2a-f55491f89a37/
- Пост sir_apollo (23.09.2026): MCP умеет отдавать портфель, котировки, стаканы, операции и налоги, анализировать бумаги, при полном доступе — выставлять/отменять заявки и делать ребалансировку  
  Источник: https://www.tbank.ru/invest/social/profile/sir_apollo/26c8cac8-c67d-4607-9947-9a1c38dea506/
- Официальный пост T_InvestAPI (10.06.2026): подключение агента через T-InvestMCP — анализ рынка, торговые идеи, исполнение сделок; совет начинать в режиме «только чтение»  
  Источник: https://www.tbank.ru/invest/social/profile/T_InvestAPI/b142cf4a-576b-4ca9-84a1-8b53aa3075ec/
- Официальная страница MCP: подключение через claude mcp add --scope user --transport http t-invest …; список инструментов виден в клиенте по команде /mcp; документация предупреждает о риске несанкционированного использования счёта при компрометации доступа  
  Источник: https://developer.tbank.ru/invest/mcp/
- Ранние статьи блога Т-Банка по API: «Тинькофф Инвестиции про новую версию API и конкурс торговых роботов» (2022), «Торговые роботы на Python» (2023), «Торговые роботы на Golang» (2023), «Как написать торгового робота для API Т-Инвестиций на Java» (2025)  
  Источник: https://habr.com/ru/companies/tbank/articles/924530/
