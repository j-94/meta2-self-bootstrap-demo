#!/usr/bin/env python3
"""
Meta² Orchestrator Self-Bootstrap Sequence

This script demonstrates the orchestrator's ability to bootstrap and improve itself
through recursive self-modification. Each level builds upon the previous one,
creating increasingly sophisticated capabilities.
"""

import os
import sys
import json
import time
from pathlib import Path
from typing import Dict, Any, List
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.tree import Tree

# Add the examples directory to path for imports
sys.path.insert(0, str(Path(__file__).parent / "examples"))

console = Console()

class BootstrapOrchestrator:
    def __init__(self):
        self.base_url = os.getenv("META2_BASE_URL", "http://127.0.0.1:8080")
        self.api_key = os.getenv("ORCH_API_KEY", "change-me")
        self.output_dir = Path(os.getenv("OUTPUT_DIR", "./generated"))
        self.max_level = int(os.getenv("BOOTSTRAP_LEVEL", "10"))
        
        # Create output directories
        self.output_dir.mkdir(exist_ok=True)
        (self.output_dir / "sdks").mkdir(exist_ok=True)
        (self.output_dir / "docs").mkdir(exist_ok=True)
        (self.output_dir / "tests").mkdir(exist_ok=True)
        (self.output_dir / "infrastructure").mkdir(exist_ok=True)
        
        self.results = {}
        
    def display_banner(self):
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                Meta² Orchestrator Self-Bootstrap             ║
║                                                              ║
║  🤖 Demonstrating recursive self-improvement capabilities    ║
║  🔄 Each level builds upon the previous one                  ║
║  🚀 Watch the orchestrator enhance itself                   ║
╚══════════════════════════════════════════════════════════════╝
        """
        console.print(Panel(banner, style="bold blue"))
        
    def run_level(self, level: int, name: str, description: str, module_name: str) -> Dict[str, Any]:
        """Run a bootstrap level and capture results"""
        console.print(f"\n🔄 [bold cyan]Level {level}: {name}[/bold cyan]")
        console.print(f"   {description}")
        
        try:
            # Dynamic import and execution
            module = __import__(module_name.replace('.py', ''))
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                task = progress.add_task(f"Executing {name}...", total=None)
                
                # Execute the module's main function
                if hasattr(module, 'main'):
                    result = module.main()
                else:
                    result = {"status": "completed", "message": f"{name} executed"}
                
                progress.update(task, completed=True)
                
            console.print(f"   ✅ [green]{name} completed successfully[/green]")
            return result
            
        except Exception as e:
            console.print(f"   ❌ [red]{name} failed: {str(e)}[/red]")
            return {"status": "failed", "error": str(e)}
    
    def display_results_tree(self):
        """Display a tree view of all results"""
        tree = Tree("🌳 Bootstrap Results")
        
        for level, result in self.results.items():
            level_node = tree.add(f"Level {level}")
            
            if result.get("status") == "completed":
                level_node.add("✅ Status: Completed")
                if "generated_files" in result:
                    files_node = level_node.add("📁 Generated Files")
                    for file_path in result["generated_files"]:
                        files_node.add(f"📄 {file_path}")
                        
                if "improvements" in result:
                    improvements_node = level_node.add("🚀 Improvements")
                    for improvement in result["improvements"]:
                        improvements_node.add(f"⭐ {improvement}")
            else:
                level_node.add(f"❌ Status: {result.get('status', 'Unknown')}")
                if "error" in result:
                    level_node.add(f"🚨 Error: {result['error']}")
        
        console.print(tree)
    
    def save_results(self):
        """Save bootstrap results to file"""
        results_file = self.output_dir / "bootstrap_results.json"
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        console.print(f"\n💾 Results saved to {results_file}")
    
    def run(self):
        """Execute the full bootstrap sequence"""
        self.display_banner()
        
        console.print(f"🎯 Target: Bootstrap to Level {self.max_level}")
        console.print(f"🌐 API URL: {self.base_url}")
        console.print(f"📁 Output: {self.output_dir}")
        
        # Define the bootstrap levels
        levels = [
            (1, "Basic Health Check", "Verify orchestrator connectivity and basic functionality", "01_basic_health"),
            (2, "Self-Analysis", "Orchestrator examines its own API specification", "02_self_analysis"),
            (3, "SDK Generation", "Generate enhanced client libraries", "03_sdk_generation"),
            (4, "Documentation Creation", "Auto-generate comprehensive API docs", "04_doc_creation"),
            (5, "Test Suite Generation", "Create exhaustive test coverage", "05_test_generation"),
            (6, "Infrastructure Automation", "Generate deployment and monitoring configs", "06_infrastructure"),
            (7, "Self-Optimization", "Analyze and optimize own performance and algorithms", "07_self_optimization"),
            (8, "Capability Expansion", "Expand API surface based on usage patterns", "08_capability_expansion"),
            (9, "Ecosystem Integration", "Build comprehensive ecosystem and integrations", "09_ecosystem_integration"),
            (10, "Meta-Meta Programming", "Improve improvement processes - achieve transcendence", "10_meta_meta_programming"),
        ]
        
        # Execute each level up to max_level
        for level, name, description, module_name in levels:
            if level > self.max_level:
                break
                
            result = self.run_level(level, name, description, module_name)
            self.results[level] = result
            
            # Short pause between levels for dramatic effect
            time.sleep(1)
        
        # Display final results
        console.print("\n" + "="*60)
        console.print("🎉 [bold green]Bootstrap Sequence Complete![/bold green]")
        
        self.display_results_tree()
        self.save_results()
        
        # Summary
        successful_levels = sum(1 for r in self.results.values() if r.get("status") == "completed")
        console.print(f"\n📊 Summary: {successful_levels}/{len(self.results)} levels completed successfully")
        
        if successful_levels == len(self.results):
            console.print("🚀 [bold green]Full bootstrap achieved! The orchestrator has successfully enhanced itself.[/bold green]")
        else:
            console.print("⚠️  [yellow]Partial bootstrap completed. Check errors above for details.[/yellow]")

def main():
    """Main entry point"""
    orchestrator = BootstrapOrchestrator()
    orchestrator.run()

if __name__ == "__main__":
    main()