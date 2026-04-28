#!/usr/bin/env python3
"""
Example usage scripts for the Website Development Crew
Demonstrates different ways to use the multi-agent system
"""

import asyncio
from website_dev_crew import WebsiteDevCrew


# Example 1: E-Commerce Website
async def example_ecommerce():
    """Create an e-commerce platform"""
    
    requirements = """
    Create an E-Commerce Platform for selling electronic gadgets:
    
    ## Features Required:
    1. User Management:
       - User registration and login
       - User profiles
       - Order history
       - Wishlist
    
    2. Product Management:
       - Product catalog with categories (Phones, Laptops, Accessories)
       - Product details with images
       - Product search and filters
       - Product reviews and ratings
    
    3. Shopping Experience:
       - Shopping cart
       - Checkout process
       - Multiple payment methods (Credit Card, PayPal)
       - Order tracking
    
    4. Admin Panel:
       - Product management
       - Order management
       - User management
       - Sales analytics
    
    ## Technical Requirements:
    - Fast loading times
    - Secure payment processing
    - Mobile-responsive design
    - SEO-friendly
    - Image optimization
    
    ## Design Requirements:
    - Modern, clean design
    - Easy navigation
    - Professional appearance
    - Trust indicators (secure badges, reviews)
    
    Technology Stack: Python FastAPI backend, React frontend, PostgreSQL database
    """
    
    print("="*80)
    print("Example 1: E-Commerce Platform Development")
    print("="*80)
    
    crew = WebsiteDevCrew(project_name="gadget_store")
    results = await crew.develop_website(requirements)
    project_dir = await crew.save_results(results)
    
    print(f"\n✅ E-commerce platform completed! Files at: {project_dir}")


# Example 2: Blog Platform
async def example_blog():
    """Create a blog platform"""
    
    requirements = """
    Create a Personal Tech Blog Platform:
    
    ## Core Features:
    1. Content Management:
       - Rich text editor for posts
       - Draft and publish workflow
       - Categories and tags
       - Featured images
       - Code syntax highlighting
    
    2. User Interaction:
       - Comments on posts
       - Like/reaction system
       - Social sharing buttons
       - Email subscription
    
    3. Organization:
       - Archive by date
       - Category pages
       - Tag pages
       - Search functionality
    
    4. Author Features:
       - Multiple authors support
       - Author profiles
       - Author statistics
    
    ## Technical Requirements:
    - Fast page loading
    - SEO optimized
    - RSS feed
    - Sitemap generation
    - Mobile responsive
    
    ## Design Requirements:
    - Reading-focused design
    - Good typography
    - Syntax highlighting for code
    - Clean and minimal
    
    Technology Stack: Django backend, Bootstrap frontend, PostgreSQL database
    """
    
    print("\n" + "="*80)
    print("Example 2: Blog Platform Development")
    print("="*80)
    
    crew = WebsiteDevCrew(project_name="tech_blog")
    results = await crew.develop_website(requirements)
    project_dir = await crew.save_results(results)
    
    print(f"\n✅ Blog platform completed! Files at: {project_dir}")


# Example 3: Portfolio Website
async def example_portfolio():
    """Create a portfolio website"""
    
    requirements = """
    Create a Professional Developer Portfolio:
    
    ## Sections:
    1. Home/Hero:
       - Animated introduction
       - Professional photo
       - Quick bio
       - Call-to-action
    
    2. About:
       - Detailed bio
       - Skills showcase
       - Timeline/experience
       - Education
    
    3. Projects:
       - Project showcase grid
       - Project details pages
       - Technologies used
       - Live demo and GitHub links
       - Screenshots/videos
    
    4. Blog:
       - Technical articles
       - Categories
       - Search
    
    5. Contact:
       - Contact form
       - Social media links
       - Resume download
    
    ## Technical Requirements:
    - Single-page application (SPA)
    - Smooth animations
    - Fast loading
    - Mobile responsive
    - Accessibility compliant
    
    ## Design Requirements:
    - Modern, professional design
    - Dark mode option
    - Smooth scrolling
    - Interactive elements
    - Portfolio-quality aesthetics
    
    Technology Stack: React with Next.js, Tailwind CSS, Serverless backend
    """
    
    print("\n" + "="*80)
    print("Example 3: Portfolio Website Development")
    print("="*80)
    
    crew = WebsiteDevCrew(project_name="developer_portfolio")
    results = await crew.develop_website(requirements)
    project_dir = await crew.save_results(results)
    
    print(f"\n✅ Portfolio website completed! Files at: {project_dir}")


# Example 4: Dashboard Application
async def example_dashboard():
    """Create an analytics dashboard"""
    
    requirements = """
    Create a Business Analytics Dashboard:
    
    ## Features:
    1. Data Visualization:
       - Line charts for trends
       - Bar charts for comparisons
       - Pie charts for distributions
       - KPI cards
       - Tables with sorting/filtering
    
    2. Real-time Updates:
       - WebSocket integration
       - Live data refresh
       - Notifications
    
    3. User Management:
       - Role-based access control
       - Team management
       - User permissions
    
    4. Reports:
       - Custom report builder
       - Export to PDF/Excel
       - Scheduled reports
       - Email delivery
    
    5. Data Sources:
       - Multiple data source integration
       - API connections
       - Database queries
       - CSV uploads
    
    ## Technical Requirements:
    - High performance
    - Responsive design
    - Real-time capabilities
    - Data security
    - Scalable architecture
    
    ## Design Requirements:
    - Professional dashboard UI
    - Clear data visualization
    - Easy navigation
    - Customizable layouts
    - Dark/light themes
    
    Technology Stack: FastAPI backend, React with Chart.js, PostgreSQL + Redis
    """
    
    print("\n" + "="*80)
    print("Example 4: Analytics Dashboard Development")
    print("="*80)
    
    crew = WebsiteDevCrew(project_name="business_dashboard")
    results = await crew.develop_website(requirements)
    project_dir = await crew.save_results(results)
    
    print(f"\n✅ Dashboard application completed! Files at: {project_dir}")


# Example 5: Minimal Custom Project
async def example_minimal():
    """Create a minimal landing page"""
    
    requirements = """
    Create a simple landing page for a SaaS product:
    
    ## Sections:
    - Hero with product description
    - Features (3-4 key features)
    - Pricing table
    - Contact form
    
    ## Technical Requirements:
    - Single page
    - Fast loading
    - Mobile responsive
    - Contact form with email notification
    
    ## Design:
    - Modern and clean
    - Professional colors
    - Clear call-to-action
    
    Technology Stack: Simple HTML/CSS/JavaScript, minimal backend
    """
    
    print("\n" + "="*80)
    print("Example 5: Minimal Landing Page Development")
    print("="*80)
    
    crew = WebsiteDevCrew(project_name="saas_landing")
    results = await crew.develop_website(requirements)
    project_dir = await crew.save_results(results)
    
    print(f"\n✅ Landing page completed! Files at: {project_dir}")


async def run_all_examples():
    """Run all examples sequentially"""
    
    print("\n" + "="*80)
    print("🚀 Running All Example Projects")
    print("="*80)
    print("\nThis will create 5 different websites using the multi-agent crew.")
    print("Each project demonstrates different use cases and features.")
    print("\n" + "="*80 + "\n")
    
    # Run examples one by one
    await example_ecommerce()
    await example_blog()
    await example_portfolio()
    await example_dashboard()
    await example_minimal()
    
    print("\n" + "="*80)
    print("🎉 All Example Projects Completed!")
    print("="*80)
    print("\nCheck the /mnt/user-data/outputs directory for all generated projects.")


async def run_single_example(example_name: str):
    """Run a single example by name"""
    
    examples = {
        "ecommerce": example_ecommerce,
        "blog": example_blog,
        "portfolio": example_portfolio,
        "dashboard": example_dashboard,
        "minimal": example_minimal
    }
    
    if example_name in examples:
        await examples[example_name]()
    else:
        print(f"Unknown example: {example_name}")
        print(f"Available examples: {', '.join(examples.keys())}")


def main():
    """Main entry point"""
    
    import sys
    
    if len(sys.argv) > 1:
        # Run specific example
        example_name = sys.argv[1].lower()
        asyncio.run(run_single_example(example_name))
    else:
        # Show menu
        print("\n" + "="*80)
        print("🤖 Website Development Crew - Examples")
        print("="*80)
        print("\nAvailable examples:")
        print("  1. ecommerce  - E-commerce platform with shopping cart")
        print("  2. blog       - Blog platform with CMS features")
        print("  3. portfolio  - Professional portfolio website")
        print("  4. dashboard  - Analytics dashboard application")
        print("  5. minimal    - Simple landing page")
        print("  6. all        - Run all examples")
        print("\nUsage:")
        print("  python examples.py <example_name>")
        print("  python examples.py ecommerce")
        print("  python examples.py all")
        print("="*80 + "\n")


if __name__ == "__main__":
    main()
