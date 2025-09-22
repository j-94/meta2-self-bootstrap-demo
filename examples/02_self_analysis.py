#!/usr/bin/env python3
"""
Level 2: Self-Analysis

The orchestrator examines its own OpenAPI specification to understand its
capabilities and identify opportunities for improvement. This is where the
meta-programming begins - the system analyzing itself.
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

def load_openapi_spec():
    """Load the current OpenAPI specification"""
    spec_path = Path("../latest.json")
    if not spec_path.exists():
        # Try alternative locations
        for alt_path in ["./meta/latest.json", "../meta/latest.json", "./latest.json"]:
            if Path(alt_path).exists():
                spec_path = Path(alt_path)
                break
    
    if spec_path.exists():
        with open(spec_path, 'r') as f:
            return json.load(f)
    else:
        return None

def analyze_api_structure(spec):
    """Analyze the API structure from the OpenAPI spec"""
    if not spec:
        return {"error": "No OpenAPI spec available"}
    
    analysis = {
        "version": spec.get("info", {}).get("version", "unknown"),
        "title": spec.get("info", {}).get("title", "unknown"),
        "endpoints": [],
        "models": [],
        "capabilities": []
    }
    
    # Analyze endpoints
    paths = spec.get("paths", {})
    for path, methods in paths.items():
        for method, details in methods.items():
            endpoint = {
                "path": path,
                "method": method.upper(),
                "operation_id": details.get("operationId", "unknown"),
                "summary": details.get("summary", ""),
                "parameters": len(details.get("parameters", [])),
                "has_request_body": "requestBody" in details
            }
            analysis["endpoints"].append(endpoint)
    
    # Analyze models/schemas
    components = spec.get("components", {})
    schemas = components.get("schemas", {})
    for schema_name, schema_def in schemas.items():
        model = {
            "name": schema_name,
            "type": schema_def.get("type", "object"),
            "properties": len(schema_def.get("properties", {}))
        }
        analysis["models"].append(model)
    
    # Identify capabilities based on endpoints
    endpoint_paths = [ep["path"] for ep in analysis["endpoints"]]
    
    if any("/chat" in path for path in endpoint_paths):
        analysis["capabilities"].append("conversational_ai")
    if any("/bench" in path for path in endpoint_paths):
        analysis["capabilities"].append("benchmarking")
    if any("/check" in path for path in endpoint_paths):
        analysis["capabilities"].append("validation_gates")
    if any("/metrics" in path for path in endpoint_paths):
        analysis["capabilities"].append("observability")
    
    return analysis

def ask_orchestrator_for_self_reflection(client, api_key, analysis):
    """Ask the orchestrator to reflect on its own capabilities"""
    
    reflection_prompt = f"""
    I am analyzing my own API specification. Here's what I found about myself:
    
    - Version: {analysis.get('version')}
    - Total endpoints: {len(analysis.get('endpoints', []))}
    - Data models: {len(analysis.get('models', []))}
    - Core capabilities: {', '.join(analysis.get('capabilities', []))}
    
    Key endpoints I have:
    {chr(10).join([f"  - {ep['method']} {ep['path']}: {ep['summary']}" for ep in analysis.get('endpoints', [])[:10]])}
    
    Please analyze my own design and suggest 3 specific improvements I could make to:
    1. Better serve developers using my API
    2. Enhance my self-bootstrapping capabilities  
    3. Improve my overall architecture
    
    Be specific and actionable in your suggestions.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=reflection_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "self_reflection": result.reply if result else "No response",
            "run_id": result.run_id if result else None,
            "bits": result.bits.to_dict() if result and result.bits else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def identify_improvement_opportunities(analysis, reflection):
    """Identify concrete improvement opportunities"""
    opportunities = []
    
    # Based on API analysis
    if len(analysis.get("endpoints", [])) < 10:
        opportunities.append({
            "category": "api_expansion",
            "description": "API surface is relatively small - could benefit from additional utility endpoints",
            "priority": "medium"
        })
    
    if "batch_operations" not in [ep["path"] for ep in analysis.get("endpoints", [])]:
        opportunities.append({
            "category": "efficiency",
            "description": "No batch operation endpoints detected - could improve efficiency",
            "priority": "high"
        })
    
    # Based on self-reflection
    if reflection.get("status") == "success" and reflection.get("self_reflection"):
        reflection_text = reflection["self_reflection"].lower()
        
        if "sdk" in reflection_text or "client" in reflection_text:
            opportunities.append({
                "category": "developer_experience",
                "description": "Self-identified SDK/client improvements needed",
                "priority": "high"
            })
            
        if "documentation" in reflection_text or "docs" in reflection_text:
            opportunities.append({
                "category": "documentation",
                "description": "Self-identified documentation improvements needed",
                "priority": "medium"
            })
    
    return opportunities

def main():
    """Main function for Level 2 bootstrap"""
    base_url = os.getenv("META2_BASE_URL", "http://127.0.0.1:8080")
    api_key = os.getenv("ORCH_API_KEY", "change-me")
    
    print("🔍 Beginning self-analysis...")
    
    results = {
        "level": 2,
        "name": "Self-Analysis",
        "timestamp": str(Path(__file__).stat().st_mtime),
        "analysis": {},
        "reflection": {},
        "improvements": []
    }
    
    # Load and analyze OpenAPI spec
    print("  Loading OpenAPI specification...")
    spec = load_openapi_spec()
    
    if spec:
        print("  ✅ OpenAPI spec loaded")
        analysis = analyze_api_structure(spec)
        results["analysis"] = analysis
        
        print(f"  📊 Found {len(analysis['endpoints'])} endpoints, {len(analysis['models'])} models")
        print(f"  🎯 Identified capabilities: {', '.join(analysis['capabilities'])}")
    else:
        print("  ❌ Could not load OpenAPI spec")
        results["status"] = "failed"
        results["error"] = "OpenAPI specification not found"
        return results
    
    # Ask orchestrator for self-reflection
    print("  Asking orchestrator for self-reflection...")
    
    client = Client(base_url=base_url)
    if api_key:
        client = client.with_headers({"X-API-Key": api_key})
    
    with client as session:
        reflection = ask_orchestrator_for_self_reflection(session, api_key, analysis)
        results["reflection"] = reflection
        
        if reflection["status"] == "success":
            print("  ✅ Self-reflection completed")
            print(f"  💭 Key insight: {reflection['self_reflection'][:100]}...")
        else:
            print(f"  ❌ Self-reflection failed: {reflection}")
    
    # Identify improvement opportunities
    print("  Identifying improvement opportunities...")
    opportunities = identify_improvement_opportunities(analysis, reflection)
    results["improvements"] = opportunities
    
    print(f"  🚀 Found {len(opportunities)} improvement opportunities")
    for opp in opportunities:
        print(f"    - {opp['category']}: {opp['description']} (Priority: {opp['priority']})")
    
    results["status"] = "completed"
    results["message"] = f"Self-analysis complete. Found {len(opportunities)} improvement opportunities."
    
    # Save results
    output_dir = Path("./generated")
    output_dir.mkdir(exist_ok=True)
    
    with open(output_dir / "level_2_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    # Save the analysis for use by subsequent levels
    with open(output_dir / "self_analysis.json", "w") as f:
        json.dump({
            "api_analysis": analysis,
            "self_reflection": reflection,
            "improvement_opportunities": opportunities
        }, f, indent=2)
    
    print(f"📊 Level 2 Status: {results['status']}")
    return results

if __name__ == "__main__":
    main()