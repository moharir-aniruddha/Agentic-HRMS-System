# 🧠 Agentic HRMS System – Intelligent HR Workflow Automation

Agentic HRMS System is a Python-based Human Resource Management System designed using a tool-oriented architecture.  
It exposes HR operations as programmable tools through a FastMCP server, enabling automation, intelligent workflows, and integration with AI agents.

The system simulates core HR processes such as employee management, leave handling, meeting scheduling, ticket creation, and automated email communication.

---

## 🚀 Features

- Manage employee records programmatically  
- Simulate leave and meeting workflows  
- Create and track HR/IT support tickets  
- Send automated email notifications  
- Modular HR services architecture  
- FastMCP-powered agent tool interface  
- Seeded test data for workflow simulation  
- Extensible and integration-ready design  

---

## 🏗️ Tech Stack

- **Python 3.10+**
- **FastMCP** – Agent tool server framework  
- **SMTP (smtplib)** – Email automation  
- **Python Dotenv** – Environment configuration  
- **Modular Service Architecture** – HR components  

---

## 🧠 How It Works

### 🔹 HR Tool Server Flow

1. The FastMCP server initializes HR service modules.  
2. HR operations are exposed as callable tools.  
3. Users or agents invoke tools programmatically.  
4. Service modules process requests and manage data.  
5. Optional email notifications are triggered.  
6. Structured responses are returned.

### 🔹 HR Workflow Simulation

1. Seed data populates employees, meetings, and tickets.  
2. User performs HR operations via tools.  
3. System processes requests using modular services.  
4. Outputs are structured and automation-ready.

---

## 📂 Project Structure
```
Agentic-HRMS-System/
│
├── hrms/
│ ├── init.py
│ ├── employee_manager.py
│ ├── leave_manager.py
│ ├── meeting_manager.py
│ ├── ticket_manager.py
│ └── schemas.py
│
├── server.py
├── emails.py
├── utils.py
├── main.py
├── pyproject.toml
├── .gitignore
└── README.md
```
---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```
git clone https://github.com/moharir-aniruddha/Agentic-HRMS-System.git
cd Agentic-HRMS-System
```

### 2️⃣ Create Virtual Environment
```
python -m venv venv
```

Activate:

**Windows**
```
venv\Scripts\activate
```

**Mac/Linux**
```
source venv/bin/activate
```


### 3️⃣ Install Dependencies
```
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the root folder and add:
```
CB_EMAIL=your_email@gmail.com
CB_EMAIL_PWD=your_app_password
```

This configuration enables automated email services.

---

## ▶️ Run the Application

Start the FastMCP server:
```
python server.py
```

The system will initialize HR services and expose tool-based operations.

---

## 📌 Usage

### 👤 Employee Operations

- Add new employees  
- Retrieve employee details  
- Manage employee data  

### 🛠️ Ticket Operations

- Create HR or IT support tickets  
- Track employee requests  

### ✉️ Email Operations

- Send automated email notifications  
- Notify employees or managers  

---

## ⚠️ Limitations

- Designed primarily for simulation and learning  
- No persistent database (in-memory workflow)  
- Security and authentication not implemented  
- Not production-ready HR software  

---

## 🔮 Future Improvements

- Database integration  
- Role-based access control  
- Web dashboard interface  
- Deployment support  
- API layer for external integration  
- Advanced workflow automation  

---

## 👨‍💻 Author

**Aniruddha Moharir**  
Final Year Engineering Student  
Focused on AI Systems and Automation  

---

## 📄 License

This project is developed for educational and experimental purposes.
