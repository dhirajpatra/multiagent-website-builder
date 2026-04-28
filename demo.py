#!/usr/bin/env python3
"""
Demo Runner - Quick demonstration of the Website Development Crew
"""

import asyncio
import time
from website_dev_crew import WebsiteDevCrew


async def run_demo():
    """Run a quick demo"""
    
    print("\n" + "="*80)
    print("🤖 AI Multi-Agent Website Development Crew - DEMO")
    print("="*80)
    
    demo_requirements = """
    Create a Task Management Web Application:
    
    Features:
    1. User authentication (register/login)
    2. Create, edit, delete tasks
    3. Mark tasks complete
    4. View all tasks
    
    Technical: Python FastAPI backend, HTML/CSS/JS frontend, SQLite database
    Design: Clean, minimal, mobile-friendly
    """
    
    print("\n📋 Demo Project: Task Manager")
    print(demo_requirements)
    
    crew = WebsiteDevCrew(project_name="demo_task_manager")
    results = await crew.develop_website(demo_requirements)
    project_dir = await crew.save_results(results)
    
    print(f"\n✅ Demo completed! Files at: {project_dir}")
    return project_dir


if __name__ == "__main__":
    asyncio.run(run_demo())
