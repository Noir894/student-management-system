# Student Management System (Python + MySQL)

Ek simple console-based Student Management System jo Python aur MySQL use karta hai. Isme student ka data **Add, View, Search, Update, Delete** kar sakte ho.

## Features
- Add Student
- View All Students
- Search Student (Roll No ya Name se)
- Update Student
- Delete Student
- View Students by Course

## Requirements
- Python 3.8+
- MySQL Server installed aur running

## Setup Steps

### 1. MySQL Database Setup
Pehle MySQL mein database aur table banao. Terminal mein ye command chalao:

```bash
mysql -u root -p < db_setup.sql
```

Ya phir MySQL Workbench mein `db_setup.sql` file open karke run kar do.

### 2. Python Dependencies Install Karo
```bash
pip install -r requirements.txt
```

### 3. Database Config Update Karo
`config.py` file open karo aur apna MySQL username/password daalo:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "student_management"
}
```

### 4. Program Run Karo
```bash
python student_management.py
```

## File Structure
```
student_management_system/
├── db_setup.sql          # Database aur table banane ka script
├── config.py             # MySQL connection settings
├── student_management.py # Main program (yahi run karna hai)
├── requirements.txt       # Python dependencies
└── README.md              # Ye file
```

## Database Schema

**Table: students**

| Column     | Type          | Description          |
|------------|---------------|-----------------------|
| id         | INT (PK)      | Auto-increment ID     |
| roll_no    | VARCHAR(20)   | Unique roll number    |
| name       | VARCHAR(100)  | Student ka naam       |
| course     | VARCHAR(100)  | Course ka naam        |
| semester   | INT           | Current semester      |
| email      | VARCHAR(100)  | Email address         |
| phone      | VARCHAR(15)   | Phone number          |
| address    | VARCHAR(255)  | Address               |
| dob        | DATE          | Date of birth         |
| created_at | TIMESTAMP     | Record create hone ka time |

## Troubleshooting
- **"Access denied for user"** → `config.py` mein username/password check karo.
- **"Unknown database"** → `db_setup.sql` script pehle run karo.
- **"ModuleNotFoundError: mysql"** → `pip install -r requirements.txt` chalao.

## Future Improvements (Optional)
- GUI version (Tkinter ya PyQt se)
- Attendance tracking module
- Marks/Grade management
- Export data to Excel/PDF
