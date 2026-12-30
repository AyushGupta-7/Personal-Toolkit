# 🚀 Personal-Toolkit | Python Developer Toolkit

**Personal-Toolkit** is a Python-based command-line application that combines user profile management, task management, JSON-based data storage, and external API integrations into a single application.

The project is designed to bring together core Python concepts such as Object-Oriented Programming (OOP), file handling, JSON, REST APIs, exception handling, and modular programming.

## ✨ Features

### 👤 1. User Profile Management

Manage user profiles with complete CRUD (Create, Read, Update, Delete) functionality.

- Create a user profile.
- View existing profile information.
- Update user details and skills.
- Delete user profiles.
- Store profile information permanently using JSON.

**User Information:**
- Name
- Username
- Email
- Skills
- City

### 📋 2. Task Management

Manage daily activities and development tasks through an integrated task manager.

- Add new tasks.
- View all existing tasks.
- Update existing tasks.
- Mark tasks as completed.
- Delete tasks.
- Track task completion status.
- Associate tasks with users.
- Store task information permanently using JSON.

**Task Information:**
- Task ID
- Task Description
- Completion Status (Pending / Completed)
- Associated User

### 💾 3. JSON Data Storage

- Store user information in `users.json`.
- Store task information in `tasks.json`.
- Load previously saved data when the application starts.
- Maintain data between application sessions.
- Handle missing JSON files gracefully.

### 🌐 4. Developer Utilities

**GitHub Profile Viewer**
- Fetch GitHub user information.
- Display public repositories.
- View followers and following.
- Access GitHub profile URLs.

**Weather Information**
- Fetch weather information using the Open-Meteo API.
- Search weather by city.
- Display temperature, weather conditions, and wind speed.

**Currency Converter**
- Retrieve current exchange rates.
- Convert currencies.
- Calculate converted amounts.

### 🛡️ 5. Error Handling

- Handle invalid user inputs.
- Handle missing JSON files.
- Handle invalid task IDs.
- Handle API request failures.
- Handle connection and HTTP errors.
- Prevent unexpected application crashes through exception handling.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OOP | Classes and objects |
| JSON | Data storage |
| Requests | HTTP API requests |
| REST APIs | External data integration |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Personal-Toolkit/
│
├── main.py
│
├── models/
│   ├── user.py
│   └── task.py
│
├── managers/
│   ├── user_manager.py
│   └── task_manager.py
│
├── services/
│   ├── github_api.py
│   ├── weather_api.py
│   └── currency_api.py
│
├── utils/
│   ├── json_handler.py
│   └── error_handler.py
│
├── data/
│   ├── users.json
│   └── tasks.json
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AyushGupta-7/Personal-Toolkit.git
```

### 2. Navigate to the Project Directory

```bash
cd Personal-Toolkit
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python main.py
```

## 🖥️ Application Menu & Workflow

The application provides an interactive, menu-driven command-line interface. Users can access profile management, task management, and developer utilities through the main menu.

### 🏠 Main Menu

```text
================================
       AI DEVELOPER TOOLKIT
================================

1. User Profile Management

2. Task Manager

3. Developer Utilities

4. Exit

Enter your choice:
```

### 👤 User Profile Management

When the user selects option 1:

```text
======= USER PROFILE =======

1. Create Profile
2. View Profile
3. Update Profile
4. Delete Profile
5. Back to Main Menu

Enter your choice:
```

Each option performs the corresponding user profile operation.

### 📋 Task Manager

When the user selects option 2:

```text
======= TASK MANAGER =======

1. Add Task
2. View All Tasks
3. Complete Task
4. Update Task
5. Delete Task
6. Back to Main Menu

Enter your choice:
```

Each option performs the corresponding task management operation.

### 🌐 Developer Utilities

When the user selects option 3:

```text
======= DEVELOPER UTILITIES =======

1. GitHub Profile Viewer
2. Weather Information
3. Currency Converter
4. Back to Main Menu

Enter your choice:
```

Each option allows users to access the respective external API integration.

## 📚 Python Concepts Practiced

This project brings together the following concepts:

- Python fundamentals and data structures.
- Object-Oriented Programming.
- Classes, objects, and methods.
- Encapsulation.
- Functions and modular programming.
- File handling.
- JSON serialization and deserialization.
- HTTP methods and REST API integration.
- API requests and JSON responses.
- Exception handling using `try` and `except`.
- Input validation.
- Virtual environments and dependency management.
- Git and GitHub version control.
- Project organization and modular architecture.

## 🎯 Project Objective

The main objective of Personal-Toolkit is to apply Python fundamentals in a practical, real-world application rather than building isolated programs for individual concepts.

It combines multiple functionalities into one organized application and provides practical experience with Python development, data persistence, API integration, and error handling.

It also serves as a foundation for learning more advanced Python development, API integration, and eventually building AI-powered applications.

## 🚀 Future Improvements

- Add user authentication.
- Introduce task priorities and deadlines.
- Add search and filtering functionality.
- Improve application logging.
- Integrate AI-powered developer assistance.
- Build a graphical user interface or web interface.


- GitHub: [@AyushGupta-7](https://github.com/AyushGupta-7)

---

⭐ If you find this project useful, feel free to explore the repository!
