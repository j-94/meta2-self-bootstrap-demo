#!/usr/bin/env python3
"""
Level 1: Basic Health Check

Establishes basic connectivity with the Meta² Orchestrator and validates
that all core endpoints are accessible. This is the foundation for all
subsequent bootstrap levels.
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
from meta_2_orchestrator_client.api.default import (
    healthz_healthz_get,
    chat_orchestrator_chat_post,
    metrics_summary_metrics_summary_get,
)
from meta_2_orchestrator_client.models import ChatIn

def test_health_endpoint(client):
    """Test the health endpoint"""
    try:
        response = healthz_healthz_get.sync_detailed(client=client)
        if response.status_code == 200:
            return {"status": "healthy", "response": response.content.decode() if response.content else "OK"}
        else:
            return {"status": "unhealthy", "code": response.status_code}
    except Exception as e:
        return {"status": "error", "error": str(e)}

def test_chat_endpoint(client, api_key):
    """Test the chat endpoint with a simple message"""
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message="Hello, can you confirm you're operational?"),
            x_api_key=api_key,
        )
        return {
            "status": "success",
            "reply": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def test_metrics_endpoint(client):
    """Test the metrics endpoint"""
    try:
        result = metrics_summary_metrics_summary_get.sync(client=client)
        return {
            "status": "success",
            "metrics_available": result is not None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def main():
    """Main function for Level 1 bootstrap"""
    base_url = os.getenv("META2_BASE_URL", "http://127.0.0.1:8080")
    api_key = os.getenv("ORCH_API_KEY", "change-me")
    
    print(f"🔍 Testing connectivity to {base_url}")
    
    client = Client(base_url=base_url)
    if api_key:
        client = client.with_headers({"X-API-Key": api_key})
    
    results = {
        "level": 1,
        "name": "Basic Health Check",
        "timestamp": str(Path(__file__).stat().st_mtime),
        "tests": {}
    }
    
    with client as session:
        # Test health endpoint
        print("  Testing /healthz...")
        health_result = test_health_endpoint(session)
        results["tests"]["health"] = health_result
        
        if health_result["status"] == "healthy":
            print("  ✅ Health check passed")
        else:
            print(f"  ❌ Health check failed: {health_result}")
            
        # Test chat endpoint
        print("  Testing /orchestrator/chat...")
        chat_result = test_chat_endpoint(session, api_key)
        results["tests"]["chat"] = chat_result
        
        if chat_result["status"] == "success":
            print(f"  ✅ Chat test passed: {chat_result['reply']}")
        else:
            print(f"  ❌ Chat test failed: {chat_result}")
            
        # Test metrics endpoint
        print("  Testing /metrics/summary...")
        metrics_result = test_metrics_endpoint(session)
        results["tests"]["metrics"] = metrics_result
        
        if metrics_result["status"] == "success":
            print("  ✅ Metrics test passed")
        else:
            print(f"  ❌ Metrics test failed: {metrics_result}")
    
    # Determine overall status
    all_passed = all(
        test["status"] in ["healthy", "success"] 
        for test in results["tests"].values()
    )
    
    results["status"] = "completed" if all_passed else "partial"
    results["message"] = "All basic connectivity tests passed" if all_passed else "Some tests failed"
    
    # Save results
    output_dir = Path("./generated")
    output_dir.mkdir(exist_ok=True)
    
    with open(output_dir / "level_1_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"📊 Level 1 Status: {results['status']}")
    return results

if __name__ == "__main__":
    main()