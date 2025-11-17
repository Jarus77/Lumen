"""
Simple API testing script
Run this after starting the backend to verify it's working
"""
import requests
import json

BASE_URL = "http://localhost:5001/api"
session = requests.Session()

def print_response(response, title="Response"):
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")

def test_health():
    """Test health endpoint"""
    print("\n🏥 Testing Health Endpoint...")
    response = session.get(f"{BASE_URL}/health")
    print_response(response, "Health Check")
    return response.status_code == 200

def test_register():
    """Test user registration"""
    print("\n📝 Testing User Registration...")
    data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "test123",
        "display_name": "Test User"
    }
    response = session.post(f"{BASE_URL}/auth/register", json=data)
    print_response(response, "Register New User")
    return response.status_code == 201

def test_login():
    """Test user login"""
    print("\n🔐 Testing User Login...")
    data = {
        "username": "demo",
        "password": "demo123"
    }
    response = session.post(f"{BASE_URL}/auth/login", json=data)
    print_response(response, "Login with Demo Account")
    return response.status_code == 200

def test_check_auth():
    """Test auth check"""
    print("\n✅ Testing Auth Check...")
    response = session.get(f"{BASE_URL}/auth/check")
    print_response(response, "Check Authentication")
    return response.status_code == 200

def test_create_flask():
    """Test creating a Flask project"""
    print("\n🎬 Testing Create Flask...")
    data = {
        "title": "My Test Video",
        "description": "This is a test video project",
        "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "video_source_type": "youtube",
        "is_public": True
    }
    response = session.post(f"{BASE_URL}/flasks", json=data)
    print_response(response, "Create Flask Project")

    if response.status_code == 201:
        return response.json()['id']
    return None

def test_get_flasks():
    """Test getting all Flask projects"""
    print("\n📋 Testing Get Flasks...")
    response = session.get(f"{BASE_URL}/flasks")
    print_response(response, "Get All Flasks")
    return response.status_code == 200

def test_create_comment(flask_id):
    """Test creating a comment"""
    print("\n💬 Testing Create Comment...")
    data = {
        "text": "This is a test comment!",
        "timestamp": 30.5,
        "comment_type": "text"
    }
    response = session.post(f"{BASE_URL}/flasks/{flask_id}/comments", json=data)
    print_response(response, "Create Comment")
    return response.status_code == 201

def test_get_comments(flask_id):
    """Test getting comments"""
    print("\n💬 Testing Get Comments...")
    response = session.get(f"{BASE_URL}/flasks/{flask_id}/comments")
    print_response(response, "Get Comments")
    return response.status_code == 200

def test_logout():
    """Test user logout"""
    print("\n👋 Testing User Logout...")
    response = session.post(f"{BASE_URL}/auth/logout")
    print_response(response, "Logout")
    return response.status_code == 200

def run_all_tests():
    """Run all API tests"""
    print("\n" + "="*60)
    print("🧪 FLASK API TEST SUITE")
    print("="*60)

    results = {
        "Health Check": False,
        "Login": False,
        "Auth Check": False,
        "Create Flask": False,
        "Get Flasks": False,
        "Create Comment": False,
        "Get Comments": False,
        "Logout": False
    }

    flask_id = None

    try:
        # Test health
        results["Health Check"] = test_health()

        # Test login with demo account
        results["Login"] = test_login()

        # Test auth check
        results["Auth Check"] = test_check_auth()

        # Test create Flask
        flask_id = test_create_flask()
        results["Create Flask"] = flask_id is not None

        # Test get Flasks
        results["Get Flasks"] = test_get_flasks()

        # Test create comment
        if flask_id:
            results["Create Comment"] = test_create_comment(flask_id)
            results["Get Comments"] = test_get_comments(flask_id)

        # Test logout
        results["Logout"] = test_logout()

    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to backend!")
        print("Make sure the backend is running on http://localhost:5000")
        return

    # Print summary
    print("\n" + "="*60)
    print("📊 TEST RESULTS SUMMARY")
    print("="*60)

    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {test_name}")

    total = len(results)
    passed = sum(results.values())
    print(f"\n{passed}/{total} tests passed ({(passed/total)*100:.1f}%)")

    if passed == total:
        print("\n🎉 All tests passed! Backend is working correctly!")
    else:
        print("\n⚠️  Some tests failed. Check the output above for details.")

if __name__ == "__main__":
    run_all_tests()
