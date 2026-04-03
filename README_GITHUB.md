# 🏦 Finance Backend API

A complete, production-ready Finance Management Backend API built with FastAPI, featuring user authentication, role-based access control, advanced financial record management, and real-time analytics.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

### Core Functionality
- ✅ **JWT Authentication** - Secure token-based authentication with Bearer tokens
- ✅ **Role-Based Access Control** - Three-tier permission system (Admin, Analyst, Viewer)
- ✅ **Financial Records CRUD** - Complete Create, Read, Update, Delete operations
- ✅ **Soft Delete** - Logical deletion with audit trail (is_deleted flag + deleted_at timestamp)
- ✅ **Advanced Search** - Full-text search across category and notes fields
- ✅ **Pagination** - Offset-based pagination with configurable limits
- ✅ **Rate Limiting** - IP-based request throttling to prevent abuse
- ✅ **Dashboard Analytics** - Real-time income/expense summaries with category breakdowns
- ✅ **Web Interface** - Responsive HTML/CSS/JavaScript dashboard

### Additional Features
- ✅ **Auto-Generated API Documentation** - Interactive Swagger UI and ReDoc
- ✅ **Comprehensive Testing** - 20+ unit and integration tests
- ✅ **Input Validation** - Pydantic schemas for all request/response data
- ✅ **Password Security** - Bcrypt hashing with proper salting
- ✅ **CORS Support** - Cross-origin resource sharing for frontend integration
- ✅ **Database Persistence** - SQLite with SQLAlchemy ORM
- ✅ **Error Handling** - Comprehensive error responses with meaningful messages

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd finance-backend
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Initialize the database**
```bash
python init_db.py
```

4. **Run the server**
```bash
python app/main.py
```

The API will start on `http://127.0.0.1:8003`

---

## 📖 Usage

### Access the Application

| URL | Purpose |
|-----|---------|
| `http://127.0.0.1:8003` | Web Dashboard |
| `http://127.0.0.1:8003/docs` | Swagger API Documentation |
| `http://127.0.0.1:8003/redoc` | ReDoc API Documentation |

### Test Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | `admin` | `adminpass` |
| Analyst | `analyst` | `analystpass` |
| Viewer | `viewer` | `viewerpass` |

### API Examples

#### Authentication
```bash
# Get access token
curl -X POST "http://127.0.0.1:8003/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=adminpass"
```

#### Create Financial Record
```bash
curl -X POST "http://127.0.0.1:8003/records/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000.0,
    "type": "income",
    "category": "salary",
    "date": "2024-01-01T00:00:00",
    "notes": "Monthly salary"
  }'
```

#### Search Records
```bash
curl -X GET "http://127.0.0.1:8003/records/?search=groceries&type=expense" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

#### Get Dashboard Summary
```bash
curl -X GET "http://127.0.0.1:8003/dashboard/summary" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## 🧪 Testing

### Run All Tests
```bash
pytest tests/
```

### Run Specific Test File
```bash
pytest tests/test_crud_records.py -v
```

### Run with Coverage
```bash
pytest tests/ --cov=app --cov-report=html
```

### Test Files
- `tests/test_crud_users.py` - User CRUD operations
- `tests/test_crud_records.py` - Record CRUD and soft delete
- `tests/test_api_endpoints.py` - API endpoint integration tests

---

## 📁 Project Structure

```
finance-backend/
├── app/
│   ├── main.py                 # FastAPI application with rate limiting
│   ├── models.py               # SQLAlchemy models with soft delete
│   ├── schemas.py              # Pydantic schemas
│   ├── crud.py                 # Database operations with search
│   ├── auth.py                 # JWT authentication logic
│   ├── dependencies.py         # Dependency injection
│   ├── database.py             # Database configuration
│   └── routers/
│       ├── auth.py             # Authentication endpoints
│       ├── users.py            # User management endpoints
│       ├── records.py          # Financial records endpoints
│       └── dashboard.py        # Analytics endpoints
├── frontend/
│   └── index.html              # Web dashboard interface
├── tests/
│   ├── conftest.py             # Pytest configuration and fixtures
│   ├── test_crud_users.py      # User tests
│   ├── test_crud_records.py    # Record tests (20+ cases)
│   └── test_api_endpoints.py   # API endpoint tests
├── requirements.txt            # Project dependencies
├── init_db.py                  # Database initialization script
├── README.md                   # This file
├── FEATURES.md                 # Detailed feature documentation
└── .gitignore                  # Git ignore rules
```

---

## 🔐 Security Features

- ✅ JWT token-based authentication
- ✅ Bcrypt password hashing
- ✅ Role-based access control
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ Request rate limiting
- ✅ CORS protection
- ✅ Soft delete audit trail
- ✅ User data isolation

---

## 📊 API Endpoints

### Authentication
```
POST   /auth/token           Get access token
```

### Users
```
GET    /users/               List all users (admin only)
POST   /users/               Create user (admin only)
GET    /users/me             Get current user info
GET    /users/{id}           Get user by ID
```

### Financial Records
```
GET    /records/             List records with filters & search
POST   /records/             Create new record
GET    /records/{id}         Get specific record
PUT    /records/{id}         Update record
DELETE /records/{id}         Soft delete record
```

### Dashboard
```
GET    /dashboard/summary    Get analytics and summaries
```

---

## 🎯 Query Parameters

### Records Endpoint
- `skip` - Number of records to skip (default: 0)
- `limit` - Number of records to return (default: 100)
- `type` - Filter by income/expense
- `category` - Filter by exact category
- `search` - Search in category and notes (case-insensitive)
- `date_from` - Transactions from this date
- `date_to` - Transactions until this date

### Example
```
GET /records/?skip=0&limit=20&type=expense&search=food&date_from=2024-01-01
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|-----------|---------|
| FastAPI | Web framework |
| Uvicorn | ASGI server |
| SQLAlchemy | ORM and database toolkit |
| SQLite | Database |
| Pydantic | Data validation |
| python-jose | JWT authentication |
| passlib | Password hashing |
| slowapi | Rate limiting |
| pytest | Testing framework |
| httpx | HTTP testing client |

---

## 📦 Dependencies

See `requirements.txt` for the complete list:
- fastapi
- uvicorn[standard]
- sqlalchemy
- alembic
- python-jose[cryptography]
- passlib[bcrypt]
- pydantic
- slowapi
- pytest
- pytest-asyncio
- httpx
- python-multipart

---

## 🔄 Soft Delete Behavior

When a record is deleted:
1. The `is_deleted` flag is set to `True`
2. The `deleted_at` timestamp is recorded
3. The record is excluded from all queries
4. The record remains in the database for audit purposes
5. Data can be recovered if needed

---

## 📈 Dashboard Features

- **Real-time Summaries**
  - Total income
  - Total expenses
  - Net balance
  - Category-wise breakdown

- **Recent Activity Feed**
  - Latest transactions
  - Sorted by date
  - Limited to 10 most recent

- **Category Totals**
  - Spending by category
  - Helps identify patterns

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

Created with ❤️ in 2024

---

## 📞 Support

For issues, questions, or suggestions, please create an issue on GitHub.

---

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [JWT Authentication](https://tools.ietf.org/html/rfc7519)
- [Pytest Documentation](https://docs.pytest.org/)

---

## ✅ Checklist for GitHub Upload

- ✅ Complete API implementation
- ✅ Web interface with dashboard
- ✅ Comprehensive testing suite
- ✅ Auto-generated API documentation
- ✅ All optional enhancements implemented
- ✅ Security best practices
- ✅ Database persistence
- ✅ Error handling
- ✅ Input validation
- ✅ README documentation

**Status: PRODUCTION READY** 🚀

---

## 📊 Feature Completeness

| Feature | Status |
|---------|--------|
| Authentication | ✅ |
| Pagination | ✅ |
| Search | ✅ |
| Soft Delete | ✅ |
| Rate Limiting | ✅ |
| Unit Tests | ✅ |
| Integration Tests | ✅ |
| API Documentation | ✅ |
| Web Interface | ✅ |
| RBAC | ✅ |
| Dashboard | ✅ |
| Error Handling | ✅ |

---

**Built with FastAPI • Tested with Pytest • Documented with Swagger**
