# HookRelay 🚀

### Reliable Webhook Delivery Platform

**Never lose an event just because a receiver is temporarily unavailable.**

HookRelay is a backend engineering project focused on building a reliable webhook delivery system. It aims to receive events from applications, store them safely, deliver them to destination services, and automatically retry failed deliveries.

---

## 💡 The Problem

Modern applications communicate through webhooks.

For example, when a customer completes a payment, a payment service sends an event to an e-commerce application.

But what happens if the receiving application is offline?

- The webhook request may fail.
- The event may never reach its destination.
- Important business operations may be missed.

A basic webhook receiver does not automatically solve this problem.

## 🎯 Our Solution

HookRelay aims to solve webhook delivery failures through:

- **Persistent Event Storage** – Save incoming events in a database.
- **Automatic Retries** – Retry failed deliveries.
- **Delivery Tracking** – Track pending, successful and failed events.
- **Event Replay** – Allow failed events to be sent again.
- **Secure Communication** – Verify webhook authenticity using signatures.

## 🏗️ Planned Architecture

```text
Payment Application
        |
        | Webhook Event
        v
   HookRelay API
        |
        v
    PostgreSQL
        |
        v
 Background Worker
        |
        v
 Destination Application
```

## 🛠️ Technology Stack

| Technology   | Purpose                            |
| ------------ | ---------------------------------- |
| Python       | Backend development                |
| FastAPI      | REST API development               |
| Uvicorn      | ASGI application server            |
| PostgreSQL   | Persistent event storage (planned) |
| Docker       | Containerization (planned)         |
| Git & GitHub | Version control                    |

## ✅ Current Progress

- [x] Initial FastAPI application
- [x] Basic health-check endpoint
- [x] Webhook receiving endpoint (`POST /hook`)
- [x] Receive and print JSON event payloads
- [ ] PostgreSQL event persistence
- [ ] Background delivery worker
- [ ] Automatic retry mechanism
- [ ] Delivery status tracking
- [ ] Dead-letter queue
- [ ] Webhook signature verification
- [ ] Event replay functionality
- [ ] Automated testing and deployment

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd HookRelay
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install fastapi uvicorn
```

### 5. Start the application

```bash
python -m uvicorn receiver:app --reload
```

### 6. Explore the API

Open:

`http://127.0.0.1:8000/docs`

## 🧪 Example Webhook Event

**Request**

`POST /hook`

```json
{
  "event": "payment_success",
  "order_id": 101,
  "amount": 499
}
```

**Current response**

```json
{
  "ok": true
}
```

The current prototype receives and prints the event. Persistent storage and reliable delivery are planned development milestones.

## 🎓 Learning Objectives

This project explores practical backend engineering concepts:

- HTTP methods and REST APIs
- Client-server communication
- Database design and transactions
- Asynchronous background processing
- Retry strategies and exponential backoff
- Idempotency and duplicate event handling
- API security and HMAC signatures
- Docker and automated testing

## 📌 Project Status

**Under Active Development**

HookRelay is an educational portfolio project being developed incrementally, starting with a basic webhook receiver and progressing toward a reliable event delivery platform.

---

