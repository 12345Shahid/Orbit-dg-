# Orbit - Collaborative Project Management Hub

Orbit is a real-time project management platform designed for teams to collaborate efficiently. Built with a robust Django backend and a dynamic React frontend, Orbit provides a seamless experience for managing boards, tasks, and team interactions.

## Features

- **Real-Time Collaboration**: Instant updates across all clients using Django Channels and WebSockets.
- **Dynamic Boards**: Organize tasks into customizable paths and boards (Jagga/Path).
- **Advanced Task Management**: Track task status, priority, and assignees.
- **Secure Authentication**: JWT-based authentication for secure data access.
- **RESTful API**: Scalable backend architecture using Django REST Framework.
- **Modern Frontend**: Responsive and interactive UI built with React and Bulma.

## Tech Stack

- **Backend**: Python 6.0 (Django), Django REST Framework, Django Channels.
- **Frontend**: React 19.x, Vite, Bulma CSS.
- **Database**: SQLite (Development).
- **Real-time**: WebSockets (Django Channels).

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- npm

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd orbit
   ```

2. **Backend Setup**:
   ```bash
   cd backend
   python3 -m venv venv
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

## Usage

- Access the platform at `http://localhost:5173`.
- The API is available at `http://localhost:8000/api/`.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements.

## License

This project is licensed under the MIT License.
