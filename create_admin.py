# create_admin.py - Create an admin user for testing
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import User, UserRole, Base
from utils.auth import get_password_hash

def create_admin_user():
    """Create an admin user for testing"""
    db = SessionLocal()
    
    try:
        # Check if admin already exists
        admin = db.query(User).filter(User.username == "admin").first()
        if admin:
            print("❌ Admin user already exists!")
            return
        
        # Create admin user
        admin_user = User(
            username="admin",
            email="admin@example.com",
            hashed_password=get_password_hash("AdminPass123"),
            full_name="System Administrator",
            role=UserRole.ADMIN,
            is_active=True,
            is_verified=True
        )
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        print("✅ Admin user created successfully!")
        print("Username: admin")
        print("Password: AdminPass123")
        print("Role: ADMIN")
        
    except Exception as e:
        print(f"❌ Error creating admin: {e}")
        db.rollback()
    
    finally:
        db.close()

def create_manager_user():
    """Create a manager user for testing"""
    db = SessionLocal()
    
    try:
        # Check if manager already exists
        manager = db.query(User).filter(User.username == "manager").first()
        if manager:
            print("❌ Manager user already exists!")
            return
        
        # Create manager user
        manager_user = User(
            username="manager",
            email="manager@example.com",
            hashed_password=get_password_hash("ManagerPass123"),
            full_name="Department Manager",
            role=UserRole.MANAGER,
            is_active=True,
            is_verified=True
        )
        
        db.add(manager_user)
        db.commit()
        db.refresh(manager_user)
        
        print("✅ Manager user created successfully!")
        print("Username: manager")
        print("Password: ManagerPass123")
        print("Role: MANAGER")
        
    except Exception as e:
        print(f"❌ Error creating manager: {e}")
        db.rollback()
    
    finally:
        db.close()

if __name__ == "__main__":
    print("Creating test users...")
    create_admin_user()
    create_manager_user()
    print("\n🎉 Test users created! You can now test role-based access.")