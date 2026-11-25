# The verdict: NOT GUILTY, 5 to 3

**The case:** Подать на AI-хакатон Т-Инвестиций «Инвест. Премаркет» идею Agent Gateway: охранник между любым ИИ-агентом и брокерским счётом клиента, с мандатом словами, тремя зонами и журналом.

**The charge:** The case fails as stated: it should not go ahead the way it is described.

## How the jury voted

| Juror | Vote | Why |
|---|---|---|
| The Competitor | GUILTY | As the bank or a gateway vendor I would copy the limits, zones and Telegram confirmation in a sprint and ignore the rest, because the only part I could not copy that fast (the mandate interviewer) is not presented as the core of the idea. |
| The Parent | NOT GUILTY | As a parent, I'd want a guard between a robot and my family's brokerage account, and submitting an application costs the team little, so I wouldn't stop this. |
| The Engineer | NOT GUILTY | As an engineer I see a transparent MCP proxy with a deterministic rules engine, an LLM that may only tighten decisions and a Telegram approval flow, which two developers with production money-handling and LLM-agent experience can build in 11 days, and the design fails safe (default reject after 15 minutes, code sets the floor). |
| The Teenager | GUILTY | Это скучный охранник, про который никто не расскажет друзьям, а сам автор пишет, что идея "звучит как дешёвая", и даже защита признаёт, что новизна держится на строчках в словаре правил. |
| The Small-Business Owner | NOT GUILTY | Подать анкету почти ничего не стоит, а дыра у банка настоящая: заявка агента уходит на биржу без подтверждения, лимитов и журнала, и банк снял с себя ответственность дисклеймером. |
| The Retired Judge | GUILTY | The proponents carry the burden of showing that the bank needs this and that it is new, and the record offers only hope on both points: no connection numbers, no client or bank conversations, and the defense itself concedes "один процент продукта" has no figures and that the mechanism exists at PolicyLayer, Lasso and Invariant. |
| The Designer | NOT GUILTY | Охранник между любым ИИ-агентом и брокерским счётом понятен за пять секунд, а причина (заявка уходит на биржу без лимитов, банк снял с себя ответственность) видна сразу; перегружено описание, а не идея, и это лечится сокращением до трёх зон и мандата словами. |
| The Statistician | NOT GUILTY | The record has no base rate showing this plan fails, and submitting a questionnaire by 11.11 costs little, so a weak and unmeasured market is not enough to say the idea should not go ahead. |

## Обвинения, которые устояли

1. Спрос не доказан: нет ни цифр подключений к T-Invest MCP, ни разговоров с клиентами или банком. 3 присяжных.
2. Новизна слабая: прокси с политиками уже есть у PolicyLayer, Lasso и Invariant. 3 присяжных.
3. Лимиты, зоны и телеграм-подтверждение банк скопирует за спринт, а трудный для копирования интервьюер мандата подан как второстепенный. 1 присяжный.

## В чём защита права

1. Дыра настоящая и никем не оспорена: заявка агента уходит на биржу без подтверждения, лимитов и журнала, а дисклеймер перекладывает убытки на клиента.
2. Сборка узкая и проверяемая: прокси, детерминированный движок, «нейросеть только ужесточает», отказ по умолчанию. Команде с опытом денег в проде и LLM-агентов это по силам за 11 дней.

## Условия оправдания

1. Добыть хоть одно свидетельство спроса: спросить организаторов, есть ли у банка в планах лимиты и журнал для сторонних агентов и сколько клиентов подключили MCP.
2. Сделать ядром интервьюер мандата: поиск дыр и прогон по истории сделок с метрикой, и назвать, чего нет у PolicyLayer, Lasso и Invariant (поиск дыр, правило ЛДВ, ГО на срочном рынке).
3. Показать живую сцену: агент получает заражённую новость, сессию помечают, заявка уходит в жёлтую зону. Указать долю пойманных инъекций на чужом наборе атак.

## Приговор

Суд разрешает подавать, но не в нынешнем виде. Сократите подачу до одной фразы «агент, зоны, журнал», вынесите интервьюер мандата в центр и до 11.11 напишите организаторам вопрос о спросе. Если банк ответит, что такой слой у него уже в работе, переходите на «Штурмана».

_The full trial is in /Users/spaster/Desktop/invest-premarket/.court/20261104-211715: the opening statements, the rebuttals and every juror's vote._

_Made with [/court](https://github.com/alexyc9381/court-skill), a free Claude Code skill by Alex Chen ([@nocodealex](https://instagram.com/nocodealex))._
