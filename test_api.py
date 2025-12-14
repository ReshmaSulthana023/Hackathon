#!/usr/bin/env python3
"""
Simple test script to verify the API is working correctly.
Run this after starting the backend server.
"""

import requests
import json
import sys

API_URL = "http://localhost:8000"

def test_health():
    """Test the health endpoint."""
    try:
        response = requests.get(f"{API_URL}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        print("   Make sure the backend server is running on http://localhost:8000")
        return False

def test_evaluate(repo_url):
    """Test the evaluate endpoint with a sample repository."""
    try:
        print(f"\n📊 Testing evaluation for: {repo_url}")
        response = requests.post(
            f"{API_URL}/evaluate",
            json={"url": repo_url},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Evaluation successful!")
            print(f"\n   Score: {result['score']}/100")
            print(f"   Rating: {result['rating']}")
            print(f"   Summary: {result['summary']}")
            print(f"\n   Roadmap ({len(result['roadmap'])} items):")
            for i, item in enumerate(result['roadmap'][:5], 1):
                print(f"      {i}. {item}")
            if len(result['roadmap']) > 5:
                print(f"      ... and {len(result['roadmap']) - 5} more")
            return True
        else:
            print(f"❌ Evaluation failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except requests.exceptions.Timeout:
        print("❌ Request timed out. The repository might be large or GitHub API is slow.")
        return False
    except Exception as e:
        print(f"❌ Evaluation failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Testing GitHub Repository Evaluator API\n")
    print("=" * 50)
    
    # Test health endpoint
    if not test_health():
        print("\n❌ Backend server is not running or not accessible.")
        print("   Start it with: cd backend && python main.py")
        sys.exit(1)
    
    # Test with a well-known repository
    test_repo = "https://github.com/octocat/Hello-World"
    if len(sys.argv) > 1:
        test_repo = sys.argv[1]
    
    success = test_evaluate(test_repo)
    
    print("\n" + "=" * 50)
    if success:
        print("✅ All tests passed!")
        sys.exit(0)
    else:
        print("❌ Some tests failed.")
        sys.exit(1)

if __name__ == "__main__":
    main()

