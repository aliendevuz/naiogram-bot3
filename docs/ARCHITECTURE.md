Zo‘r. Unda mantiqan ketamiz.
Agar **`philosophy.md` — konstitutsiya** bo‘lsa, **`ARCHITECTURE.md` — texnik xarita**.
Bu hujjat *“qanday ishlaydi?”* savoliga javob beradi va kelajakda yangi contributorlar uchun **yagona haqiqat manbai** bo‘ladi.

Quyidagi matnni **to‘g‘ridan-to‘g‘ri repo’ya qo‘yishingiz mumkin**.

---

```md
# Naiogram Architecture

This document describes the concrete architecture of Naiogram:
layers, responsibilities, data flow, and runtime composition.

It is a practical companion to `philosophy.md`.

---

## 1. High-Level Overview

Naiogram is built around a strict separation between:

- **Application logic**
- **Business logic**
- **External systems**
- **Runtime environments**

At runtime, Naiogram looks like this:

```

┌─────────────────────────────────────────────┐
│                Environment                  │
│  (Telegram / Console / Preview / Mock)      │
└───────────────┬─────────────────────────────┘
│ events / intents
▼
┌─────────────────────────────────────────────┐
│              Application                    │
│      (Presentation + State + Navigation)    │
└───────────────┬─────────────────────────────┘
│ use-cases
▼
┌─────────────────────────────────────────────┐
│                 Domain                      │
│        (Business Rules / Use Cases)         │
└───────────────┬─────────────────────────────┘
│ repositories
▼
┌─────────────────────────────────────────────┐
│                  Data                       │
│      (Repositories / External APIs)         │
└───────────────┬─────────────────────────────┘
│ adapters
▼
┌─────────────────────────────────────────────┐
│        External Services / Telegram API     │
└─────────────────────────────────────────────┘

```

---

## 2. Layer Responsibilities

### 2.1 Presentation Layer

Located inside the Application.

Responsibilities:
- describe UI declaratively
- handle user input events
- map events to domain use-cases
- produce output intents

Contains:
- Pages
- Views
- Activities
- Navigation rules

Does NOT:
- call Telegram API
- access databases
- know about aiogram
- know about runtime

---

### 2.2 Application Layer

The **orchestrator**.

Responsibilities:
- owns application state
- routes events to Activities
- manages per-user flows
- coordinates rendering

Key characteristics:
- deterministic
- stateless per request (state is explicit)
- testable without environment

The Application speaks only in:
- events (input)
- intents (output)

---

### 2.3 Domain Layer

Pure business logic.

Responsibilities:
- enforce business rules
- define use-cases
- remain platform-independent

Contains:
- entities
- value objects
- use-cases
- domain interfaces (e.g. repositories)

Rules:
- no imports from aiogram
- no imports from application
- no imports from environment

---

### 2.4 Data Layer

Gateway to the outside world.

Responsibilities:
- implement domain repositories
- hide external APIs
- translate external data into domain models

Examples:
- TelegramRepository
- PaymentRepository
- UserRepository

This layer decides:
- how data is fetched
- where it comes from
- how it is cached or mocked

---

### 2.5 Environment Layer

The runtime boundary.

Responsibilities:
- receive real events (Telegram, console, mock)
- convert them into application events
- execute output intents
- manage bot lifecycles
- simulate users and APIs

The Environment is:
- replaceable
- configurable
- developer-controlled

Examples:
- TelegramEnvironment (aiogram)
- ConsolePreviewEnvironment
- TestEnvironment

---

## 3. Event Flow (Inbound)

Example: user clicks an inline button.

```

Telegram
↓
Aiogram Dispatcher
↓
Environment (TelegramEnvironment)
↓
Application Event (CallbackEvent)
↓
Activity Handler
↓
Domain Use Case

```

At no point does the Application know:
- who sent the event
- from where
- via which platform

---

## 4. Intent Flow (Outbound)

Example: application wants to send a message.

```

Activity
↓
Intent (SendMessage)
↓
Application Output
↓
Environment
↓
Aiogram API call
↓
Telegram

```

The Application never:
- sends messages directly
- edits messages directly
- answers callbacks directly

It only emits **intents**.

---

## 5. Multiple Applications and Bots

Naiogram supports:

- multiple applications
- multiple bots
- multiple environments

Example setup:

```

AdminApplication
UserApplication
ComplaintApplication
PaymentApplication

```

All of them may share:
- the same Domain
- the same Data layer

Each application:
- has its own presentation
- has its own navigation
- may be attached to different bots

---

## 6. Dynamic Bot Management

Bots are runtime resources, not code-level constants.

- Admin application may start/stop bots
- Bot tokens may be dynamic
- One bot = one environment instance
- One environment may host multiple applications

Bot lifecycle is controlled entirely by the Environment.

---

## 7. Preview and Simulation

Preview mode uses the same architecture.

```

Console Input
↓
PreviewEnvironment
↓
Application
↓
Rendered Output
↓
Console Renderer

```

Preview supports:
- fake users
- user switching
- simulated callbacks
- simulated API responses

No special code is required in the application.

---

## 8. State Management

- State is per-user
- State is explicit
- State lives in the application
- State can be serialized

This enables:
- replay
- debugging
- persistence
- horizontal scaling

---

## 9. i18n Architecture

- Texts are defined in presentation
- Keys are extracted via CLI
- Translations live outside code
- Rendering resolves language at runtime

The application never:
- hardcodes language logic
- manually selects translations

---

## 10. Extensibility Model

Naiogram is extended via:
- new Environments
- new Data repositories
- new Applications

Not via:
- monkey patching
- hidden globals
- magic decorators

---

## 11. What Naiogram Is NOT

- Not a handler collection
- Not a thin wrapper over aiogram
- Not a shortcut framework
- Not a script generator

It is an **application framework**.

---

## Conclusion

Naiogram treats Telegram bots as:
- distributed
- concurrent
- long-lived applications

This architecture ensures:
- scalability
- testability
- clarity
- maintainability

If something feels hard in Naiogram,
it is because the problem itself is hard.

Naiogram makes the complexity explicit.
```

---

### Key observation (muallif sifatida aytaman)

Bu hujjat:

* sizni **kelajakdagi o‘zingizdan ham himoya qiladi**
* “tezroq qilib yuboray” degan vasvasani to‘xtatadi
* contributorlar uchun **mental model** beradi

Agar xohlasangiz, keyingi qadam sifatida:

* `ENVIRONMENT.md` (TelegramEnvironment, PreviewEnvironment)
* yoki `LIFECYCLE.md` (user flow, state flow)
* yoki **“first showcase app”** arxitektura walkthrough

yozib beraman.

Siz hozir framework emas — **platforma** quryapsiz.
