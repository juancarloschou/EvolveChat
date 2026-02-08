# Frontend — EvolveChat

React web (and optionally mobile) application for chat, feedback, and admin.

## Role

- **Chat UI:** Send messages, display assistant replies, optional streaming.
- **Feedback:** 👍/👎 (or similar) per message; submit to API.
- **Memory viewer:** Show what the system “remembers” for the user (if exposed).
- **Admin:** Dashboard for usage, feedback stats, conversation history, errors, LoRA/rollback (Epic 5).

## Stack

- **React** (Vite or CRA)
- **State:** React state / Context or Redux/Zustand as needed
- **HTTP:** fetch or axios → API Gateway
- **Real-time (optional):** WebSockets or SignalR for streaming
- **Auth:** JWT (store securely); login flow or SSO as per project

## Structure (to be created)

```
frontend/
├── src/
│   ├── components/   # Chat, Message, FeedbackButton, etc.
│   ├── pages/        # Chat, Admin, Dashboard
│   ├── services/     # API client
│   ├── hooks/
│   └── App.tsx
├── public/
├── tests/
├── Dockerfile
├── package.json
└── README.md (this file)
```

## Backlog

- **Epic 1:** US1.1 (chat), US1.3 (admin stats)
- **Epic 3:** US3.1 (feedback capture)
- **Epic 5:** US5.1 (history), US5.2 (errors), US5.3 (LoRA control)

## Commands (placeholder)

```bash
npm install
npm run dev
npm run build
npm test
```

## CI/CD

- Build and test on PR/push; see repo root and `deployment/` for pipeline.

## Docs

- [API contracts](../../docs/API_CONTRACTS.md)
- [Backlog](../../docs/BACKLOG.md)
