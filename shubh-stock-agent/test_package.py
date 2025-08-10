#!/usr/bin/env python3
"""
Test script for Shubh's Stock Agent package
Run this to verify the package is working correctly
"""

def test_imports():
    """Test if all required packages can be imported"""
    try:
        import streamlit as st
        print(f"✅ Streamlit imported successfully (v{st.__version__})")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import pandas as pd
        print(f"✅ Pandas imported successfully (v{pd.__version__})")
    except ImportError as e:
        print(f"❌ Pandas import failed: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✅ Numpy imported successfully (v{np.__version__})")
    except ImportError as e:
        print(f"❌ Numpy import failed: {e}")
        return False
    
    return True

def test_package_import():
    """Test if our package can be imported"""
    try:
        from shubh_stock_agent import main
        print("✅ Shubh's Stock Agent package imported successfully")
        print(f"   Main function: {main}")
        return True
    except ImportError as e:
        print(f"❌ Package import failed: {e}")
        print("   Try installing the package first: pip install -e .")
        return False

def test_app_functionality():
    """Test basic app functionality"""
    try:
        from shubh_stock_agent.app import extract_stock_info, generate_recommendations
        
        # Test stock info extraction
        test_text = "Stock: Test Company\nCMP: ₹100\nPE: 15\nROCE: 25%"
        stock_info = extract_stock_info(test_text)
        
        if stock_info and 'name' in stock_info and 'cmp' in stock_info:
            print("✅ Stock info extraction working")
        else:
            print("❌ Stock info extraction failed")
            return False
        
        # Test recommendations generation
        recommendations = generate_recommendations(stock_info)
        if recommendations and 'main' in recommendations:
            print("✅ Recommendations generation working")
        else:
            print("❌ Recommendations generation failed")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ App functionality test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Shubh's Stock Agent Package")
    print("=" * 50)
    
    tests = [
        ("Package Dependencies", test_imports),
        ("Package Import", test_package_import),
        ("App Functionality", test_app_functionality),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Testing: {test_name}")
        if test_func():
            passed += 1
            print(f"✅ {test_name} - PASSED")
        else:
            print(f"❌ {test_name} - FAILED")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Package is ready to use.")
        print("\n🚀 To run the app:")
        print("   streamlit run shubh_stock_agent/app.py")
        print("   or")
        print("   shubh-stock-agent")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
