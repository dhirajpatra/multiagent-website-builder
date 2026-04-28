"""
Configuration for the Website Development Crew
"""

# Agent configurations
AGENTS_CONFIG = {
    "requirements_analyst": {
        "max_tokens": 4000,
        "temperature": 0.3,  # More deterministic for requirements
        "expertise": ["business_analysis", "requirement_gathering", "documentation"]
    },
    "architect": {
        "max_tokens": 4000,
        "temperature": 0.4,
        "expertise": ["system_design", "scalability", "security", "cloud_architecture"]
    },
    "ui_designer": {
        "max_tokens": 4000,
        "temperature": 0.7,  # More creative for design
        "expertise": ["ui_ux", "wireframing", "design_systems", "accessibility"]
    },
    "frontend_dev": {
        "max_tokens": 4000,
        "temperature": 0.2,  # Very deterministic for code
        "expertise": ["html", "css", "javascript", "react", "vue", "responsive_design"]
    },
    "backend_dev": {
        "max_tokens": 4000,
        "temperature": 0.2,
        "expertise": ["python", "fastapi", "flask", "django", "api_development"]
    },
    "database_expert": {
        "max_tokens": 4000,
        "temperature": 0.2,
        "expertise": ["sql", "postgresql", "mysql", "mongodb", "redis"]
    },
    "qa_engineer": {
        "max_tokens": 4000,
        "temperature": 0.3,
        "expertise": ["testing", "pytest", "selenium", "jest", "security_testing"]
    },
    "devops": {
        "max_tokens": 4000,
        "temperature": 0.3,
        "expertise": ["docker", "kubernetes", "ci_cd", "aws", "monitoring"]
    }
}

# Project templates
PROJECT_TEMPLATES = {
    "ecommerce": {
        "name": "E-Commerce Platform",
        "description": "Full-featured e-commerce website with shopping cart, payment processing, and order management",
        "default_features": [
            "Product catalog with categories",
            "Shopping cart",
            "User authentication",
            "Payment integration",
            "Order management",
            "Admin panel"
        ]
    },
    "blog": {
        "name": "Blog Platform",
        "description": "Content management system for blogging with rich text editor",
        "default_features": [
            "Post creation and editing",
            "Categories and tags",
            "Comments system",
            "User authentication",
            "Search functionality",
            "RSS feed"
        ]
    },
    "portfolio": {
        "name": "Portfolio Website",
        "description": "Professional portfolio website for showcasing work",
        "default_features": [
            "Project showcase",
            "About section",
            "Contact form",
            "Resume/CV section",
            "Blog integration",
            "Responsive design"
        ]
    },
    "dashboard": {
        "name": "Analytics Dashboard",
        "description": "Data visualization dashboard with charts and metrics",
        "default_features": [
            "Data visualization",
            "Real-time updates",
            "User authentication",
            "Export functionality",
            "Customizable widgets",
            "Multi-user support"
        ]
    },
    "custom": {
        "name": "Custom Project",
        "description": "Fully customized project based on user requirements",
        "default_features": []
    }
}

# Technology stack options
TECH_STACKS = {
    "modern_python": {
        "backend": "FastAPI",
        "frontend": "React + Tailwind CSS",
        "database": "PostgreSQL",
        "cache": "Redis",
        "deployment": "Docker + AWS"
    },
    "django_stack": {
        "backend": "Django",
        "frontend": "Django Templates + Bootstrap",
        "database": "PostgreSQL",
        "cache": "Redis",
        "deployment": "Docker + Heroku"
    },
    "node_stack": {
        "backend": "Express.js",
        "frontend": "Vue.js + Vuetify",
        "database": "MongoDB",
        "cache": "Redis",
        "deployment": "Docker + DigitalOcean"
    },
    "jamstack": {
        "backend": "Serverless Functions",
        "frontend": "Next.js",
        "database": "PostgreSQL (Supabase)",
        "cache": "CDN",
        "deployment": "Vercel"
    }
}

# Workflow phases
WORKFLOW_PHASES = [
    {
        "name": "requirements",
        "agent": "requirements_analyst",
        "description": "Analyze and document requirements",
        "dependencies": []
    },
    {
        "name": "architecture",
        "agent": "architect",
        "description": "Design system architecture",
        "dependencies": ["requirements"]
    },
    {
        "name": "database",
        "agent": "database_expert",
        "description": "Design database schema",
        "dependencies": ["requirements", "architecture"]
    },
    {
        "name": "ui_design",
        "agent": "ui_designer",
        "description": "Create UI/UX design",
        "dependencies": ["requirements", "architecture"]
    },
    {
        "name": "backend",
        "agent": "backend_dev",
        "description": "Develop backend application",
        "dependencies": ["architecture", "database"]
    },
    {
        "name": "frontend",
        "agent": "frontend_dev",
        "description": "Develop frontend application",
        "dependencies": ["architecture", "ui_design", "backend"]
    },
    {
        "name": "testing",
        "agent": "qa_engineer",
        "description": "Create testing strategy",
        "dependencies": ["frontend", "backend"]
    },
    {
        "name": "deployment",
        "agent": "devops",
        "description": "Setup deployment pipeline",
        "dependencies": ["frontend", "backend"]
    }
]

# Output file configurations
OUTPUT_FILES = {
    "requirements": {
        "filename": "1_REQUIREMENTS.md",
        "title": "Requirements Analysis"
    },
    "architecture": {
        "filename": "2_ARCHITECTURE.md",
        "title": "System Architecture"
    },
    "database": {
        "filename": "3_DATABASE.sql",
        "title": "Database Schema"
    },
    "ui_design": {
        "filename": "4_UI_DESIGN.md",
        "title": "UI/UX Design"
    },
    "backend": {
        "filename": "5_BACKEND.py",
        "title": "Backend Code"
    },
    "frontend": {
        "filename": "6_FRONTEND.html",
        "title": "Frontend Code"
    },
    "testing": {
        "filename": "7_TESTING.md",
        "title": "Testing Strategy"
    },
    "deployment": {
        "filename": "8_DEPLOYMENT.md",
        "title": "Deployment Configuration"
    }
}
