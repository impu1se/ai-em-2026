# Week 01 — Learnings

## Key Insights

- Context Engineering > Prompt Engineering — не магия слов, а архитектура среды для модели
- Модели 2026 понимают размытые запросы, но структура всё равно даёт лучший результат
- Tool Calling = structured output: модель заполняет схему вместо свободного текста → пригодно для pipeline

## Exercise 1: System Prompt Audit

**Задача:** анализ квитанций ЖКХ и поиск причины долга 12 024 руб.

**Оригинальный промпт:**
- Что получил: структурированный ответ с таблицами и пояснениями по месяцам, обоснования цифр, рекомендации
- Качество: достаточно хорошее — Claude справился даже с неструктурированным запросом
- Пришлось уточнять: нет

**Переписанный промпт (4-layer structure):**
- Что получил: более структурированная последовательность, объединённые таблицы, отдельный блок "чего не хватает"
- Качество: лучше — чётче структура, модель явно указала на недостающие данные (constraint сработал)
- Разница: переделанный промпт более полный и структурированный, особенно полезен блок с missing data

**Вывод:** Буду использовать структуру 4-layer (роль + шаги + формат + constraints) в следующих промптах

---

## Exercise 2: PR Analyzer (Tool Calling demo)

**Что делает:** берёт описание PR → возвращает структурированный JSON через tool calling

**Пример вывода на Redis caching PR:**
```json
{
  "risk_level": "high",
  "key_changes": [
    "Added Redis as caching layer for JWT tokens",
    "New TokenCache service class introduced",
    "AuthService flow modified — cache checked before DB",
    "Cache invalidation on logout added",
    "TTL hardcoded to 24h in code"
  ],
  "questions_for_author": [
    "Why is TTL hardcoded to 24h — should be configurable via env variable",
    "What happens if Redis goes down — is there a fallback to DB?",
    "How is cache invalidation handled on password change or session revoke?",
    "No tests — what is the actual timeline for the follow-up PR?",
    "Was a security review done? Cached tokens = larger attack surface"
  ],
  "summary": "Adds Redis caching for auth tokens to reduce DB load, but ships without tests and with hardcoded TTL — high risk for auth infrastructure."
}
```

**Ключевой инсайт:**
Разница между chatbot и pipeline component:
- Свободный текст → застрял с парсингом, не передашь дальше
- Tool Calling → готовый dict, можно сразу в Jira / Slack / следующий агент

**Для EM:** когда команда говорит "добавим AI в code review" — это именно этот паттерн. Теперь понятно как устроено и какие вопросы задавать.

---

## Exercise 3: Context Position Experiment

**Гипотеза:** модель лучше следует инструкциям в начале или конце контекста?

**Результаты:**
| Position | Accuracy | Notes |
|----------|----------|-------|
| Start    | Высокая  | Чётко следует правилам формата |
| End      | Средняя  | Иногда игнорирует формат если в середине много текста |
| Split    | Высокая  | Start + End дублирование = максимальная надёжность |

**Вывод:** Критичные инструкции (формат, constraints) ставить в НАЧАЛО system prompt. Для дополнительной надёжности — дублировать в конце user message.

---

## What I'll Do Differently

1. Всегда начинать промпт с роли ("Ты — X, твоя задача — Y")
2. Явно указывать формат ответа (таблица / JSON / список)
3. Добавлять constraint "если данных не хватает — скажи что именно нужно"
4. При разработке агентов — использовать Tool Calling вместо просьбы "ответь в JSON"

## Next Week Prep

- Установить n8n локально или открыть существующий instance
- Подготовить один workflow для апгрейда (добавим error handling + AI node)
