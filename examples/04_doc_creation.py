#!/usr/bin/env python3
"""
Level 4: Documentation Creation

The orchestrator generates comprehensive documentation for itself,
including API references, tutorials, and integration guides.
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

def generate_api_reference(client, api_key):
    """Generate comprehensive API reference documentation"""
    
    api_ref_prompt = """
    Generate comprehensive API reference documentation for my own API. Include:
    
    1. **Overview**: Brief description of what the API does
    2. **Authentication**: How to authenticate requests
    3. **Endpoints**: For each endpoint, include:
       - Purpose and description
       - HTTP method and path
       - Request parameters and body schema
       - Response format and examples
       - Error codes and meanings
       - Usage examples in curl and Python
    
    4. **Rate Limits**: Any rate limiting information
    5. **Best Practices**: Recommendations for API usage
    
    Format this as a comprehensive markdown document that could serve as official API documentation.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=api_ref_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_getting_started_guide(client, api_key):
    """Generate a getting started guide"""
    
    guide_prompt = """
    Create a comprehensive "Getting Started" guide for developers who want to use my API. Include:
    
    1. **Quick Start**: 5-minute setup to make first API call
    2. **Installation**: How to install SDKs for different languages
    3. **Authentication Setup**: Step-by-step auth configuration
    4. **First API Call**: Complete example with explanation
    5. **Common Use Cases**: 3-4 practical examples showing real workflows
    6. **Troubleshooting**: Common issues and solutions
    7. **Next Steps**: Links to advanced topics
    
    Make it beginner-friendly but comprehensive. Use code examples and clear explanations.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=guide_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_integration_examples(client, api_key):
    """Generate integration examples for different scenarios"""
    
    examples_prompt = """
    Create practical integration examples showing how to use my API in real-world scenarios:
    
    1. **CI/CD Integration**: How to use the API in automated pipelines
    2. **Monitoring Setup**: Integration with monitoring and alerting systems
    3. **Batch Processing**: Examples of processing multiple requests efficiently
    4. **Error Handling**: Robust error handling patterns
    5. **Performance Optimization**: Best practices for high-throughput usage
    6. **Security Considerations**: Secure integration patterns
    
    For each scenario, provide:
    - Use case description
    - Complete code example
    - Configuration details
    - Best practices and gotchas
    
    Focus on practical, copy-paste ready examples.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=examples_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_sdk_documentation(client, api_key):
    """Generate documentation for the generated SDKs"""
    
    sdk_docs_prompt = """
    Create documentation for the enhanced SDKs I generated in Level 3. Include:
    
    1. **Python SDK Guide**:
       - Installation and setup
       - Basic usage examples
       - Advanced features (async, retries, etc.)
       - Error handling patterns
    
    2. **TypeScript SDK Guide**:
       - NPM installation
       - Usage in Node.js and browser
       - Type safety examples
       - Middleware configuration
    
    3. **Go SDK Guide**:
       - Go module installation
       - Context usage patterns
       - Concurrent usage examples
       - Error handling idioms
    
    4. **SDK Comparison**: When to use which SDK
    5. **Migration Guide**: From basic HTTP calls to SDK usage
    
    Make each guide standalone but cross-reference where appropriate.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=sdk_docs_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def save_documentation(doc_type, content, output_dir):
    """Save generated documentation to files"""
    docs_dir = output_dir / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    
    # Determine filename
    filename_map = {
        "api_reference": "api-reference.md",
        "getting_started": "getting-started.md",
        "integration_examples": "integration-examples.md",
        "sdk_documentation": "sdk-guide.md"
    }
    
    filename = filename_map.get(doc_type, f"{doc_type}.md")
    filepath = docs_dir / filename
    
    # Clean up the content (remove any markdown code block markers if present)
    lines = content.split('\n')
    cleaned_lines = []
    in_code_block = False
    
    for line in lines:
        if line.strip().startswith('```markdown'):
            in_code_block = True
            continue
        elif line.strip() == '```' and in_code_block:
            in_code_block = False
            continue
        else:
            cleaned_lines.append(line)
    
    cleaned_content = '\n'.join(cleaned_lines)
    
    # Save the file
    with open(filepath, 'w') as f:
        f.write(cleaned_content)
    
    return str(filepath)

def generate_docs_index(generated_files, output_dir):
    """Generate an index page for all documentation"""
    
    index_content = """# Meta² Orchestrator Documentation

Welcome to the comprehensive documentation for the Meta² Orchestrator API.

## 📚 Documentation Sections

### Getting Started
- [Getting Started Guide](getting-started.md) - Quick setup and first API calls
- [API Reference](api-reference.md) - Complete endpoint documentation

### SDK Guides
- [SDK Documentation](sdk-guide.md) - Python, TypeScript, and Go SDK guides

### Integration
- [Integration Examples](integration-examples.md) - Real-world usage patterns

## 🚀 Quick Links

- **Health Check**: `GET /healthz`
- **Chat Endpoint**: `POST /orchestrator/chat`
- **Metrics**: `GET /metrics/summary`

## 🔧 Generated Documentation

This documentation was automatically generated by the Meta² Orchestrator itself as part of its self-bootstrapping process. The orchestrator analyzed its own API specification and created comprehensive documentation to help developers integrate with its services.

### Generation Details

"""
    
    for i, filepath in enumerate(generated_files, 1):
        filename = Path(filepath).name
        index_content += f"{i}. **{filename}** - Generated documentation file\n"
    
    index_content += """
## 🤝 Contributing

Found an issue or want to improve the documentation? Since this documentation is generated automatically, the best way to contribute is to:

1. Improve the generation prompts in the bootstrap process
2. Enhance the orchestrator's self-analysis capabilities
3. Add more comprehensive examples to the generation logic

## 📄 License

This documentation is generated automatically and follows the same license as the Meta² Orchestrator project.
"""
    
    docs_dir = output_dir / "docs"
    index_path = docs_dir / "README.md"
    
    with open(index_path, 'w') as f:
        f.write(index_content)
    
    return str(index_path)

def main():
    """Main function for Level 4 bootstrap"""
    base_url = os.getenv("META2_BASE_URL", "http://127.0.0.1:8080")
    api_key = os.getenv("ORCH_API_KEY", "change-me")
    
    print("📚 Generating comprehensive documentation...")
    
    results = {
        "level": 4,
        "name": "Documentation Creation",
        "timestamp": str(Path(__file__).stat().st_mtime),
        "generated_docs": {},
        "generated_files": []
    }
    
    output_dir = Path("./generated")
    output_dir.mkdir(exist_ok=True)
    
    client = Client(base_url=base_url)
    if api_key:
        client = client.with_headers({"X-API-Key": api_key})
    
    with client as session:
        # Generate API Reference
        print("  Generating API reference documentation...")
        api_ref_result = generate_api_reference(session, api_key)
        results["generated_docs"]["api_reference"] = api_ref_result
        
        if api_ref_result["status"] == "success":
            filepath = save_documentation("api_reference", api_ref_result["content"], output_dir)
            results["generated_files"].append(filepath)
            print(f"    ✅ API reference generated: {filepath}")
        else:
            print(f"    ❌ API reference generation failed: {api_ref_result}")
        
        # Generate Getting Started Guide
        print("  Generating getting started guide...")
        guide_result = generate_getting_started_guide(session, api_key)
        results["generated_docs"]["getting_started"] = guide_result
        
        if guide_result["status"] == "success":
            filepath = save_documentation("getting_started", guide_result["content"], output_dir)
            results["generated_files"].append(filepath)
            print(f"    ✅ Getting started guide generated: {filepath}")
        else:
            print(f"    ❌ Getting started guide generation failed: {guide_result}")
        
        # Generate Integration Examples
        print("  Generating integration examples...")
        examples_result = generate_integration_examples(session, api_key)
        results["generated_docs"]["integration_examples"] = examples_result
        
        if examples_result["status"] == "success":
            filepath = save_documentation("integration_examples", examples_result["content"], output_dir)
            results["generated_files"].append(filepath)
            print(f"    ✅ Integration examples generated: {filepath}")
        else:
            print(f"    ❌ Integration examples generation failed: {examples_result}")
        
        # Generate SDK Documentation
        print("  Generating SDK documentation...")
        sdk_docs_result = generate_sdk_documentation(session, api_key)
        results["generated_docs"]["sdk_documentation"] = sdk_docs_result
        
        if sdk_docs_result["status"] == "success":
            filepath = save_documentation("sdk_documentation", sdk_docs_result["content"], output_dir)
            results["generated_files"].append(filepath)
            print(f"    ✅ SDK documentation generated: {filepath}")
        else:
            print(f"    ❌ SDK documentation generation failed: {sdk_docs_result}")
    
    # Generate documentation index
    if results["generated_files"]:
        print("  Generating documentation index...")
        index_path = generate_docs_index(results["generated_files"], output_dir)
        results["generated_files"].append(index_path)
        print(f"    ✅ Documentation index generated: {index_path}")
    
    # Determine overall status
    successful_docs = sum(1 for doc in results["generated_docs"].values() if doc["status"] == "success")
    total_docs = len(results["generated_docs"])
    
    results["status"] = "completed" if successful_docs > 0 else "failed"
    results["message"] = f"Generated {successful_docs}/{total_docs} documentation sections successfully"
    results["improvements"] = [
        "Comprehensive API reference documentation",
        "Developer-friendly getting started guide",
        "Real-world integration examples",
        "Multi-language SDK documentation"
    ]
    
    # Save results
    with open(output_dir / "level_4_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"📊 Level 4 Status: {results['status']}")
    print(f"📚 Generated {len(results['generated_files'])} documentation files")
    
    return results

if __name__ == "__main__":
    main()