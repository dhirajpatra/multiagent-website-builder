# Quick Start Guide
## AI Multi-Agent Website Development Crew

### What This Does
This system uses 8 specialized AI agents to develop complete websites from scratch. Each agent is an expert in their domain (requirements, architecture, design, coding, testing, deployment).

### 3 Ways to Use It

#### 1. 🎯 Interactive CLI (Easiest)
```bash
python interactive_cli.py
```
Follow the prompts to select project type, tech stack, and provide requirements.

#### 2. 🚀 Quick Demo
```bash
python demo.py
```
Runs a pre-configured task manager demo to see the system in action.

#### 3. 📝 Custom Script
```python
import asyncio
from website_dev_crew import WebsiteDevCrew

async def main():
    requirements = "Your project requirements here..."
    crew = WebsiteDevCrew(project_name="my_project")
    results = await crew.develop_website(requirements)
    await crew.save_results(results)

asyncio.run(main())
```

### What You Get

After running, check `/mnt/user-data/outputs/your_project_name/` for:

- ✅ **1_REQUIREMENTS.md** - Complete requirements analysis
- ✅ **2_ARCHITECTURE.md** - System architecture design
- ✅ **3_DATABASE.sql** - Database schema with SQL
- ✅ **4_UI_DESIGN.md** - UI/UX specifications
- ✅ **5_BACKEND.py** - Full backend code
- ✅ **6_FRONTEND.html** - Full frontend code
- ✅ **7_TESTING.md** - Testing strategy
- ✅ **8_DEPLOYMENT.md** - Deployment configuration
- ✅ **COMPLETE_PROJECT_REPORT.md** - Everything combined

### Example Requirements Format

```
Create a [PROJECT TYPE]:

Features:
1. Feature one
2. Feature two
3. Feature three

Technical Requirements:
- Technology preferences
- Performance needs
- Security requirements

Design Requirements:
- Style preferences
- User experience goals
```

### Tips for Best Results

1. **Be Specific**: Detailed requirements = better output
2. **Include Examples**: "Like Twitter but for..." helps agents understand
3. **Mention Constraints**: Budget, timeline, technical limitations
4. **Specify Users**: Who will use this and how?

### Project Templates Available

- **E-Commerce**: Online store with cart and payments
- **Blog Platform**: CMS with posts and comments
- **Portfolio**: Professional showcase website
- **Dashboard**: Analytics and data visualization
- **Custom**: Anything you can describe

### Tech Stacks Supported

- **Modern Python**: FastAPI + React + PostgreSQL
- **Django**: Django + Bootstrap + PostgreSQL
- **Node.js**: Express + Vue.js + MongoDB
- **JAMStack**: Next.js + Serverless + Supabase

### Troubleshooting

**"Can't install packages"**
→ The system uses only Python standard library, no installation needed

**"API errors"**
→ API calls are handled by the system automatically

**"Output is incomplete"**
→ Try being more specific in requirements or check generated files

**"Agent isn't understanding requirements"**
→ Rephrase requirements with more detail and examples

### Next Steps

1. Run the demo: `python demo.py`
2. Try interactive mode: `python interactive_cli.py`
3. See examples: `python examples.py`
4. Read full docs: Check `README.md` and `ARCHITECTURE.md`

### File Structure

```
website_dev_crew/
├── website_dev_crew.py    # Main multi-agent system
├── interactive_cli.py     # Interactive interface
├── config.py              # Configuration and templates
├── examples.py            # Example projects
├── demo.py                # Quick demo
├── README.md              # Full documentation
├── ARCHITECTURE.md        # Technical architecture
├── QUICKSTART.md          # This file
└── requirements.txt       # Dependencies (minimal)
```

### Support

For more information:
- Full README: `README.md`
- Architecture details: `ARCHITECTURE.md`
- Example projects: Run `python examples.py`

---

**Ready to build? Run `python interactive_cli.py` to get started! 🚀**
