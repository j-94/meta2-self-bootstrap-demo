#!/usr/bin/env python3
"""
Level 5: Test Suite Generation

The orchestrator creates comprehensive test suites for itself,
including unit tests, integration tests, and performance benchmarks.
"""

import os
import sys
import json
from pathlib import Path

# Add the original SDK to path
ROOT = Path(__file__).resolve().parents[2]
SDK_PATH = ROOT / "sdk" / "python"
if str(SDK_PATH) not in sys.path:
    sys.path.insert(0, str(SDK_PATH))

from meta_2_orchestrator_client import Client
from meta_2_orchestrator_client.api.default import chat_orchestrator_chat_post
from meta_2_orchestrator_client.models import ChatIn

def generate_unit_tests(client, api_key):
    """Generate unit tests for the API"""
    
    unit_test_prompt = """
    Generate comprehensive unit tests for my API. Create test suites that cover:
    
    1. **Endpoint Tests**: Test each endpoint with:
       - Valid requests and expected responses
       - Invalid requests and error handling
       - Edge cases and boundary conditions
       - Authentication scenarios
    
    2. **Model Validation Tests**: Test all data models for:
       - Valid data serialization/deserialization
       - Invalid data rejection
       - Required field validation
       - Type checking
    
    3. **Error Handling Tests**: Test error scenarios:
       - Network failures
       - Invalid API keys
       - Rate limiting
       - Server errors
    
    Use pytest framework and include fixtures for common test data.
    Create separate test files for different components.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=unit_test_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_integration_tests(client, api_key):
    """Generate integration tests"""
    
    integration_test_prompt = """
    Create integration tests that validate end-to-end workflows:
    
    1. **Full Workflow Tests**: Test complete user journeys:
       - Health check → Chat → Metrics flow
       - Gate validation sequences
       - Benchmark execution workflows
    
    2. **SDK Integration Tests**: Test the generated SDKs:
       - Python SDK integration
       - TypeScript SDK integration
       - Go SDK integration
    
    3. **Performance Tests**: Basic performance validation:
       - Response time benchmarks
       - Concurrent request handling
       - Rate limiting behavior
    
    4. **Environment Tests**: Test different configurations:
       - Different API keys
       - Various base URLs
       - Network timeout scenarios
    
    Use pytest for Python tests and include setup/teardown for test environments.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=integration_test_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_performance_tests(client, api_key):
    """Generate performance and load tests"""
    
    performance_test_prompt = """
    Create performance and load testing suites:
    
    1. **Load Tests**: Test system under load:
       - Concurrent user simulation
       - Sustained load testing
       - Spike testing
       - Stress testing to find limits
    
    2. **Performance Benchmarks**: Measure key metrics:
       - Response time percentiles
       - Throughput measurements
       - Memory usage patterns
       - CPU utilization
    
    3. **Scalability Tests**: Test scaling behavior:
       - Horizontal scaling validation
       - Resource usage under load
       - Performance degradation patterns
    
    Use tools like locust or pytest-benchmark.
    Include configuration for different load scenarios.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=performance_test_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_test_configuration(client, api_key):
    """Generate test configuration and CI/CD integration"""
    
    config_prompt = """
    Create test configuration and CI/CD integration files:
    
    1. **Test Configuration**:
       - pytest.ini with proper settings
       - conftest.py with shared fixtures
       - Test environment configuration
       - Coverage configuration
    
    2. **CI/CD Integration**:
       - GitHub Actions workflow for tests
       - Docker test environment setup
       - Test result reporting
       - Coverage reporting integration
    
    3. **Test Data Management**:
       - Test data fixtures
       - Mock data generators
       - Database seeding for tests
       - Cleanup procedures
    
    4. **Test Documentation**:
       - How to run tests locally
       - CI/CD pipeline documentation
       - Test coverage requirements
       - Adding new tests guide
    
    Focus on making tests easy to run and maintain.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=config_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def save_test_files(test_type, content, output_dir):
    """Save generated test files"""
    tests_dir = output_dir / "tests" / test_type
    tests_dir.mkdir(parents=True, exist_ok=True)
    
    # Extract code blocks and save as separate files
    lines = content.split('\n')
    current_file = None
    current_content = []
    files_created = []
    
    for line in lines:
        # Look for file indicators or code blocks
        if line.startswith('```python') or line.startswith('```yaml') or line.startswith('```'):
            if current_file:
                # Save previous file
                with open(tests_dir / current_file, 'w') as f:
                    f.write('\n'.join(current_content))
                files_created.append(str(tests_dir / current_file))
            
            # Determine new filename
            if 'test_' in line or 'conftest' in line:
                current_file = line.split('test_')[-1].split('`')[0] + '.py'
                if not current_file.startswith('test_'):
                    current_file = 'test_' + current_file
            elif 'pytest.ini' in line:
                current_file = 'pytest.ini'
            elif 'workflow' in line or '.yml' in line:
                current_file = 'test_workflow.yml'
            else:
                current_file = f"{test_type}_tests.py"
            
            current_content = []
            
        elif line.startswith('```'):
            # End of code block
            if current_file and current_content:
                with open(tests_dir / current_file, 'w') as f:
                    f.write('\n'.join(current_content))
                files_created.append(str(tests_dir / current_file))
                current_file = None
                current_content = []
                
        elif current_file:
            current_content.append(line)
    
    # Save any remaining content
    if current_file and current_content:
        with open(tests_dir / current_file, 'w') as f:
            f.write('\n'.join(current_content))
        files_created.append(str(tests_dir / current_file))
    
    # If no specific files found, save as general test file
    if not files_created:
        filename = f"test_{test_type}.py"
        with open(tests_dir / filename, 'w') as f:
            f.write(content)
        files_created.append(str(tests_dir / filename))
    
    return files_created

def generate_test_runner_script(output_dir, generated_files):
    """Generate a script to run all tests"""
    
    script_content = """#!/usr/bin/env python3
\"\"\"
Test Runner for Meta² Orchestrator

This script runs all generated tests and provides a comprehensive test report.
\"\"\"

import subprocess
import sys
from pathlib import Path

def run_command(cmd, description):
    \"\"\"Run a command and return the result\"\"\"
    print(f"\\n🔄 {description}")
    print(f"   Command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=Path(__file__).parent)
        
        if result.returncode == 0:
            print(f"   ✅ {description} passed")
            return True
        else:
            print(f"   ❌ {description} failed")
            print(f"   Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"   ❌ {description} error: {e}")
        return False

def main():
    \"\"\"Run all test suites\"\"\"
    print("🧪 Meta² Orchestrator Test Suite Runner")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 0
    
    # Unit tests
    total_tests += 1
    if run_command(["python", "-m", "pytest", "tests/unit", "-v"], "Unit Tests"):
        tests_passed += 1
    
    # Integration tests
    total_tests += 1
    if run_command(["python", "-m", "pytest", "tests/integration", "-v"], "Integration Tests"):
        tests_passed += 1
    
    # Performance tests
    total_tests += 1
    if run_command(["python", "-m", "pytest", "tests/performance", "-v"], "Performance Tests"):
        tests_passed += 1
    
    # Coverage report
    print("\\n📊 Generating coverage report...")
    run_command(["python", "-m", "pytest", "--cov=.", "--cov-report=html"], "Coverage Report")
    
    # Summary
    print("\\n" + "=" * 50)
    print(f"🎯 Test Summary: {tests_passed}/{total_tests} test suites passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed!")
        return 0
    else:
        print("⚠️  Some tests failed. Check output above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
"""
    
    script_path = output_dir / "run_tests.py"
    with open(script_path, 'w') as f:
        f.write(script_content)
    
    # Make it executable
    script_path.chmod(0o755)
    
    return str(script_path)

def main():
    """Main function for Level 5 bootstrap"""
    base_url = os.getenv("META2_BASE_URL", "http://127.0.0.1:8080")
    api_key = os.getenv("ORCH_API_KEY", "change-me")
    
    print("🧪 Generating comprehensive test suites...")
    
    results = {
        "level": 5,
        "name": "Test Suite Generation",
        "timestamp": str(Path(__file__).stat().st_mtime),
        "generated_tests": {},
        "generated_files": []
    }
    
    output_dir = Path("./generated")
    output_dir.mkdir(exist_ok=True)
    
    client = Client(base_url=base_url)
    if api_key:
        client = client.with_headers({"X-API-Key": api_key})
    
    with client as session:
        # Generate Unit Tests
        print("  Generating unit tests...")
        unit_result = generate_unit_tests(session, api_key)
        results["generated_tests"]["unit"] = unit_result
        
        if unit_result["status"] == "success":
            files = save_test_files("unit", unit_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Unit tests generated ({len(files)} files)")
        else:
            print(f"    ❌ Unit test generation failed: {unit_result}")
        
        # Generate Integration Tests
        print("  Generating integration tests...")
        integration_result = generate_integration_tests(session, api_key)
        results["generated_tests"]["integration"] = integration_result
        
        if integration_result["status"] == "success":
            files = save_test_files("integration", integration_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Integration tests generated ({len(files)} files)")
        else:
            print(f"    ❌ Integration test generation failed: {integration_result}")
        
        # Generate Performance Tests
        print("  Generating performance tests...")
        performance_result = generate_performance_tests(session, api_key)
        results["generated_tests"]["performance"] = performance_result
        
        if performance_result["status"] == "success":
            files = save_test_files("performance", performance_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Performance tests generated ({len(files)} files)")
        else:
            print(f"    ❌ Performance test generation failed: {performance_result}")
        
        # Generate Test Configuration
        print("  Generating test configuration...")
        config_result = generate_test_configuration(session, api_key)
        results["generated_tests"]["configuration"] = config_result
        
        if config_result["status"] == "success":
            files = save_test_files("config", config_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Test configuration generated ({len(files)} files)")
        else:
            print(f"    ❌ Test configuration generation failed: {config_result}")
    
    # Generate test runner script
    print("  Generating test runner script...")
    runner_script = generate_test_runner_script(output_dir, results["generated_files"])
    results["generated_files"].append(runner_script)
    print(f"    ✅ Test runner script generated: {runner_script}")
    
    # Determine overall status
    successful_tests = sum(1 for test in results["generated_tests"].values() if test["status"] == "success")
    total_tests = len(results["generated_tests"])
    
    results["status"] = "completed" if successful_tests > 0 else "failed"
    results["message"] = f"Generated {successful_tests}/{total_tests} test suites successfully"
    results["improvements"] = [
        "Comprehensive unit test coverage",
        "End-to-end integration tests",
        "Performance and load testing",
        "CI/CD test automation",
        "Test runner and reporting tools"
    ]
    
    # Save results
    with open(output_dir / "level_5_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"📊 Level 5 Status: {results['status']}")
    print(f"🧪 Generated {len(results['generated_files'])} test files")
    
    return results

if __name__ == "__main__":
    main()