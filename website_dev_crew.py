#!/usr/bin/env python3
"""
Multi-Agent Website Development Crew
A comprehensive system that uses multiple AI agents to develop websites end-to-end
"""

import json
import os
import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
import asyncio


@dataclass
class Agent:
    """Represents an AI agent with specific role and expertise"""
    name: str
    role: str
    goal: str
    backstory: str
    tools: List[str] = field(default_factory=list)
    
    def __str__(self):
        return f"{self.name} ({self.role})"


@dataclass
class Task:
    """Represents a task to be completed by an agent"""
    description: str
    agent: Agent
    expected_output: str
    context: List['Task'] = field(default_factory=list)
    output: Optional[str] = None
    
    def __str__(self):
        return f"Task for {self.agent.name}: {self.description[:50]}..."


class AnthropicAPI:
    """Wrapper for Anthropic API calls"""
    
    def __init__(self):
        self.api_url = "https://api.anthropic.com/v1/messages"
        self.model = "claude-sonnet-4-20250514"
    
    async def call_api(self, messages: List[Dict], system: str = "") -> str:
        """Make async API call to Claude"""
        import urllib.request
        import urllib.error
        
        payload = {
            "model": self.model,
            "max_tokens": 4000,
            "messages": messages
        }
        
        if system:
            payload["system"] = system
        
        headers = {
            "Content-Type": "application/json",
        }
        
        try:
            # Convert payload to JSON bytes
            data = json.dumps(payload).encode('utf-8')
            
            # Create request
            req = urllib.request.Request(
                self.api_url,
                data=data,
                headers=headers,
                method='POST'
            )
            
            # Make request in executor to keep it async
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None,
                lambda: urllib.request.urlopen(req, timeout=60)
            )
            
            # Parse response
            response_data = json.loads(response.read().decode('utf-8'))
            
            if 'content' in response_data:
                # Extract text from response
                text_parts = [item['text'] for item in response_data['content'] if item.get('type') == 'text']
                return '\n'.join(text_parts)
            else:
                return f"Error: {response_data}"
                
        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            return f"HTTP Error {e.code}: {error_body}"
        except Exception as e:
            return f"API Error: {str(e)}"


class WebsiteDevCrew:
    """Main crew orchestrator for website development"""
    
    def __init__(self, project_name: str = "website_project"):
        self.project_name = project_name
        self.api = AnthropicAPI()
        self.agents = self._create_agents()
        self.project_context = {}
        
    def _create_agents(self) -> Dict[str, Agent]:
        """Create specialized agents for website development"""
        
        agents = {
            "requirements_analyst": Agent(
                name="Requirements Analyst",
                role="Business Analyst & Requirements Gatherer",
                goal="Understand client needs and create detailed technical specifications",
                backstory="Expert business analyst with 10+ years experience translating "
                         "client needs into technical requirements. Specialized in web projects.",
                tools=["document_analysis", "requirement_extraction"]
            ),
            
            "architect": Agent(
                name="Solutions Architect",
                role="Technical Architecture Designer",
                goal="Design robust, scalable website architecture and technology stack",
                backstory="Senior software architect with expertise in modern web technologies, "
                         "databases, and cloud infrastructure. Focuses on best practices.",
                tools=["architecture_design", "tech_stack_selection"]
            ),
            
            "ui_designer": Agent(
                name="UI/UX Designer",
                role="User Interface & Experience Designer",
                goal="Create beautiful, user-friendly designs and wireframes",
                backstory="Award-winning UI/UX designer with expertise in modern design principles, "
                         "accessibility, and responsive design.",
                tools=["wireframe_creation", "design_systems"]
            ),
            
            "frontend_dev": Agent(
                name="Frontend Developer",
                role="Frontend Development Specialist",
                goal="Build responsive, interactive frontend using modern frameworks",
                backstory="Senior frontend developer expert in React, Vue, HTML5, CSS3, "
                         "and modern JavaScript. Focuses on performance and accessibility.",
                tools=["html_css_js", "react", "responsive_design"]
            ),
            
            "backend_dev": Agent(
                name="Backend Developer",
                role="Backend Development Specialist",
                goal="Develop robust backend APIs and database systems",
                backstory="Full-stack backend developer with expertise in Python, Node.js, "
                         "databases, and RESTful APIs. Security-focused.",
                tools=["python", "database", "api_development"]
            ),
            
            "database_expert": Agent(
                name="Database Engineer",
                role="Database Design & Implementation Specialist",
                goal="Design and implement efficient database schemas",
                backstory="Database specialist with expertise in SQL, NoSQL, optimization, "
                         "and data modeling. Ensures data integrity and performance.",
                tools=["sql", "database_design", "data_modeling"]
            ),
            
            "qa_engineer": Agent(
                name="QA Engineer",
                role="Quality Assurance & Testing Specialist",
                goal="Ensure website quality through comprehensive testing",
                backstory="QA engineer with expertise in automated testing, performance testing, "
                         "and security testing. Committed to bug-free releases.",
                tools=["testing", "test_automation", "security_testing"]
            ),
            
            "devops": Agent(
                name="DevOps Engineer",
                role="DevOps & Deployment Specialist",
                goal="Set up CI/CD pipelines and manage deployment",
                backstory="DevOps expert with experience in Docker, cloud platforms, "
                         "and automation. Ensures smooth deployments.",
                tools=["docker", "deployment", "monitoring"]
            )
        }
        
        return agents
    
    async def execute_task(self, task: Task) -> str:
        """Execute a single task using the assigned agent"""
        
        # Build context from previous tasks
        context_info = ""
        if task.context:
            context_info = "\n\nContext from previous tasks:\n"
            for ctx_task in task.context:
                if ctx_task.output:
                    context_info += f"\n{ctx_task.agent.name} completed:\n{ctx_task.output}\n"
        
        # Build system prompt for the agent
        system_prompt = f"""You are {task.agent.name}, a {task.agent.role}.

Your goal: {task.agent.goal}
Your backstory: {task.agent.backstory}
Available tools: {', '.join(task.agent.tools)}

You are working on the project: {self.project_name}
{context_info}

Task: {task.description}

Expected output: {task.expected_output}

Provide a detailed, professional response that accomplishes this task. Be specific and actionable."""

        messages = [
            {
                "role": "user",
                "content": f"Please complete this task:\n\n{task.description}"
            }
        ]
        
        print(f"\n{'='*80}")
        print(f"🤖 {task.agent.name} is working on:")
        print(f"   {task.description[:100]}...")
        print(f"{'='*80}\n")
        
        result = await self.api.call_api(messages, system=system_prompt)
        task.output = result
        
        print(f"\n✅ {task.agent.name} completed the task!\n")
        
        return result
    
    async def develop_website(self, requirements: str) -> Dict[str, Any]:
        """Execute the full website development workflow"""
        
        print(f"\n🚀 Starting website development for: {self.project_name}")
        print(f"{'='*80}\n")
        
        # Phase 1: Requirements Analysis
        req_task = Task(
            description=f"""Analyze these requirements and create a comprehensive technical specification:

{requirements}

Include:
1. Functional requirements
2. Non-functional requirements
3. User stories
4. Success criteria
5. Constraints and assumptions""",
            agent=self.agents["requirements_analyst"],
            expected_output="Detailed technical specification document"
        )
        
        await self.execute_task(req_task)
        
        # Phase 2: Architecture Design
        arch_task = Task(
            description="""Design the complete technical architecture for this website including:
1. Technology stack (frontend, backend, database)
2. System architecture diagram (describe components)
3. API design approach
4. Security considerations
5. Scalability strategy
6. Hosting recommendations""",
            agent=self.agents["architect"],
            expected_output="Complete architecture specification",
            context=[req_task]
        )
        
        await self.execute_task(arch_task)
        
        # Phase 3: Database Design
        db_task = Task(
            description="""Design the database schema including:
1. Entity-relationship diagram (described)
2. Tables with fields and data types
3. Relationships and constraints
4. Indexes for performance
5. Sample queries
6. Provide complete SQL schema""",
            agent=self.agents["database_expert"],
            expected_output="Complete database schema with SQL",
            context=[req_task, arch_task]
        )
        
        await self.execute_task(db_task)
        
        # Phase 4: UI/UX Design
        ui_task = Task(
            description="""Create UI/UX design specification including:
1. Wireframes description for key pages
2. Color scheme and typography
3. Component library
4. Responsive design strategy
5. Navigation flow
6. Accessibility considerations""",
            agent=self.agents["ui_designer"],
            expected_output="Complete UI/UX design specification",
            context=[req_task, arch_task]
        )
        
        await self.execute_task(ui_task)
        
        # Phase 5: Backend Development
        backend_task = Task(
            description="""Develop the backend application including:
1. Complete backend code (Python Flask/FastAPI)
2. RESTful API endpoints
3. Database integration
4. Authentication & authorization
5. Error handling
6. Input validation
7. Provide full working code""",
            agent=self.agents["backend_dev"],
            expected_output="Complete backend application code",
            context=[req_task, arch_task, db_task]
        )
        
        await self.execute_task(backend_task)
        
        # Phase 6: Frontend Development
        frontend_task = Task(
            description="""Develop the frontend application including:
1. Complete HTML/CSS/JavaScript code
2. Responsive design implementation
3. API integration
4. Form validation
5. Interactive features
6. Cross-browser compatibility
7. Provide full working code with modern styling""",
            agent=self.agents["frontend_dev"],
            expected_output="Complete frontend application code",
            context=[req_task, arch_task, ui_task, backend_task]
        )
        
        await self.execute_task(frontend_task)
        
        # Phase 7: Testing Strategy
        qa_task = Task(
            description="""Create comprehensive testing strategy including:
1. Unit test examples
2. Integration test plans
3. End-to-end test scenarios
4. Performance testing approach
5. Security testing checklist
6. Test automation recommendations
7. Provide sample test code""",
            agent=self.agents["qa_engineer"],
            expected_output="Complete testing strategy and sample tests",
            context=[frontend_task, backend_task]
        )
        
        await self.execute_task(qa_task)
        
        # Phase 8: Deployment Strategy
        devops_task = Task(
            description="""Create deployment strategy including:
1. Dockerfile for containerization
2. Docker Compose configuration
3. CI/CD pipeline setup
4. Environment configuration
5. Deployment steps
6. Monitoring setup
7. Backup strategy
8. Provide complete deployment files""",
            agent=self.agents["devops"],
            expected_output="Complete deployment configuration",
            context=[backend_task, frontend_task]
        )
        
        await self.execute_task(devops_task)
        
        # Compile results
        results = {
            "project_name": self.project_name,
            "phases": {
                "requirements": req_task.output,
                "architecture": arch_task.output,
                "database": db_task.output,
                "ui_design": ui_task.output,
                "backend": backend_task.output,
                "frontend": frontend_task.output,
                "testing": qa_task.output,
                "deployment": devops_task.output
            }
        }
        
        return results
    
    async def save_results(self, results: Dict[str, Any], output_dir: str = "/mnt/user-data/outputs"):
        """Save all development artifacts to files"""
        
        project_dir = f"{output_dir}/{self.project_name}"
        os.makedirs(project_dir, exist_ok=True)
        
        # Save summary
        with open(f"{project_dir}/PROJECT_SUMMARY.md", "w") as f:
            f.write(f"# {self.project_name} - Development Summary\n\n")
            f.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("## Project Overview\n\n")
            f.write("This project was developed using an AI multi-agent crew system.\n\n")
        
        # Save each phase
        phases = {
            "requirements": ("1_REQUIREMENTS.md", "Requirements Analysis"),
            "architecture": ("2_ARCHITECTURE.md", "System Architecture"),
            "database": ("3_DATABASE.sql", "Database Schema"),
            "ui_design": ("4_UI_DESIGN.md", "UI/UX Design"),
            "backend": ("5_BACKEND.py", "Backend Code"),
            "frontend": ("6_FRONTEND.html", "Frontend Code"),
            "testing": ("7_TESTING.md", "Testing Strategy"),
            "deployment": ("8_DEPLOYMENT.md", "Deployment Configuration")
        }
        
        for phase_key, (filename, title) in phases.items():
            content = results["phases"][phase_key]
            filepath = f"{project_dir}/{filename}"
            
            with open(filepath, "w") as f:
                f.write(f"# {title}\n\n")
                f.write(content)
        
        # Create a complete project report
        with open(f"{project_dir}/COMPLETE_PROJECT_REPORT.md", "w") as f:
            f.write(f"# Complete Project Report: {self.project_name}\n\n")
            f.write(f"**Generated:** {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("---\n\n")
            
            for phase_key, (filename, title) in phases.items():
                f.write(f"## {title}\n\n")
                f.write(results["phases"][phase_key])
                f.write("\n\n---\n\n")
        
        print(f"\n✅ All project files saved to: {project_dir}")
        return project_dir


async def main():
    """Main execution function"""
    
    # Example project requirements
    requirements = """
    Create a Task Management Web Application with the following features:
    
    1. User authentication (signup, login, logout)
    2. Dashboard showing all tasks
    3. Create, read, update, delete (CRUD) tasks
    4. Tasks should have: title, description, priority, status, due date
    5. Filter tasks by status and priority
    6. Search functionality
    7. Responsive design for mobile and desktop
    8. RESTful API backend
    9. SQLite database for development
    10. Modern, clean UI with good UX
    
    Target users: Small teams and individuals who need to track their tasks
    Technology preferences: Python backend, modern JavaScript frontend
    """
    
    # Initialize the crew
    crew = WebsiteDevCrew(project_name="task_manager_app")
    
    # Execute the development process
    results = await crew.develop_website(requirements)
    
    # Save all artifacts
    project_dir = await crew.save_results(results)
    
    print("\n" + "="*80)
    print("🎉 WEBSITE DEVELOPMENT COMPLETE!")
    print("="*80)
    print(f"\nProject artifacts saved to: {project_dir}")
    print("\nGenerated files:")
    print("  - 1_REQUIREMENTS.md - Complete requirements specification")
    print("  - 2_ARCHITECTURE.md - System architecture design")
    print("  - 3_DATABASE.sql - Database schema")
    print("  - 4_UI_DESIGN.md - UI/UX design specifications")
    print("  - 5_BACKEND.py - Backend application code")
    print("  - 6_FRONTEND.html - Frontend application code")
    print("  - 7_TESTING.md - Testing strategy")
    print("  - 8_DEPLOYMENT.md - Deployment configuration")
    print("  - COMPLETE_PROJECT_REPORT.md - Full project documentation")
    print("\n" + "="*80)
    
    return project_dir


if __name__ == "__main__":
    # Run the async main function
    import asyncio
    asyncio.run(main())
