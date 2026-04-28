#!/usr/bin/env python3
"""
Interactive CLI for Website Development Crew
Provides a user-friendly interface to create websites using AI agents
"""

import asyncio
import sys
from typing import Optional
from website_dev_crew import WebsiteDevCrew
from config import PROJECT_TEMPLATES, TECH_STACKS


class InteractiveCLI:
    """Interactive command-line interface for the website development crew"""
    
    def __init__(self):
        self.project_name = None
        self.project_type = None
        self.tech_stack = None
        self.custom_requirements = None
    
    def print_header(self):
        """Print application header"""
        print("\n" + "="*80)
        print("🤖 AI Multi-Agent Website Development Crew")
        print("="*80)
        print("Develop complete websites using specialized AI agents")
        print("="*80 + "\n")
    
    def print_section(self, title: str):
        """Print section header"""
        print(f"\n{'─'*80}")
        print(f"  {title}")
        print(f"{'─'*80}\n")
    
    def get_input(self, prompt: str, default: Optional[str] = None) -> str:
        """Get user input with optional default"""
        if default:
            prompt = f"{prompt} [{default}]: "
        else:
            prompt = f"{prompt}: "
        
        response = input(prompt).strip()
        return response if response else default
    
    def select_project_type(self):
        """Let user select project type"""
        self.print_section("Step 1: Select Project Type")
        
        print("Available project templates:\n")
        templates = list(PROJECT_TEMPLATES.keys())
        
        for idx, template_key in enumerate(templates, 1):
            template = PROJECT_TEMPLATES[template_key]
            print(f"  {idx}. {template['name']}")
            print(f"     {template['description']}")
            print()
        
        while True:
            choice = self.get_input("Select project type (1-5)", "1")
            try:
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(templates):
                    self.project_type = templates[choice_idx]
                    template = PROJECT_TEMPLATES[self.project_type]
                    print(f"\n✓ Selected: {template['name']}")
                    return
            except ValueError:
                pass
            print("Invalid choice. Please try again.")
    
    def select_tech_stack(self):
        """Let user select technology stack"""
        self.print_section("Step 2: Select Technology Stack")
        
        print("Available technology stacks:\n")
        stacks = list(TECH_STACKS.keys())
        
        for idx, stack_key in enumerate(stacks, 1):
            stack = TECH_STACKS[stack_key]
            print(f"  {idx}. {stack_key.replace('_', ' ').title()}")
            print(f"     Backend: {stack['backend']}")
            print(f"     Frontend: {stack['frontend']}")
            print(f"     Database: {stack['database']}")
            print()
        
        while True:
            choice = self.get_input("Select technology stack (1-4)", "1")
            try:
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(stacks):
                    self.tech_stack = stacks[choice_idx]
                    print(f"\n✓ Selected: {self.tech_stack}")
                    return
            except ValueError:
                pass
            print("Invalid choice. Please try again.")
    
    def get_project_details(self):
        """Get project name and custom requirements"""
        self.print_section("Step 3: Project Details")
        
        self.project_name = self.get_input("Enter project name", "my_website")
        self.project_name = self.project_name.replace(" ", "_").lower()
        
        print("\n" + "─"*80)
        print("Enter any additional requirements (press Enter when done):")
        print("─"*80)
        
        template = PROJECT_TEMPLATES[self.project_type]
        
        # Build requirements
        requirements_parts = [
            f"Project Type: {template['name']}",
            f"\nDescription: {template['description']}",
            f"\nTechnology Stack:",
            f"- Backend: {TECH_STACKS[self.tech_stack]['backend']}",
            f"- Frontend: {TECH_STACKS[self.tech_stack]['frontend']}",
            f"- Database: {TECH_STACKS[self.tech_stack]['database']}",
        ]
        
        if template['default_features']:
            requirements_parts.append("\nCore Features:")
            for feature in template['default_features']:
                requirements_parts.append(f"- {feature}")
        
        # Get custom requirements
        custom_req = self.get_input("\nAdditional requirements (or press Enter to skip)", "")
        
        if custom_req:
            requirements_parts.append(f"\nAdditional Requirements:\n{custom_req}")
        
        self.custom_requirements = "\n".join(requirements_parts)
    
    def confirm_details(self) -> bool:
        """Show summary and confirm"""
        self.print_section("Summary")
        
        template = PROJECT_TEMPLATES[self.project_type]
        stack = TECH_STACKS[self.tech_stack]
        
        print(f"Project Name: {self.project_name}")
        print(f"Project Type: {template['name']}")
        print(f"Technology Stack: {self.tech_stack}")
        print(f"\nBackend: {stack['backend']}")
        print(f"Frontend: {stack['frontend']}")
        print(f"Database: {stack['database']}")
        
        print("\n" + "─"*80)
        print("The AI crew will now develop your website end-to-end including:")
        print("  • Requirements analysis")
        print("  • System architecture")
        print("  • Database design")
        print("  • UI/UX design")
        print("  • Backend development")
        print("  • Frontend development")
        print("  • Testing strategy")
        print("  • Deployment configuration")
        print("─"*80 + "\n")
        
        confirm = self.get_input("Proceed with development? (yes/no)", "yes")
        return confirm.lower() in ['yes', 'y']
    
    async def run_development(self):
        """Execute the development process"""
        print("\n" + "="*80)
        print("🚀 Starting AI Multi-Agent Development Process")
        print("="*80)
        print("\nThis may take several minutes. Please wait...\n")
        
        # Initialize crew
        crew = WebsiteDevCrew(project_name=self.project_name)
        
        # Run development
        results = await crew.develop_website(self.custom_requirements)
        
        # Save results
        project_dir = await crew.save_results(results)
        
        return project_dir
    
    def show_completion(self, project_dir: str):
        """Show completion message"""
        print("\n" + "="*80)
        print("✅ WEBSITE DEVELOPMENT COMPLETE!")
        print("="*80)
        print(f"\nYour website has been developed by the AI agent crew!")
        print(f"\n📁 Project location: {project_dir}")
        print("\n📄 Generated files:")
        print("  • 1_REQUIREMENTS.md - Requirements specification")
        print("  • 2_ARCHITECTURE.md - System architecture")
        print("  • 3_DATABASE.sql - Database schema")
        print("  • 4_UI_DESIGN.md - UI/UX design")
        print("  • 5_BACKEND.py - Backend code")
        print("  • 6_FRONTEND.html - Frontend code")
        print("  • 7_TESTING.md - Testing strategy")
        print("  • 8_DEPLOYMENT.md - Deployment config")
        print("  • COMPLETE_PROJECT_REPORT.md - Full documentation")
        print("\n" + "="*80)
        print("\n🎉 Thank you for using AI Multi-Agent Website Development Crew!")
        print("="*80 + "\n")
    
    async def run(self):
        """Run the interactive CLI"""
        try:
            self.print_header()
            
            # Step 1: Select project type
            self.select_project_type()
            
            # Step 2: Select tech stack
            self.select_tech_stack()
            
            # Step 3: Get project details
            self.get_project_details()
            
            # Step 4: Confirm and run
            if self.confirm_details():
                project_dir = await self.run_development()
                self.show_completion(project_dir)
            else:
                print("\n❌ Development cancelled.")
                return 1
            
            return 0
            
        except KeyboardInterrupt:
            print("\n\n❌ Development cancelled by user.")
            return 1
        except Exception as e:
            print(f"\n\n❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
            return 1


async def main():
    """Main entry point"""
    cli = InteractiveCLI()
    return await cli.run()


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
