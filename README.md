# 🏥 Clinic Queue System
### PROG103 — Principles of Structured Programming
**Limkokwing University of Creative Technology — Sierra Leone**
Semester 02 | March 2026 to July 2026

---

## 👥 Group Members
| Name | Role |
|------|------|
| Marian Nyandebo | Lead Developer |
| Joseph Kambay | Database & Testing |
| Elizabeth Alice Dimoh | UI Design & Documentation |

---

## 📌 Project Overview
The Clinic Queue System is a GUI-based desktop application
built with Python and tkinter. It provides a digital solution
for managing patient queues in public health clinics across
Sierra Leone — helping reduce waiting times and improve
record keeping in under-resourced health facilities.

---

## 🌍 SDG Alignment
This project aligns with **SDG 3 — Good Health and Well Being.**

Sierra Leone faces serious challenges in healthcare delivery,
including long patient waiting times, poor record management,
and limited access to health data. This system addresses
these problems by digitizing the clinic queue process,
making it faster, more organized, and more accessible
for both patients and health workers.

---

## ✅ Features
- 🔐 Secure login page with credential validation
- 📋 Dashboard with 20+ patient records
- 🔍 Search patients by name, contact or status
- 🔽 Filter by gender, status and date
- 📊 Data visualization — Bar Chart, Pie Chart, Line Graph
- 📄 PDF report generation — Weekly, Monthly, Yearly
- 🗄️ SQLite database for local data storage
- ➕ Add new patients with full details

---

## 🖥️ How to Run

### Requirements
- Python 3.x
- tkinter (built into Python)
- matplotlib
- reportlab

### Installation
```
pip install matplotlib reportlab
```

### Run the app
```
python main.py
```

### Default Login
- **Username:** admin
- **Password:** clinic123

---

## 📁 Project Structure
```
ClinicQueueSystem/
│
├── main.py          — Login page and Dashboard
├── database.py      — SQLite database and all data functions
├── charts.py        — Bar chart, Pie chart, Line graph
├── pdf_report.py    — PDF report generation
├── clinic.db        — SQLite database file (auto created)
└── README.md        — Project documentation
```

---

## 🛠️ Technologies Used
| Technology | Purpose |
|------------|---------|
| Python 3 | Main programming language |
| tkinter | GUI framework |
| SQLite3 | Local database |
| matplotlib | Data visualization |
| reportlab | PDF generation |

---

## 📋 Structured Programming Concepts Used
- ✅ Variables and constants
- ✅ Data types
- ✅ Decision structures (if, elif, else)
- ✅ Iteration (loops)
- ✅ User defined functions (10+ functions per file)
- ✅ Modular programming (4 separate files)

---

## 📜 License
This project is licensed under the **MIT License.**
Open source and free to use for educational purposes.

---

## 👨‍🏫 Examiner
Elijah Fullah | elijah.fullah@limkokwing.edu.sl

*Submitted: Week 11 | Academic Year 2026*