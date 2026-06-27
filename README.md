# 💰 Finance Dashboard Backend

## 🚀 Overview
A backend system for managing financial records with **role-based access control (RBAC)**, analytics, and secure authentication.
Built using FastAPI and MySQL, this project demonstrates backend architecture, API design, and data processing capabilities.

---

## 🧠 Features

### 👤 User Management
- Create and manage users
- Role assignment (Admin, Analyst, Viewer)
- Active / inactive status

---

### 💰 Financial Records
- Create, update, delete (soft delete)
- Filter by type, category, date
- Search functionality
- Pagination support

---

### 📊 Dashboard Analytics
- Total income, expenses, net balance
- Category-wise aggregation
- Monthly trends
- Role-based dashboard views:
  - Viewer → Summary only
  - Analyst → Summary + insights
  - Admin → Full data + recent records

---

### 🔐 Security
- JWT-based authentication
- Role-Based Access Control (RBAC)
- Protected API endpoints

---

### 🗑️ Data Integrity
- Soft delete implementation (`is_deleted`)
- Audit fields (`created_at`, `updated_at`)

---

## ⚙️ Tech Stack

- **Backend:** FastAPI (Python)
- **Database:** MySQL
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Authentication:** JWT (python-jose)
- **Password Handling:** passlib (bcrypt)

---

## 📁 Project Structure

```
finance_backend/
│
├── app/
│   ├── main.py
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── routes/
│   ├── services/
│   ├── core/
│
├── .env
├── requirements.txt
└── README.md
```

---

## 🔐 User Roles

| Role     | Permissions |
|----------|------------|
| Viewer   | View dashboard summary |
| Analyst  | View records + analytics |
| Admin    | Full access (users + records) |

---

## 📡 API Endpoints

### 🔑 Authentication
- `POST /login` → Login and get JWT token

---

### 👤 Users (Admin only)
- `POST /users` → Create user
- `GET /users` → Get all users

---

### 💰 Records
- `POST /records` → Create record (Admin)
- `GET /records` → View records (Admin, Analyst)
- `DELETE /records/{id}` → Soft delete (Admin)
- `PUT /records/restore/{id}` → Restore record (Admin)

---

### 📊 Dashboard
- `GET /dashboard/overview` → Role-based dashboard
- `GET /dashboard/summary`
- `GET /dashboard/categories`
- `GET /dashboard/trends`

---

## 🔍 Query Parameters (Records)

- `type` → income / expense
- `category`
- `start_date`, `end_date`
- `page`, `limit`
- `search`

---

## 🛠️ Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/finance-backend.git
cd finance-backend
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create `.env` file:

```
DATABASE_URL=mysql+pymysql://root:password@localhost/finance_db
SECRET_KEY=mysecretkey
```

---

### 5. Run Server

```bash
uvicorn app.main:app --reload
```

---

### 6. Access API Docs

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Testing

* Use Swagger UI for testing APIs
* Authenticate using `/login`
* Use **Authorize 🔒** button to pass JWT token

---

## 🧠 Key Highlights

* Clean architecture with separation of concerns
* Dependency injection for DB and RBAC
* SQL aggregation for analytics
* Scalable query design with filtering & pagination
* Secure authentication with JWT

---

## 🎯 Future Improvements

* Unit & integration testing
* Dockerization
* Deployment (Render / AWS)
* Caching (Redis)
* Audit log tracking

---

## 👨‍💻 Author

Sai (B.Tech CSE)
