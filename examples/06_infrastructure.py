#!/usr/bin/env python3
"""
Level 6: Infrastructure Automation

The final level - the orchestrator generates complete infrastructure
configurations for deploying, monitoring, and scaling itself.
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

def generate_docker_configs(client, api_key):
    """Generate Docker configurations"""
    
    docker_prompt = """
    Generate complete Docker configurations for deploying my API:
    
    1. **Dockerfile**: Multi-stage build for production deployment
       - Base image selection
       - Dependency installation
       - Security best practices
       - Health checks
       - Non-root user setup
    
    2. **docker-compose.yml**: Complete stack deployment
       - API service configuration
       - Database services (if needed)
       - Redis/caching layer
       - Reverse proxy (nginx)
       - Volume mounts and networking
    
    3. **Docker optimization**:
       - .dockerignore file
       - Build optimization
       - Layer caching strategies
       - Security scanning integration
    
    Focus on production-ready configurations with security and performance in mind.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=docker_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_kubernetes_configs(client, api_key):
    """Generate Kubernetes deployment configurations"""
    
    k8s_prompt = """
    Create comprehensive Kubernetes configurations for my API:
    
    1. **Deployment manifests**:
       - Deployment with proper resource limits
       - Service definitions
       - ConfigMaps for configuration
       - Secrets for sensitive data
       - Ingress for external access
    
    2. **Scaling and reliability**:
       - Horizontal Pod Autoscaler
       - Pod Disruption Budgets
       - Liveness and readiness probes
       - Rolling update strategies
    
    3. **Security configurations**:
       - Network policies
       - Pod security policies
       - RBAC configurations
       - Service accounts
    
    4. **Monitoring integration**:
       - ServiceMonitor for Prometheus
       - Grafana dashboard configs
       - Alert rules
    
    Use modern Kubernetes best practices and include Helm charts.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=k8s_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_cicd_pipelines(client, api_key):
    """Generate CI/CD pipeline configurations"""
    
    cicd_prompt = """
    Create comprehensive CI/CD pipelines for my API:
    
    1. **GitHub Actions workflows**:
       - Build and test pipeline
       - Security scanning (SAST, dependency check)
       - Docker image building and pushing
       - Deployment to different environments
       - Release automation
    
    2. **GitLab CI/CD** (alternative):
       - Complete .gitlab-ci.yml
       - Multi-stage pipeline
       - Environment-specific deployments
       - Artifact management
    
    3. **Quality gates**:
       - Code coverage requirements
       - Security vulnerability checks
       - Performance regression tests
       - Manual approval steps for production
    
    4. **Deployment strategies**:
       - Blue-green deployments
       - Canary releases
       - Rollback procedures
       - Environment promotion
    
    Include both cloud-native and self-hosted options.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=cicd_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def generate_monitoring_configs(client, api_key):
    """Generate monitoring and observability configurations"""
    
    monitoring_prompt = """
    Create comprehensive monitoring and observability configurations:
    
    1. **Prometheus configuration**:
       - Scraping configurations
       - Recording rules
       - Alert rules for key metrics
       - Service discovery setup
    
    2. **Grafana dashboards**:
       - API performance dashboard
       - Infrastructure metrics
       - Business metrics
       - Error tracking and debugging
    
    3. **Logging setup**:
       - Structured logging configuration
       - Log aggregation (ELK/EFK stack)
       - Log retention policies
       - Alert on error patterns
    
    4. **Tracing configuration**:
       - Distributed tracing setup
       - Jaeger/Zipkin integration
       - Performance profiling
       - Request flow visualization
    
    5. **Health checks and SLIs**:
       - Service level indicators
       - Service level objectives
       - Error budgets
       - Uptime monitoring
    
    Focus on actionable alerts and comprehensive observability.
    """
    
    try:
        result = chat_orchestrator_chat_post.sync(
            client=client,
            body=ChatIn(message=monitoring_prompt),
            x_api_key=api_key,
        )
        
        return {
            "status": "success",
            "content": result.reply if result else "No response",
            "run_id": result.run_id if result else None
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}

def save_infrastructure_files(infra_type, content, output_dir):
    """Save generated infrastructure files"""
    infra_dir = output_dir / "infrastructure" / infra_type
    infra_dir.mkdir(parents=True, exist_ok=True)
    
    # Extract different file types from content
    lines = content.split('\n')
    current_file = None
    current_content = []
    files_created = []
    
    for line in lines:
        # Look for file indicators
        if any(indicator in line.lower() for indicator in ['dockerfile', 'docker-compose', '.yml', '.yaml', '.json', '.sh']):
            if current_file:
                # Save previous file
                with open(infra_dir / current_file, 'w') as f:
                    f.write('\n'.join(current_content))
                files_created.append(str(infra_dir / current_file))
            
            # Determine filename
            if 'dockerfile' in line.lower():
                current_file = 'Dockerfile'
            elif 'docker-compose' in line.lower():
                current_file = 'docker-compose.yml'
            elif '.yml' in line or '.yaml' in line:
                # Extract filename
                parts = line.split()
                for part in parts:
                    if '.yml' in part or '.yaml' in part:
                        current_file = part.strip('`').strip(':')
                        break
                else:
                    current_file = f"{infra_type}.yml"
            elif '.json' in line:
                current_file = f"{infra_type}.json"
            elif '.sh' in line:
                current_file = f"{infra_type}.sh"
            else:
                current_file = f"{infra_type}_config.yml"
            
            current_content = []
            
        elif line.startswith('```'):
            # End of code block
            if current_file and current_content:
                with open(infra_dir / current_file, 'w') as f:
                    f.write('\n'.join(current_content))
                files_created.append(str(infra_dir / current_file))
                current_file = None
                current_content = []
                
        elif current_file:
            current_content.append(line)
    
    # Save any remaining content
    if current_file and current_content:
        with open(infra_dir / current_file, 'w') as f:
            f.write('\n'.join(current_content))
        files_created.append(str(infra_dir / current_file))
    
    # If no specific files found, save as general config
    if not files_created:
        filename = f"{infra_type}_config.yml"
        with open(infra_dir / filename, 'w') as f:
            f.write(content)
        files_created.append(str(infra_dir / filename))
    
    return files_created

def generate_deployment_guide(output_dir, generated_files):
    """Generate a comprehensive deployment guide"""
    
    guide_content = """# Meta² Orchestrator Deployment Guide

This guide covers deploying the Meta² Orchestrator using the auto-generated infrastructure configurations.

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Kubernetes cluster (for K8s deployment)
- CI/CD platform (GitHub Actions or GitLab CI)

### Local Development
```bash
# Using Docker Compose
docker-compose up -d

# Check health
curl http://localhost:8080/healthz
```

### Production Deployment

#### Option 1: Kubernetes
```bash
# Apply configurations
kubectl apply -f infrastructure/kubernetes/

# Check deployment
kubectl get pods -l app=meta2-orchestrator
```

#### Option 2: Docker Swarm
```bash
# Deploy stack
docker stack deploy -c docker-compose.yml meta2-orchestrator
```

## 📊 Monitoring Setup

### Prometheus + Grafana
```bash
# Deploy monitoring stack
kubectl apply -f infrastructure/monitoring/

# Access Grafana
kubectl port-forward svc/grafana 3000:3000
```

### Key Metrics to Monitor
- API response times
- Error rates
- Request throughput
- Resource utilization

## 🔄 CI/CD Pipeline

### GitHub Actions
The generated workflows include:
- Automated testing
- Security scanning
- Docker image building
- Deployment automation

### Manual Deployment
```bash
# Build and push image
docker build -t meta2-orchestrator:latest .
docker push your-registry/meta2-orchestrator:latest

# Update deployment
kubectl set image deployment/meta2-orchestrator app=your-registry/meta2-orchestrator:latest
```

## 🔧 Configuration

### Environment Variables
- `ORCH_API_KEY`: API authentication key
- `META2_BASE_URL`: Base URL for the service
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARN, ERROR)

### Scaling
```bash
# Horizontal scaling
kubectl scale deployment meta2-orchestrator --replicas=5

# Auto-scaling (if HPA is configured)
kubectl autoscale deployment meta2-orchestrator --cpu-percent=70 --min=2 --max=10
```

## 🛡️ Security Considerations

### Network Security
- Use network policies to restrict traffic
- Enable TLS/SSL for all communications
- Implement proper authentication and authorization

### Container Security
- Run containers as non-root user
- Use minimal base images
- Regularly update dependencies
- Scan images for vulnerabilities

## 📋 Troubleshooting

### Common Issues
1. **Service not starting**: Check logs with `kubectl logs`
2. **High memory usage**: Adjust resource limits
3. **Slow responses**: Check database connections and caching

### Health Checks
```bash
# Check API health
curl http://your-domain/healthz

# Check metrics
curl http://your-domain/metrics/summary
```

## 🔄 Updates and Maintenance

### Rolling Updates
```bash
# Update with zero downtime
kubectl rollout restart deployment/meta2-orchestrator

# Check rollout status
kubectl rollout status deployment/meta2-orchestrator
```

### Backup and Recovery
- Database backups (if applicable)
- Configuration backups
- Disaster recovery procedures

## 📞 Support

For issues with the generated infrastructure:
1. Check the deployment logs
2. Verify configuration files
3. Test connectivity and permissions
4. Review monitoring dashboards

---

*This deployment guide was automatically generated by the Meta² Orchestrator as part of its self-bootstrapping process.*
"""
    
    guide_path = output_dir / "infrastructure" / "DEPLOYMENT_GUIDE.md"
    with open(guide_path, 'w') as f:
        f.write(guide_content)
    
    return str(guide_path)

def main():
    """Main function for Level 6 bootstrap"""
    base_url = os.getenv("META2_BASE_URL", "http://127.0.0.1:8080")
    api_key = os.getenv("ORCH_API_KEY", "change-me")
    
    print("🏗️  Generating infrastructure automation...")
    
    results = {
        "level": 6,
        "name": "Infrastructure Automation",
        "timestamp": str(Path(__file__).stat().st_mtime),
        "generated_infrastructure": {},
        "generated_files": []
    }
    
    output_dir = Path("./generated")
    output_dir.mkdir(exist_ok=True)
    
    client = Client(base_url=base_url)
    if api_key:
        client = client.with_headers({"X-API-Key": api_key})
    
    with client as session:
        # Generate Docker configurations
        print("  Generating Docker configurations...")
        docker_result = generate_docker_configs(session, api_key)
        results["generated_infrastructure"]["docker"] = docker_result
        
        if docker_result["status"] == "success":
            files = save_infrastructure_files("docker", docker_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Docker configs generated ({len(files)} files)")
        else:
            print(f"    ❌ Docker config generation failed: {docker_result}")
        
        # Generate Kubernetes configurations
        print("  Generating Kubernetes configurations...")
        k8s_result = generate_kubernetes_configs(session, api_key)
        results["generated_infrastructure"]["kubernetes"] = k8s_result
        
        if k8s_result["status"] == "success":
            files = save_infrastructure_files("kubernetes", k8s_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Kubernetes configs generated ({len(files)} files)")
        else:
            print(f"    ❌ Kubernetes config generation failed: {k8s_result}")
        
        # Generate CI/CD pipelines
        print("  Generating CI/CD pipelines...")
        cicd_result = generate_cicd_pipelines(session, api_key)
        results["generated_infrastructure"]["cicd"] = cicd_result
        
        if cicd_result["status"] == "success":
            files = save_infrastructure_files("cicd", cicd_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ CI/CD pipelines generated ({len(files)} files)")
        else:
            print(f"    ❌ CI/CD pipeline generation failed: {cicd_result}")
        
        # Generate monitoring configurations
        print("  Generating monitoring configurations...")
        monitoring_result = generate_monitoring_configs(session, api_key)
        results["generated_infrastructure"]["monitoring"] = monitoring_result
        
        if monitoring_result["status"] == "success":
            files = save_infrastructure_files("monitoring", monitoring_result["content"], output_dir)
            results["generated_files"].extend(files)
            print(f"    ✅ Monitoring configs generated ({len(files)} files)")
        else:
            print(f"    ❌ Monitoring config generation failed: {monitoring_result}")
    
    # Generate deployment guide
    print("  Generating deployment guide...")
    guide_path = generate_deployment_guide(output_dir, results["generated_files"])
    results["generated_files"].append(guide_path)
    print(f"    ✅ Deployment guide generated: {guide_path}")
    
    # Determine overall status
    successful_infra = sum(1 for infra in results["generated_infrastructure"].values() if infra["status"] == "success")
    total_infra = len(results["generated_infrastructure"])
    
    results["status"] = "completed" if successful_infra > 0 else "failed"
    results["message"] = f"Generated {successful_infra}/{total_infra} infrastructure components successfully"
    results["improvements"] = [
        "Production-ready Docker configurations",
        "Kubernetes deployment manifests",
        "Automated CI/CD pipelines",
        "Comprehensive monitoring setup",
        "Complete deployment documentation"
    ]
    
    # Save results
    with open(output_dir / "level_6_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"📊 Level 6 Status: {results['status']}")
    print(f"🏗️  Generated {len(results['generated_files'])} infrastructure files")
    
    return results

if __name__ == "__main__":
    main()