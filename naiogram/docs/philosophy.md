# Naiogram Philosophy

Naiogram is not a Telegram bot framework.
It is an **application framework** that happens to run on Telegram.

This document defines the core principles that must remain true
regardless of future features, refactors, or integrations.

---

## 1. Telegram Is a Platform, Not the Application

Telegram is treated as a **delivery platform**, not as the application itself.

- Naiogram applications do **not** depend on Telegram-specific concepts
- Telegram APIs are accessed only through adapters
- Aiogram is a bridge, not a foundation

The application must be able to run:
- without Telegram
- without real users
- without a real network

If it cannot, the architecture is considered broken.

---

## 2. Application Comes First

The primary unit of Naiogram is the **Application**, not the bot.

An application:
- owns presentation logic
- owns navigation
- owns state transitions
- handles user input events
- produces output intents

A bot is merely a **runtime** attached to an application.

---

## 3. Clean Architecture Is Non-Negotiable

Naiogram strictly follows a layered architecture:

```
Presentation (Pages / Activities) as view
Domain (Services / Entities) as core
Data (Repositories / External APIs)
Environment (Runtime / Adapters / Preview)
```


### Rules:
- Presentation never talks to Environment directly
- Domain never depends on Presentation or Environment
- Environment never contains business logic
- Data layer hides all external APIs

Violation of these rules is considered a design error.

---

## 4. Presentation Is Declarative and Deterministic

Presentation describes **what should be shown**, not **how**.

- Pages are pure templates
- Views are composable
- Rendering is deterministic
- No side effects during rendering

Given the same state, the output must always be identical.

---

## 5. State Is Explicit and Owned by the Application

There is no hidden state.

- All state belongs to the application
- User state is isolated per user
- State transitions are explicit
- State can be fully mocked

This enables:
- deterministic testing
- replayable scenarios
- offline simulation

---

## 6. Events In, Intents Out

Applications follow a strict contract:

- **Input**: events (message, callback, command)
- **Output**: intents (send message, edit, delete, answer callback)

Applications never perform side effects directly.
They only describe **what should happen**.

The Environment decides **how** it happens.

---

## 7. Environment Is the Runtime Boundary

The Environment layer is responsible for:
- connecting to Telegram (aiogram)
- running console preview
- simulating users
- mocking external APIs
- managing bot lifecycles

The application must not know:
- whether it runs in Telegram or console
- whether users are real or fake
- whether APIs are real or mocked

---

## 8. Multiple Applications, Shared Domain

Naiogram supports:
- multiple applications
- multiple bots
- multiple runtimes

All applications may share:
- the same domain
- the same data layer
- the same business rules

This allows:
- admin bots
- user bots
- worker bots
- support bots

without duplicating logic.

---

## 9. One User, One Flow, No Cross-Contamination

Each user interaction is isolated.

- No shared mutable state between users
- No interleaved conversations
- No global context hacks

Concurrency is a first-class concern, not an afterthought.

---

## 10. Preview and Testing Are First-Class Citizens

Preview is not a bonus feature.
Testing is not an afterthought.

Naiogram is designed so that:
- the entire application can run in console
- users can be simulated
- flows can be replayed
- unit and integration tests require no Telegram

If something cannot be tested without Telegram,
it is considered incorrectly designed.

---

## 11. Framework Over Convenience

Naiogram favors:
- correctness over shortcuts
- structure over magic
- explicitness over cleverness

It is not designed for:
- one-file bots
- quick hacks
- spaghetti handlers

It is designed for:
- long-living systems
- scalable bots
- professional teams

---

## 12. Learning Curve Is a Feature

Naiogram does not try to hide complexity.
It organizes it.

Understanding Naiogram means understanding:
- application architecture
- state-driven UI
- event-based systems

This is intentional.

---

## 13. Evolution Without Betrayal

Features may change.
Implementations may change.
APIs may evolve.

But these principles must never be violated.

If a new feature contradicts this philosophy,
the feature is rejected.

---

## Final Words

Naiogram treats Telegram bots as **serious software systems**.

Not scripts.
Not toys.
Not handlers glued together.

Applications deserve architecture.
Architecture deserves discipline.

This is Naiogram.
