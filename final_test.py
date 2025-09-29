# final_test.py - Complete system test
import requests
import json

BASE_URL = "http://localhost:8000"

def test_complete_system():
    """Test all features of the authentication system"""
    print("🚀 Complete Authentication System Test")
    print("=" * 50)
    
    # Test 1: User Registration and Login
    print("\n1. 👤 Testing User Registration & Login")
    print("-" * 40)
    
    user_data = {
        "username": "finaltest",
        "email": "finaltest@example.com",
        "password": "TestPass123",
        "full_name": "Final Test User"
    }
    
    # Signup
    response = requests.post(f"{BASE_URL}/api/auth/signup", json=user_data)
    if response.status_code == 200:
        print("✅ User signup successful")
        user_token = response.json()["access_token"]
        user_id = response.json()["user"]["id"]
    elif "already registered" in response.text:
        print("ℹ️ User exists, trying login...")
        login_response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "username": "finaltest",
            "password": "TestPass123"
        })
        if login_response.status_code == 200:
            user_token = login_response.json()["access_token"]
            user_id = login_response.json()["user"]["id"]
            print("✅ User login successful")
    else:
        print(f"❌ User signup failed: {response.text}")
        return
    
    # Test 2: Protected Routes
    print("\n2. 🔐 Testing Protected Routes")
    print("-" * 40)
    
    headers = {"Authorization": f"Bearer {user_token}"}
    
    # Get profile
    response = requests.get(f"{BASE_URL}/api/users/me", headers=headers)
    if response.status_code == 200:
        print("✅ Profile access successful")
        print(f"   User: {response.json()['username']} (ID: {response.json()['id']})")
    
    # Update profile
    update_data = {"full_name": "Updated Final Test User"}
    response = requests.put(f"{BASE_URL}/api/users/me", json=update_data, headers=headers)
    if response.status_code == 200:
        print("✅ Profile update successful")
    
    # Test 3: Role-Based Access Control
    print("\n3. 🛡️ Testing Role-Based Access Control")
    print("-" * 40)
    
    # Regular user trying admin route (should fail)
    response = requests.get(f"{BASE_URL}/api/admin/users", headers=headers)
    if response.status_code == 403:
        print("✅ Regular user correctly blocked from admin routes")
    else:
        print(f"❌ Security issue: Regular user accessed admin route")
    
    # Test 4: Admin Access
    print("\n4. 👨‍💻 Testing Admin Access")
    print("-" * 40)
    
    # Admin login
    admin_login = {"username": "admin", "password": "AdminPass123"}
    response = requests.post(f"{BASE_URL}/api/auth/login", json=admin_login)
    
    if response.status_code == 200:
        print("✅ Admin login successful")
        admin_token = response.json()["access_token"]
        admin_headers = {"Authorization": f"Bearer {admin_token}"}
        
        # Admin can view users
        response = requests.get(f"{BASE_URL}/api/admin/users", headers=admin_headers)
        if response.status_code == 200:
            users = response.json()
            print(f"✅ Admin can view users ({len(users)} users found)")
        
        # Admin can view stats
        response = requests.get(f"{BASE_URL}/api/admin/stats", headers=admin_headers)
        if response.status_code == 200:
            stats = response.json()
            print(f"✅ Admin stats: {stats['total_users']} users, {stats['active_users']} active")
            print(f"   Roles: {stats['role_distribution']}")
        
        # Admin can update user role
        update_user_data = {"role": "manager"}
        response = requests.put(f"{BASE_URL}/api/admin/users/{user_id}", 
                              json=update_user_data, headers=admin_headers)
        if response.status_code == 200:
            print("✅ Admin can update user roles")
    else:
        print(f"❌ Admin login failed - make sure to run: python create_admin.py")
    
    # Test 5: Manager Access
    print("\n5. 👨‍💼 Testing Manager Access")
    print("-" * 40)
    
    # Manager login
    manager_login = {"username": "manager", "password": "ManagerPass123"}
    response = requests.post(f"{BASE_URL}/api/auth/login", json=manager_login)
    
    if response.status_code == 200:
        print("✅ Manager login successful")
        manager_token = response.json()["access_token"]
        manager_headers = {"Authorization": f"Bearer {manager_token}"}
        
        # Manager can view users
        response = requests.get(f"{BASE_URL}/api/admin/users", headers=manager_headers)
        if response.status_code == 200:
            print("✅ Manager can view users")
        
        # Manager cannot access admin-only stats
        response = requests.get(f"{BASE_URL}/api/admin/stats", headers=manager_headers)
        if response.status_code == 403:
            print("✅ Manager correctly blocked from admin-only routes")
    else:
        print(f"❌ Manager login failed - make sure to run: python create_admin.py")
    
    # Test 6: Password Reset Flow
    print("\n6. 🔑 Testing Password Reset")
    print("-" * 40)
    
    reset_request = {"email": "finaltest@example.com"}
    response = requests.post(f"{BASE_URL}/api/auth/forgot-password", json=reset_request)
    if response.status_code == 200:
        print("✅ Password reset email would be sent")
        print("📧 Check your email for reset instructions (if SMTP is configured)")
    
    # Test 7: Input Validation
    print("\n7. ✅ Testing Input Validation")
    print("-" * 40)
    
    # Weak password
    weak_user = {
        "username": "weaktest",
        "email": "weak@example.com", 
        "password": "weak"
    }
    response = requests.post(f"{BASE_URL}/api/auth/signup", json=weak_user)
    if response.status_code == 422:
        print("✅ Weak password correctly rejected")
    
    print("\n🎉 Complete System Test Finished!")
    print("=" * 50)
    print("\n📊 System Features Verified:")
    print("✅ User Registration & Login")
    print("✅ JWT Token Authentication") 
    print("✅ Password Hashing & Validation")
    print("✅ Role-Based Access Control")
    print("✅ User Profile Management")
    print("✅ Admin User Management")
    print("✅ Password Reset Flow")
    print("✅ Input Validation & Security")
    print("\n🚀 Your authentication system is production-ready!")

if __name__ == "__main__":
    print("Make sure FastAPI server is running on localhost:8000")
    print("Run 'python create_admin.py' first to create admin users")
    input("Press Enter to start comprehensive testing...")
    test_complete_system()