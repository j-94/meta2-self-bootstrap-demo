#!/usr/bin/env python3
"""
Level 3: SDK Generation

Uses the orchestrator to generate enhanced client libraries based on its
self-analysis. This demonstrates the system improving its own tooling.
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

def load_self_analysis():
    """Load the self-analysis from Level 2"""
    analysis_path = Path("./generated/self_analysis.json")
    if analysis_path.exists():
        with open(analysis_path, 'r') as f:
            return json.load(f)
    return None

def generate_enhanced_python_sdk(client, api_key, analysis):
    """Ask orchestrator to generate an enhanced Python SDK"""
    
    improvement_context = ""
    if analysis and "improvement_opportunities" in analysis:
        opportunities = analysis["improvement_opportunities"]
        improvement_context = f"""
        Based on my self-analysis, I identified these improvement opportunities:
        {chr(10).join([f"- {opp['description']}" for opp in opportunities])}
        """
    
    sdk_prompt = f"""
    I need to generate an enhanced Python SDK for my own API. Here's the context:
    
    {improvement_context}
    
    Please create an improved Python client that includes:
    
    1. **Better Error Handling**: Custom exception classes for different error types
    2. **Async Support**: Both sync and async versions of all methods
    3. **Retry Logic**: Automatic retries with exponential backoff
    4. **Response Validation**: Pydantic models for all responses
    5. **Convenience Methods**: Higher-level methods that combine multiple API calls
    6. **Better Documentation**: Comprehensive docstrings with examples
    
    Generate the core client class with these improvements. Focus on the main Client class and a few key methods as examples.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=sdk_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "generated_code": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_typescript_sdk(client, api_key):
    """Ask orchestrator to generate a TypeScript SDK"""
    
    ts_prompt = """
    Generate a TypeScript SDK for my API that includes:
    
    1. **Type Safety**: Full TypeScript types for all endpoints and models
    2. **Modern Async/Await**: Promise-based API with proper error handling
    3. **Tree Shaking**: Modular exports for optimal bundle size
    4. **Middleware Support**: Interceptors for requests and responses
    5. **Auto-completion**: Rich JSDoc comments for IDE support
    
    Create the main client class and type definitions. Show examples of how developers would use it.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=ts_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "generated_code": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_go_sdk(client, api_key):
    """Ask orchestrator to generate a Go SDK"""
    
    go_prompt = """
    Generate a Go SDK for my API that follows Go best practices:
    
    1. **Idiomatic Go**: Proper error handling, context support, interfaces
    2. **Context Propagation**: All methods accept context.Context
    3. **Structured Logging**: Integration with standard Go logging
    4. **HTTP Client Customization**: Allow custom http.Client configuration
    5. **Concurrent Safe**: Thread-safe client implementation
    
    Create the main client struct and a few example methods showing proper Go patterns.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=go_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "generated_code": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def save_generated_sdk(language, code, output_dir):
    """Save generated SDK code to files"""
    sdk_dir = output_dir / "sdks" / language
    sdk_dir.mkdir(parents=True, exist_ok=True)
    
    # Extract code blocks from the response
    lines = code.split('\n')
    current_file = None
    current_content = []
    files_created = []
    
    for line in lines:
        if line.startswith('```') and any(lang in line.lower() for lang in [language, 'python', 'typescript', 'go']):
            # Start of code block
            if current_file:
                # Save previous file
                with open(sdk_dir / current_file, 'w') as f:
                    f.write('\n'.join(current_content))
                files_created.append(str(sdk_dir / current_file))
            
            # Determine filename based on language
            if language == "python":
                current_file = "enhanced_client.py"
            elif language == "typescript":
                current_file = "client.ts"
            elif language == "go":
                current_file = "client.go"
            else:
                current_file = f"client.{language}"
            
            current_content = []
            
        elif line.startswith('```'):
            # End of code block
            if current_file and current_content:
                with open(sdk_dir / current_file, 'w') as f:
                    f.write('\n'.join(current_content))
                files_created.append(str(sdk_dir / current_file))
                current_file = None
                current_content = []
                
        elif current_file:
            current_content.append(line)
    
    # Save any remaining content
    if current_file and current_content:
        with open(sdk_dir / current_file, 'w') as f:
            f.write('\n'.join(current_content))
        files_created.append(str(sdk_dir / current_file))
    
    # If no code blocks found, save the entire response
    if not files_created:
        filename = f"generated_sdk.{language}"
        with open(sdk_dir / filename, 'w') as f:
            f.write(code)
        files_created.append(str(sdk_dir / filename))
    
    return files_created

def main():
    """Main function for Level 3 bootstrap"""
    base_url = os.getenv("META2_BASE_URL", "http://127.0.0.1:8080")
    api_key = os.getenv("ORCH_API_KEY", "change-me")
    
    print("🔧 Generating enhanced SDKs...")
    
    results = {
        "level": 3,
        "name": "SDK Generation",
        "timestamp": str(Path(__file__).stat().st_mtime),
        "generated_sdks": {},
        "generated_files": []
    }
    
    # Load self-analysis from Level 2
    analysis = load_self_analysis()
    if analysis:
        print("  ✅ Loaded self-analysis from Level 2")
    else:
        print("  ⚠️  No self-analysis found, proceeding without context")
    
    output_dir = Path("./generated")
    output_dir.mkdir(exist_ok=True)
    
    client = Client(base_url=base_url)
    if api_key:
        client = client.with_headers({"X-API-Key": api_key})
    
    with client as session:
        # Generate Python SDK
        print("  Generating enhanced Python SDK...")
        python_result = generate_enhanced_python_sdk(session, api_key, analysis)
        results["generated_sdks"]["python"] = python_result
        
        if python_result["status"] == "success":
            files = save_generated_sdk("python", python_result["generated_code"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Python SDK generated ({len(files)} files)")
        else:
            print(f"    ❌ Python SDK generation failed: {python_result}")
        
        # Generate TypeScript SDK
        print("  Generating TypeScript SDK...")
        ts_result = generate_typescript_sdk(session, api_key)
        results["generated_sdks"]["typescript"] = ts_result
        
        if ts_result["status"] == "success":
            files = save_generated_sdk("typescript", ts_result["generated_code"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ TypeScript SDK generated ({len(files)} files)")
        else:
            print(f"    ❌ TypeScript SDK generation failed: {ts_result}")
        
        # Generate Go SDK
        print("  Generating Go SDK...")
        go_result = generate_go_sdk(session, api_key)
        results["generated_sdks"]["go"] = go_result
        
        if go_result["status"] == "success":
            files = save_generated_sdk("go", go_result["generated_code"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Go SDK generated ({len(files)} files)")
        else:
            print(f"    ❌ Go SDK generation failed: {go_result}")
    
    # Determine overall status
    successful_sdks = sum(1 for sdk in results["generated_sdks"].values() if sdk["status"] == "success")
    total_sdks = len(results["generated_sdks"])
    
    results["status"] = "completed" if successful_sdks > 0 else "failed"
    results["message"] = f"Generated {successful_sdks}/{total_sdks} SDKs successfully"
    results["improvements"] = [
        f"Enhanced {lang} SDK with modern patterns" 
        for lang, sdk in results["generated_sdks"].items() 
        if sdk["status"] == "success"
    ]
    
    # Save results
    with open(output_dir / "level_3_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"📊 Level 3 Status: {results['status']}")
    print(f"🎯 Generated {len(results['generated_files'])} SDK files")
    
    return results

if __name__ == "__main__":
    main()