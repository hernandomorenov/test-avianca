#!/usr/bin/env python3
import subprocess
import sys
import os

def run_tests():
    """Main function to run all tests"""
    
    print("🚀 Setting up test environment...")
    print("=" * 50)
    
    # Create necessary directories
    directories = [
        "reports/screenshots", 
        "reports/videos", 
        "reports/allure-results",
        "logs",
        "downloads"
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Created directory: {directory}")
    
    print("🔧 Running diagnostic tests first...")
    
    # Run diagnostic tests first
    diagnostic_cmd = [
        "pytest",
        "tests/test_diagnostic.py",
        "-v",
        "-s",
        "--tb=short"
    ]
    
    print(f"🔍 Running diagnostic: {' '.join(diagnostic_cmd)}")
    diagnostic_result = subprocess.run(diagnostic_cmd)
    
    if diagnostic_result.returncode != 0:
        print("❌ Diagnostic tests failed. Fix issues before running main tests.")
        return diagnostic_result.returncode
    
    print("✅ Diagnostic tests passed! Running all tests...")
    print("=" * 50)
    
    # Run all tests
    full_cmd = [
        "pytest",
        "tests/",
        "-v",
        "-s",
        "--tb=short",
        "--alluredir=reports/allure-results",
        "-n", "2",
        "--html=reports/report.html",
        "--self-contained-html"
    ]
    
    print(f"🎯 Running all tests: {' '.join(full_cmd)}")
    result = subprocess.run(full_cmd)
    
    # Generate Allure report if tests ran
    if result.returncode in [0, 1]:  # 0=success, 1=some tests failed
        try:
            print("📊 Generating Allure report...")
            subprocess.run([
                "allure", "generate", "reports/allure-results", 
                "-o", "reports/allure-report", "--clean"
            ], check=True)
            print("✅ Allure report generated successfully at: reports/allure-report")
            print("   To view the report run: allure open reports/allure-report")
        except Exception as e:
            print(f"⚠️  Warning: Could not generate Allure report: {e}")
            print("   Install Allure with: scoop install allure (Windows) or brew install allure (Mac)")
    else:
        print("❌ Test execution failed, skipping Allure report generation")
    
    # Print final status
    print("=" * 50)
    print(f"🎯 Test execution completed with exit code: {result.returncode}")
    
    if result.returncode == 0:
        print("🎉 All tests passed successfully!")
    elif result.returncode == 1:
        print("⚠️  Some tests failed - check the report for details")
    else:
        print("💥 Test execution encountered errors")
    
    return result.returncode

if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)