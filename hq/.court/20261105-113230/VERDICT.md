# The verdict: HUNG JURY, 6 to 6

**The case:** Подать на AI-хакатон Т-Инвестиций идею Agent Gateway в новой версии «Агент получает доверенность, а не ключ»: доверенность (мандат) для ИИ-агента на брокерском счёте в четыре шага, выписать, проверить по истории, испытать в тени, защищать зонами.

**The charge:** The case fails as stated: it should not go ahead the way it is described.

## How the jury voted

| Juror | Vote | Why |
|---|---|---|
| The Accountant | GUILTY | The pitch asks for a 1 million ₽ prize under the criterion "value for the investment business", yet the only sourced demand figure in the record is Robinhood's 0.7% of clients at about 1 250 $ per account, the bank itself has no connection count, and by its own disclaimer the bank bears zero loss from agents today, so nobody with money in this record has a stated reason to pay for the shield; the shadow report then releases real money on a virtual ledger filled at best quote with no partial fills, no slippage and no costs, which is a P&L I would not sign. |
| The First-Time Customer | GUILTY | Я впервые вижу это сегодня, и как клиент, чей агент раз в месяц докупает ОФЗ, я не стану выписывать доверенность в четыре шага, ждать 24 часа на ослабление и две недели гонять агента в тени, когда мне хватит кнопки «подтвердить сделку», которую БКС уже даёт, а у дела нет ни одного клиента Т-Инвестиций, для кого эта кнопка не работает. |
| The Competitor | GUILTY | Будь я БКС или командой Т-Инвестиций, я бы не копировал жизненный цикл доверенности, а просто оставил кнопку подтверждения каждой сделки плюс лимит на заявку, и для сберегателя, который докупает ОФЗ раз в месяц, этого хватает целиком, а тот единственный подопытный, где кнопка не работает (робот с десятками заявок в день), в MVP вынесен за скобки. |
| The Retired Judge | GUILTY | The one piece the record itself calls the new value, the shadow trial, comes to me with its only proof of validity ("same call sequence in 9 sessions of 10") conceded as unsound by the defense, the team's own list of four unresolved points, and a report line that the defense admits reads as profitability; the defense's cure exists only in its rebuttal, not in the case as described, and I cannot credit a case for amendments it has not yet made. |
| The Teenager | NOT GUILTY | Most of this is paperwork nobody will ever talk about, but "my bot read a fake news, tried to dump everything, got stopped and my phone buzzed" is a story you'd actually retell, and the bank itself left the door wide open with no limits, so somebody will eventually need this. |
| The Engineer | NOT GUILTY | Архитектура собирается и не убивает деньги при любом сбое новой части: движок на коде задаёт пол, нейросеть только ужесточает, тень живёт на токене чтения, так что самый сырой компонент (виртуальный портфель с пустым стаканом, частичными исполнениями и параллельной торговлей человека) ломает точность отчёта, а не счёт; это дефекты спецификации, которые чинятся таблицей приоритета правил и заменой метрики «та же последовательность вызовов в 9 из 10» на совпадение зон, а не причина не строить. |
| The Small-Business Owner | GUILTY | В понедельник утром за прилавком стоят два разработчика, у которых поставщик нейросети (T-Pro 2.0) ещё не подтвердил, что умеет вызывать инструменты, а в план на 11 дней вписано девять компонентов, и первым под нож заранее поставлен отчёт, то есть сам товар главной витрины «испытать»; я не подписываю аренду под магазин, где уже решено, что полка с новинкой будет пустая, а единственный покупатель (банк) на письмо не ответил и в своём дисклеймере сказал «риск не наш». |
| The Statistician | GUILTY | Every number that supports the idea comes from a different population (Robinhood US, academic agent studies, BKS), the one population that matters (T-Invest clients) gives zero data points, and the single new piece, the shadow trial, is validated on a self-set threshold of 9 sessions out of 10 and unlocks real money after as few as 20 decisions, a sample that cannot distinguish a disciplined agent from a lucky one. |
| The Parent | NOT GUILTY | Сегодня мой ребёнок может отдать агенту ключ от счёта, и банк пишет чёрным по белому, что за слив отвечает он сам; доверенность с полом в коде, кнопкой «стоп всем» и журналом это первая вещь в этом деле, которую я бы разрешила включить, а слабое место (отчёт тени, который читается как доходность и ведёт к кнопке «в бой») защита уже признала и назвала, как убрать. |
| The Investor | NOT GUILTY | Я вложился бы: ставка идёт не на спрос клиентов, а на покупателя, который сам задокументировал свою дыру и переложил ответственность дисклеймером, а цена входа это 11 дней команды с правом сменить идею после 21.11, то есть убыток ограничен, а выигрыш это приз и пилот у единственного покупателя. |
| The Designer | NOT GUILTY | Незнакомец за пять секунд понимает «агент получает доверенность, а не ключ» и четыре глагола «выписать, проверить, испытать, защищать», а единственное место, где картинка мутнеет (отчёт тени показывает «как изменился бы портфель» и просит не читать это как доходность), защита сама предложила вырезать, и идея от этого только чище. |
| The Lawyer | NOT GUILTY | Юридический скелет уже собран правильно: мандат пишет и подтверждает сам клиент, в бой выпускает человек кнопкой, советов «купи это» нет, журнал намерений фиксирует вызов, правила и решение человека, а прокси с чужими токенами честно назван прототипом под запретом API, так что оставшиеся дыры (кто отвечает за отклонённый по умолчанию стоп в заражённой сессии, лицензии T-Pro 2.0 и Qwen3, отчёт тени как замаскированная доходность) это условия, которые надо дописать, а не причина не подавать. |

## Charges that stuck

1. Тень держится на недостижимой метрике «9 сессий из 10 по вызовам» и на отчёте «как изменился бы портфель», ведущем к кнопке «в бой»: 7 присяжных (3 обвинивших, у 4 оправдавших это условие переворота).
2. Спрос не доказан: у Т-Инвестиций цифр нет, письмо без ответа, банк дисклеймером оценил свой риск в ноль: 5 присяжных.
3. Подопытному на демо (ОФЗ раз в месяц) хватает кнопки подтверждения, как у БКС, а робот вынесен за MVP: 2 присяжных.

## What the defense got right

1. Архитектура не убивает деньги при сбое: код задаёт пол, нейросеть только ужесточает, тень на токене чтения, сырой виртуальный портфель портит отчёт, а не счёт.
2. Дыру задокументировал сам банк («без лимитов, подтверждения и журнала»), а «доверенность, а не ключ» понятна за пять секунд.

## Conditions for acquittal

1. Метрика тени: совпадение зон в тени и в песочнице на прогоне года клиента (120+ решений). Убрать «как изменился бы портфель». Записать приоритет: заражённая сессия перекрывает исключение для стопов. Переворачивает до 6 голосов.
2. Главный подопытный: агент, которому кнопка подтверждения физически не подходит (внутридневной или фьючерсный робот); отчёт тени показывает, что кнопка и лимит пропускают.
3. Урезать MVP: один бэкенд с подтверждённым вызовом инструментов, тень как таблица зон с первого дня, робот, детектор и телеграм либо «вне MVP», либо собраны до 23.11. Дожать ответ организаторов.

## The sentence

В нынешнем виде не подавать, но и не хоронить. Жюри раскололось на одном пункте: тень. Перепишите её как проверку дисциплины по зонам с метрикой, которую можно провалить, выкиньте бумажный портфель, смените подопытного на того, кому доверенность нужна, и подавайте.

_The full trial is in /Users/spaster/Desktop/invest-premarket/.court/20261105-113230: the opening statements, the rebuttals and every juror's vote._

_Made with [/court](https://github.com/alexyc9381/court-skill), a free Claude Code skill by Alex Chen ([@nocodealex](https://instagram.com/nocodealex))._
