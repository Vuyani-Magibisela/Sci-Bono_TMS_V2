# Sci-Bono Training Management System (V2) - Train the Trainer

An interactive web-based educational platform designed to teach STEAM concepts, electronics, robotics, and programming to students (Grade 4-9) and trainers. This project uses **Django** to deliver structured learning modules with rich visuals, interactive examples, and practical projects.

## 🚀 Features

*   **Interactive Learning Modules**: Structured lessons covering specific topics in electronics and programming.
*   **Visual Documentation**: High-quality wiring diagrams, circuit schematics, and component pinouts.
*   **Code Examples**: Copy-and-paste Arduino code with detailed line-by-line explanations.
*   **Safety First**: Prominent warnings and safety guidelines for handling electronic components.
*   **Project-Based Learning**: Each module culminates in a hands-on "Final Project" combining all learned concepts.

## 📚 Course Modules

### ⚡ Topic 1: Electronics Fundamentals & Arduino
*   **Introduction**: Voltage, Current, and Resistance (Ohm's Law).
*   **Components**: Resistors, LEDs, Breadboards, and specialized tools.
*   **Skills**: Reading resistor color codes, understanding circuit diagrams, and breadboarding.

### 🎛️ Topic 2: Digital Input & Analog Concepts
*   **Digital Logic**: Using buttons and switches as input devices.
*   **Analog Signals**: Reading variable data from sensors (LDRs, Potentiometers).
*   **Output Control**: Using PWM (Pulse Width Modulation) for fading LEDs.
*   **Project**: **Smart Street Lamp** (Automatic lighting system).

### 🤖 Topic 3: Motors, Movement & Automation
*   **Motion**: Controlling Servo motors (precise angles) and DC motors (continuous rotation).
*   **Drivers**: Using L298N motor drivers for high-current loads.
*   **Sensing**: Measuring distance with Ultrasonic sensors (echolocation).
*   **Project**: **Distance Warning System** (Parking sensor with visual/audio alerts).

## 🛠️ Technology Stack

*   **Backend**: Django 5 (Python Framework)
*   **Frontend**: HTML5, CSS3 (Custom responsive design)
*   **Database**: SQLite (Default)
*   **Version Control**: Git

## 💻 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/Vuyani-Magibisela/Sci-Bono_TMS_V2.git
    cd Sci-Bono_TMS_V2
    ```

2.  **Create a Virtual Environment** (Recommended)
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply Database Migrations**
    ```bash
    python manage.py migrate
    ```

5.  **Run the Development Server**
    ```bash
    python manage.py runserver
    ```

6.  **Access the Application**
    Open your browser and navigate to: `http://127.0.0.1:8000/`

## 📁 Project Structure

```
├── modules/               # Django app for course content
│   ├── urls.py            # URL routing for modules
│   └── views.py           # Logic for rendering module pages
├── static/
│   ├── css/               # Stylesheets (module-specific and global)
│   └── images/            # Assets and diagrams
├── templates/             # HTML Templates
│   ├── base.html          # Base layout (header, footer)
│   ├── index.html         # Main dashboard
│   └── modules/           # Topic-specific templates
│       ├── topic01/       # Electronics fundamentals
│       ├── topic02/       # Digital & Analog
│       └── topic03/       # Motors & Automation
├── manage.py              # Django entry point
└── requirements.txt       # Python dependencies
```

## 🤝 Contributing

1.  Fork the repository
2.  Create your feature branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
