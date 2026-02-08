# 30 Days of High-Level Design - Complete Automation Package

## 📦 What's Included

This package contains everything you need to automate your 30-day system design journey:
- ✅ Daily GitHub repository creation
- ✅ Automatic Hashnode article publishing  
- ✅ LinkedIn post automation
- ✅ Complete project templates
- ✅ CI/CD with GitHub Actions

---

## 📁 File Structure

```
.
├── 30_days_hld_projects.md              # Original 30 projects blog post
│
├── automation/                           # Main automation system
│   ├── daily_automation.py              # Core automation script (500+ lines)
│   ├── config.json                      # Configuration template
│   ├── projects.json                    # Metadata for all 30 projects
│   ├── requirements.txt                 # Python dependencies
│   │
│   ├── IMPLEMENTATION_GUIDE.md          # Complete implementation guide
│   ├── SETUP_GUIDE.md                   # Detailed setup instructions (3000+ words)
│   ├── README.md                        # Quick start guide
│   │
│   ├── test_local.sh                    # Local testing script
│   ├── linkedin_auth.py                 # LinkedIn OAuth helper
│   │
│   └── .github/workflows/
│       └── daily-automation.yml         # GitHub Actions workflow
│
└── project-templates/                    # Example templates
    └── day-01-url-shortener-README.md   # Sample project README
```

---

## 🚀 Quick Start

### 1. Start Here
Read: **automation/README.md** (Quick start - 5 min read)

### 2. Detailed Setup
Read: **automation/SETUP_GUIDE.md** (Complete guide - 30 min read)

### 3. Implementation
Read: **automation/IMPLEMENTATION_GUIDE.md** (Step-by-step - 20 min read)

### 4. Test Locally
Run: `cd automation && ./test_local.sh`

### 5. Deploy
Follow GitHub Actions setup in SETUP_GUIDE.md

---

## 📋 Prerequisites Checklist

Before starting, you need:

- [ ] GitHub account + Personal Access Token
- [ ] Hashnode account + API Token  
- [ ] LinkedIn account + OAuth Token
- [ ] Python 3.8+
- [ ] Git installed
- [ ] 30 project ideas (use the blog post for inspiration!)

---

## 🎯 Core Files Explained

### 1. daily_automation.py
**Purpose**: Main automation script  
**What it does**:
- Calculates current day based on start date
- Creates GitHub repository
- Pushes code to GitHub
- Publishes article to Hashnode
- Posts update to LinkedIn
- Tracks all results

**Key Functions**:
- `create_github_repo()` - Creates new repo via API
- `publish_to_hashnode()` - Publishes formatted article
- `post_to_linkedin()` - Creates LinkedIn post
- `run()` - Orchestrates full pipeline

### 2. config.json
**Purpose**: Central configuration  
**Contains**:
- API tokens (GitHub, Hashnode, LinkedIn)
- Start date for 30-day challenge
- Social media links
- Publication settings

**Important**: Never commit this file with real tokens!

### 3. projects.json
**Purpose**: Metadata for all 30 projects  
**Contains for each day**:
- Project title and description
- Repository name
- Local code path
- Article content (intro, explanation, learnings)
- LinkedIn post content
- Tags and categories

**Note**: Currently has Days 1-5 filled. You need to complete Days 6-30.

### 4. .github/workflows/daily-automation.yml
**Purpose**: GitHub Actions CI/CD workflow  
**Runs**: Daily at 9 AM UTC (configurable)  
**Does**:
- Checks out code
- Sets up Python
- Runs daily_automation.py
- Commits results
- Sends failure notifications

### 5. linkedin_auth.py
**Purpose**: Get LinkedIn OAuth token  
**How**: Runs local server, opens browser, handles OAuth flow  
**Output**: Access token for LinkedIn API  
**Note**: Tokens expire after 60 days

---

## 🛠️ Setup Workflow

```
Step 1: Get API Tokens
    ↓
Step 2: Configure config.json
    ↓
Step 3: Fill projects.json (at least Day 1)
    ↓
Step 4: Test locally
    ↓
Step 5: Create GitHub repo
    ↓
Step 6: Add GitHub Secrets
    ↓
Step 7: Enable GitHub Actions
    ↓
Step 8: Start building projects!
```

**Time estimate**: 2-3 hours for complete setup

---

## 📖 Documentation Priority

Read in this order:

1. **README.md** ← Start here (5 min)
   Quick overview and installation

2. **SETUP_GUIDE.md** ← Essential reading (30 min)
   Complete step-by-step setup instructions
   How to get all API tokens
   Configuration guide

3. **IMPLEMENTATION_GUIDE.md** ← Before starting (20 min)
   Day-by-day workflow
   Troubleshooting guide
   Success metrics

4. **30_days_hld_projects.md** ← For project ideas
   All 30 project descriptions
   Architecture diagrams
   Implementation details

---

## ⚙️ How It Works

### Daily Flow

```
9:00 AM UTC - GitHub Actions triggers
    ↓
Calculate current day number
    ↓
Load project info from projects.json
    ↓
Check if project code exists locally
    ↓
Create GitHub repository via API
    ↓
Initialize git and push code
    ↓
Generate article from template
    ↓
Publish to Hashnode via GraphQL API
    ↓
Create LinkedIn post with article link
    ↓
Save all URLs to automation_results.json
    ↓
Commit results back to main repo
    ↓
Send notification (if configured)
```

### Your Daily Tasks

**Morning** (2-4 hours):
- Build today's project
- Write README.md
- Test functionality

**Before 9 AM UTC**:
- Commit code to `projects/day-XX-project/`
- Push to main repository

**After automation runs**:
- Verify GitHub repo created
- Check Hashnode article
- Engage with LinkedIn post

---

## 🎨 Customization Options

### Change Article Format
Edit `generate_hashnode_article()` in daily_automation.py

### Modify LinkedIn Posts
Edit `generate_linkedin_post()` in daily_automation.py

### Add More Platforms
Create new methods:
- `publish_to_devto()`
- `post_to_twitter()`
- `update_portfolio_site()`

### Custom Metrics
Add to automation_results.json:
- Stars/forks count
- Article view count
- Engagement metrics

---

## 🐛 Common Issues & Solutions

### "GitHub rate limit exceeded"
**Solution**: Use Personal Access Token, not public access

### "Hashnode duplicate title"
**Solution**: Add date to title in projects.json

### "LinkedIn token expired"
**Solution**: Re-run linkedin_auth.py to get fresh token

### "Project not found for day X"
**Solution**: Check local_path in projects.json matches actual folder

### "GitHub Actions failed"
**Solution**: Check logs in Actions tab, verify secrets are set

---

## 📊 Success Metrics

Track your progress:

- **Consistency**: Complete all 30 days
- **Engagement**: Average reactions per post
- **Growth**: Followers gained
- **Impact**: Total views across all content
- **Learning**: Concepts mastered

Goal: Not just to complete, but to build a strong portfolio and personal brand!

---

## 🎓 Learning Path

### Week 1: Foundation
Days 1-7: Core system design patterns
- URL shortener, rate limiter, load balancer, cache, pub/sub

### Week 2: Storage
Days 8-14: Data persistence and retrieval
- Key-value store, file storage, logging, scheduling

### Week 3: Real-time
Days 15-21: Communication systems
- WebSockets, notifications, webhooks, feeds

### Week 4: Advanced
Days 22-28: Distributed systems
- CDN, search, counters, recommendations

### Final Days
Days 29-30: Integration projects combining multiple concepts

---

## 🔐 Security Notes

**CRITICAL - READ THIS:**

1. **Never commit tokens**
   - Add config.json to .gitignore (if it has tokens)
   - Add .env to .gitignore
   - Use GitHub Secrets for CI/CD

2. **Use environment variables**
   ```python
   token = os.getenv('GITHUB_TOKEN') or config['github']['token']
   ```

3. **Rotate tokens regularly**
   - GitHub PAT: Every 90 days
   - Hashnode: Every 6 months  
   - LinkedIn: Every 60 days (forced)

4. **Minimal permissions**
   - GitHub: Only `repo` scope
   - Hashnode: Only write access
   - LinkedIn: Only `w_member_social`

---

## 🤝 Getting Help

### Resources
- SETUP_GUIDE.md - Detailed setup
- IMPLEMENTATION_GUIDE.md - Daily workflow
- GitHub Issues - Report problems
- API Documentation:
  - [GitHub API](https://docs.github.com/en/rest)
  - [Hashnode API](https://apidocs.hashnode.com/)
  - [LinkedIn API](https://docs.microsoft.com/en-us/linkedin/)

### Community
- Share your progress on Twitter with #30DaysOfHLD
- Join system design communities
- Connect with others doing the challenge

---

## ✨ What Makes This Special

This isn't just automation - it's a complete learning system:

✅ **Structured Learning**: 30 carefully planned projects  
✅ **Automated Publishing**: Focus on learning, not marketing  
✅ **Portfolio Building**: 30 GitHub repos + 30 articles  
✅ **Network Growth**: Daily LinkedIn engagement  
✅ **Interview Prep**: Covers common system design questions  

---

## 🎯 Your Next Steps

1. ✅ Read this INDEX.md (you're here!)
2. ⬜ Read automation/README.md  
3. ⬜ Read automation/SETUP_GUIDE.md
4. ⬜ Get all API tokens
5. ⬜ Configure files
6. ⬜ Test locally
7. ⬜ Deploy to GitHub
8. ⬜ Start Day 1!

---

## 📞 Support

If you get stuck:
1. Check SETUP_GUIDE.md troubleshooting section
2. Review automation logs
3. Test each component individually  
4. Verify all tokens are valid

---

## 🏆 Final Words

**This automation will save you ~60 hours** over 30 days.

Invest 3 hours in setup now.  
Save 2 hours every day for 30 days.  
Focus on what matters: **building amazing projects**.

**Ready? Let's automate your success! 🚀**

---

## 📝 Version Info

**Created**: February 2026  
**Last Updated**: February 8, 2026  
**Version**: 1.0.0  
**Compatibility**: Python 3.8+, GitHub Actions  

---

## 📄 License

MIT License - Free to use, modify, and share!

---

**Happy Building! 💪**

Questions? Start with README.md → SETUP_GUIDE.md → IMPLEMENTATION_GUIDE.md
