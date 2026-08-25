# Orbit (Django Channels WebSocket Project Manager)

Orbit is a high-performance, real-time collaborative project management platform. Built with a Django backend utilizing Django Channels for WebSocket broadcasting and a dynamic React frontend, Orbit provides a seamless experience for managing agile boards and tasks synchronously across multiple clients.

## 🎯 Purpose
To demonstrate advanced full-stack real-time capabilities, specifically WebSockets using Django Channels and Redis/In-Memory channel layers, coupled with a React frontend that handles live state updates.

## 📸 Architecture & Workflow

```mermaid
sequenceDiagram
    participant UI as "React Client (KamBoard)"
    participant WS as "Django Channels (KhoborConsumer)"
    participant Group as "Channel Layer Group"
    
    UI->>WS: "Connect (ws://.../jagga_id)"
    WS->>Group: "group_add(jagga_id)"
    
    Note over UI, WS: "User updates a task"
    UI->>WS: "send({ barta: 'Task moved to Done' })"
    WS->>Group: "group_send(jagga_khobor)"
    
    Note over Group: "Broadcast to all connected clients"
    Group-->>WS: "Receive broadcast"
    WS-->>UI: "send({ khobor: 'Task moved to Done' })"
    UI->>UI: "Update React State"
```

## ✨ Features

- **Real-Time Collaboration**: Utilizes `AsyncWebsocketConsumer` via Django Channels. When a user updates a task in a workspace (`Jagga`), the event is pushed to a channel group and instantly broadcasted to all other users viewing that board.
- **Dynamic Board Management**: Users can organize work into customizable paths (`Path`) and tasks (`Kam`). The database models use `ForeignKey` relationships to maintain strict structural integrity.
- **React Class & Functional Components**: The frontend (`KamBoard`) explicitly demonstrates mastery of both modern React Hooks and legacy React Class Components (`DigitalGhori`), combining them in a single view.
- **Secure Architecture**: RESTful API endpoints handle persistent data storage, while WebSockets handle live UI synchronization, providing a scalable architectural pattern.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable naming conventions (e.g., `Jagga` for Workspace, `Kam` for Task, `KhoborConsumer`) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+

### Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/12345Shahid/Orbit-dg-.git
   cd Orbit-dg-
   ```

2. **Backend Setup**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
   ```

3. **Frontend Setup**:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

Access the platform at `http://localhost:5173`. The API is available at `http://localhost:8000/api/`.

## 📜 License
MIT License
