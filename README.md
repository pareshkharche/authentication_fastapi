# FastAPI Authentication & Role-Based Access System

A comprehensive user authentication and authorization system built with FastAPI and PostgreSQL, featuring JWT tokens, role-based access control, and email-based password reset.

## 🚀 Features

### Authentication
- **User Signup/Login** with secure password hashing (bcrypt)
- **JWT Token-based authentication** with configurable expiration
- **Password reset via email** with secure token generation
- **Session management** with last login tracking
- **Email verification system** (ready for implementation)

### Role-Based Access Control
- **Three user roles**: Admin, Manager, User
- **Route-level protection** with role-based middleware
- **Hierarchical permissions** (Admin > Manager > User)
- **Role management** through admin interface

### User Management
- **Profile management** (update email, full name)
- **Password change** with current password verification
- **Account deactivation** (soft delete)
- **Admin user management** with full CRUD operations

### Security Features
- **Password strength validation**
- **Secure JWT tokens** with HS256 algorithm
- **Protected routes** with bearer token authentication
- **Input validation** with Pydantic schemas
- **SQL injection protection** via SQLAlchemy ORM

## 📁 Project Structure

```
auth-system/
├── main.py              # FastAPI application entry point
├── database.py          # Database configuration and session management
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic schemas for validation
├── routers/
│   ├── auth.py         # Authentication routes (signup, login, reset)
│   ├── users.py        # User profile management routes
│   └── admin.py        # Admin-only routes for user management
├── utils/
│   ├── auth.py         # Authentication utilities and dependencies
│   └── email.py        # Email sending utilities
├── requirements.txt     # Python dependencies
├── docker-compose.yml   # Docker configuration
├── .env.example        # Environment variables template
└── test_auth.py        # Test suite
```

## 🛠️ Setup & Installation

### 1. Clone and Install Dependencies

```bash
git clone <your-repo>
cd auth-system
pip install -r requirements.txt
```

### 2. Environment Configuration

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Update `.env` with your settings:
- Database URL (PostgreSQL connection string)
- JWT secret key (generate a secure random key)
- SMTP settings for email functionality

### 3. Database Setup

**Option A: PostgreSQL (Recommended for production)**
```bash
# Install PostgreSQL and create database
createdb auth_db
# Update DATABASE_URL in .env
```

**Option B: Docker (Easy setup)**
```bash
docker-compose up -d
```

**Option C: SQLite (Development only)**
```bash
# Uncomment SQLite configuration in database.py
```

### 4. Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

### Interactive Documentation
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Key Endpoints

#### Authentication
- `POST /api/auth/signup` - Create new user account
- `POST /api/auth/login` - User login
- `POST /api/auth/forgot-password` - Request password reset
- `POST /api/auth/reset-password` - Reset password with token

#### User Management
- `GET /api/users/me` - Get current user profile
- `PUT /api/users/me` - Update current user profile
- `POST /api/users/change-password` - Change password
- `DELETE /api/users/me` - Deactivate account

#### Admin Routes (Admin/Manager only)
- `GET /api/admin/users` - List all users with filters
- `GET /api/admin/users/{user_id}` - Get user by ID
- `PUT /api/admin/users/{user_id}` - Update user (Admin only)
- `DELETE /api/admin/users/{user_id}` - Deactivate user (Admin only)
- `GET /api/admin/stats` - Get user statistics (Admin only)

## 🔐 Authentication Flow

### 1. User Registration
```bash
curl -X POST "http://localhost:8000/api/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "SecurePass123",
    "full_name": "John Doe"
  }'
```

### 2. User Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "password": "SecurePass123"
  }'
```

### 3. Access Protected Routes
```bash
curl -X GET "http://localhost:8000/api/users/me" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## 🧪 Testing

Run the test suite:

```bash
pytest test_auth.py -v
```

The tests cover:
- User registration and login
- Token-based authentication
- Password validation
- Role-based access control
- Error handling

## 🚀 Deployment

### Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up --build

# Or build manually
docker build -t auth-api .
docker run -p 8000:8000 auth-api
```

### Production Considerations
1. **Environment Variables**: Set secure values for production
2. **Database**: Use PostgreSQL with proper connection pooling
3. **HTTPS**: Enable SSL/TLS encryption
4. **Rate Limiting**: Implement rate limiting for auth endpoints
5. **Monitoring**: Add logging and monitoring
6. **Email Service**: Configure a reliable email service provider

## 🔧 Configuration

### Key Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Required |
| `SECRET_KEY` | JWT signing secret | Required |
| `SMTP_SERVER` | Email server hostname | smtp.gmail.com |
| `SMTP_PORT` | Email server port | 587 |
| `SMTP_USERNAME` | Email username | Required |
| `SMTP_PASSWORD` | Email password | Required |

### JWT Configuration
- **Algorithm**: HS256
- **Expiration**: 30 minutes (configurable)
- **Auto-refresh**: Not implemented (can be added)

### Password Requirements
- Minimum 8 characters
- At least 1 uppercase letter
- At least 1 digit
- Case-sensitive validation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with tests
4. Submit a pull request

## 📋 TODO / Future Enhancements

- [ ] Email verification for new accounts
- [ ] Two-factor authentication (2FA)
- [ ] OAuth integration (Google, GitHub)
- [ ] Rate limiting middleware
- [ ] Audit logging for admin actions
- [ ] User activity tracking
- [ ] Token refresh mechanism
- [ ] Account lockout after failed attempts
- [ ] GDPR compliance features

## 📄 License

MIT License - feel free to use this project for learning and commercial purposes.

---

**Perfect for showcasing in backend developer interviews!** This project demonstrates:
- Modern Python web development with FastAPI
- Database design and ORM usage
- Security best practices
- Authentication and authorization
- API design and documentation
- Testing and deployment
- Production-ready code structure