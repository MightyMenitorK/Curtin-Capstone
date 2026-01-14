# VisionPlay Hub 🎮🖐️

**VisionPlay Hub** is an innovative, web-based gaming platform that replaces traditional controllers with **computer vision-driven gesture controls**. Developed by **The Woks** (Team 1) as a final-year IT capstone project at Curtin University Dubai, the platform provides an inclusive, immersive, and "touch-free" arcade experience.



---

## 🌟 Key Features

### 🎮 Gesture-Based Gaming
Experience a diverse library of games controlled entirely through hand and facial movements via your webcam:
* **Snake**: Navigate with hand gestures and collect power-ups.
* **Whack-a-Mole**: Uses nose-tip tracking for precise, accessible interaction.
* **Air Hockey**: Features local two-player competitive and co-operative modes.
* **Dessert Slash**: A gesture-based "slicing" arcade game.
* **Surf Dash**: A fast-paced runner requiring quick lane-switching gestures.
* **Tetris**: Use hand signals to rotate and place blocks strategically.
* **Space Wars**: Competitive interstellar combat with movement-based controls.

### ♿ Accessibility & Inclusivity
* **Colorblind Modes**: Specialized visual profiles for Deuteranopia and Protanopia.
* **Alternative Controls**: Nose-tracking options for users with limited hand mobility.
* **UI Customization**: Supports light and dark themes to suit user preferences and environments.

### 🔐 Robust Infrastructure
* **Authentication**: Secure login via Google OAuth and JSON Web Tokens (JWT).
* **Leaderboards**: Real-time global scoring system to track and display high scores.
* **User Profiles**: Persistent storage for progress tracking and personal stats.

---

## 🛠️ Technical Stack



* **Frontend**: React.js (Retro-arcade aesthetic)
* **Backend**: Django (Python-based REST API)
* **Database**: PostgreSQL
* **Computer Vision**: MediaPipe (Hand and Face Mesh tracking)
* **DevOps**: Docker & Docker Compose for containerized deployment

---

## 🚀 Getting Started

### Prerequisites
* Python 3.10+
* Node.js & npm
* PostgreSQL
* A functional webcam

### Installation (Local Development)

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/your-username/VisionPlay-Hub.git](https://github.com/your-username/VisionPlay-Hub.git)
    cd VisionPlay-Hub
    ```

2.  **Backend Setup**
    ```bash
    cd backend
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver
    ```

3.  **Frontend Setup**
    ```bash
    cd ../frontend
    npm install
    npm start
    ```

### Containerized Deployment (Recommended)
The easiest way to run the full stack is using Docker:
```bash
docker-compose up --build
