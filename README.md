# 🌱 Smart Agriculture Management System

<img width="1366" height="768" alt="1" src="https://github.com/user-attachments/assets/50ec9a7e-9438-464c-861b-f818135fe1c2" />
<img width="1366" height="768" alt="2" src="https://github.com/user-attachments/assets/0e0e750b-29a0-4ae9-a894-5adfd265f919" />
<img width="1366" height="768" alt="3" src="https://github.com/user-attachments/assets/c914c1c4-2e24-4279-b622-3fbc6aea7197" />
<img width="1366" height="768" alt="4" src="https://github.com/user-attachments/assets/890f2502-455f-4dc6-8432-87155b3df00b" />
<img width="1366" height="768" alt="6" src="https://github.com/user-attachments/assets/4fdf3af8-f1f6-4a22-a7ad-5d981aea589b" />

A web-based **Smart Agriculture Management System** developed using Django to simplify and streamline farm management operations. The system helps farmers manage crops, fields, daily farm activities, inventory, harvest records, and expenses through a centralized platform.

The application provides an intuitive dashboard with visual insights into farm operations, inventory movements, harvest performance, and financial records.

---

## 🚀 Features

### 📊 Dashboard
- Overview of important farm statistics.
- Monthly harvest performance visualization.
- Monthly Stock-In and Stock-Out analytics.
- Net farm profit calculation.
- Centralized farm activity monitoring.

### 🌾 Crop Management
- Add, view, update, and delete crops.
- Organize crops using categories.
- Maintain crop-related information.

### 🏞️ Field Management
- Create and manage farm fields.
- View individual field details.
- Update and delete field information.

### 🚜 Farm Activity Management
- Record daily agricultural activities.
- Manage farm operation records.
- View, update, and delete activities.

### 📦 Inventory Management
- Manage agricultural inventory.
- Track available stock quantities.
- Search and filter inventory items.
- Stock-In and Stock-Out operations.
- Maintain inventory transaction history.
- Pagination for inventory records.

### 🌱 Harvest Management
- Maintain harvest records.
- Associate harvest records with crops.
- Record harvest dates and quantities.
- Track harvest quality and selling prices.

### 💰 Expense Management
- Record farm-related expenses.
- Maintain financial records.
- Monitor farm expenditure.

### 🔐 Authentication
- User authentication.
- Login and logout functionality.
- Django admin integration.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| SQLite | Database |
| HTML5 | Page structure |
| Tailwind CSS | UI styling |
| DaisyUI | UI components |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control |

---

## 📁 Project Structure

```text
Smart-Agriculture-System-using-Django/
│
├── accounts/
├── activities/
├── config/
├── crops/
├── dashboard/
├── farm_records/
├── fields/
├── inventory/
│
├── static/
│   └── css/
│       ├── input.css
│       └── output.css
│
├── templates/
│   └── base.html
│
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/CodeofAJ/Smart-Agriculture-System-using-Django.git
```

### 2. Navigate to the project directory

```bash
cd Smart-Agriculture-System-using-Django
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

---

## 📸 Application Screenshots

Screenshots of the application will be added here.

| Dashboard | Crop Management |
|---|---|
| Coming Soon | Coming Soon |

| Inventory Management | Farm Records |
|---|---|
| Coming Soon | Coming Soon |

---

## 🎯 Project Objectives

- Simplify agricultural and farm management operations.
- Centralize crop, field, and inventory information.
- Improve inventory tracking and stock management.
- Maintain accurate harvest and expense records.
- Provide visual insights into farm productivity and financial performance.

---

## 🔮 Future Improvements

- Weather forecasting integration.
- Automated irrigation monitoring.
- Crop disease detection.
- Advanced agricultural analytics.
- Celery and Redis-based background processing.
- Role-based access control.
- Production deployment and cloud hosting.

---

## 👨‍💻 Developer

**Developed by CodeofAJ**

GitHub: https://github.com/CodeofAJ

---

## 📄 License

This project is developed for educational and portfolio purposes.
