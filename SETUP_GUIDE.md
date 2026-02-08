# 30 Days HLD Automation - Complete Setup Guide

This automation system will automatically:
1. Deploy your daily project to GitHub
2. Publish an article to Hashnode
3. Post an update to LinkedIn

All running daily at your specified time!

## Table of Contents
- [Prerequisites](#prerequisites)
- [Getting API Tokens](#getting-api-tokens)
- [Installation](#installation)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [Testing Locally](#testing-locally)
- [GitHub Actions Setup](#github-actions-setup)
- [Customization](#customization)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

- Python 3.8+
- Git installed and configured
- GitHub account
- Hashnode account
- LinkedIn account
- Basic command line knowledge

---

## Getting API Tokens

### 1. GitHub Personal Access Token (PAT)

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name: "30-Days-HLD-Automation"
4. Select scopes:
   - ✅ `repo` (Full control of private repositories)
   - ✅ `workflow` (Update GitHub Action workflows)
5. Click "Generate token"
6. **Copy and save the token immediately** (you won't see it again)

### 2. Hashnode API Token

1. Log in to Hashnode
2. Go to https://hashnode.com/settings/developer
3. Click "Generate New Token"
4. Give it a name: "30-Days-Automation"
5. Copy and save the token

### 3. Hashnode Publication ID

1. Go to your Hashnode blog dashboard
2. Click on your blog settings
3. Find the Publication ID in the URL or settings page
4. It looks like: `5f8c8b8c8b8c8b8c8b8c8b8c`

### 4. LinkedIn API Access

LinkedIn API access requires OAuth 2.0. Here's how to set it up:

#### Option A: Use LinkedIn API (Recommended for automation)

1. Go to https://www.linkedin.com/developers/
2. Create a new app
3. Fill in required details:
   - App name: "30 Days HLD Automation"
   - LinkedIn Page: Your personal page
   - Privacy policy URL: (use a placeholder or your blog URL)
4. In Products tab, request access to:
   - "Share on LinkedIn" product
   - "Sign In with LinkedIn" product
5. Wait for approval (usually 1-2 days)
6. Once approved, go to Auth tab and copy:
   - Client ID
   - Client Secret
7. Set Redirect URLs to: `http://localhost:8000/callback`

#### Option B: Manual OAuth Flow Script

I'll provide a helper script to get your access token:

```python
# Run this once to get your LinkedIn token
# See linkedin_auth.py in the automation folder
```

---

## Installation

### 1. Clone/Download the Automation Scripts

```bash
# Create project directory
mkdir 30-days-hld-automation
cd 30-days-hld-automation

# Copy all automation files here
```

### 2. Install Dependencies

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

---

## Configuration

### 1. Configure config.json

Edit `config.json` with your details:

```json
{
  "start_date": "2026-02-09",  // Tomorrow's date in YYYY-MM-DD
  "github": {
    "token": "ghp_your_actual_token_here",
    "username": "your-github-username"
  },
  "hashnode": {
    "token": "your-hashnode-token",
    "publication_id": "your-publication-id"
  },
  "linkedin": {
    "token": "your-linkedin-token"
  },
  "social_links": {
    "linkedin": "https://linkedin.com/in/your-profile",
    "twitter": "https://twitter.com/your-handle",
    "hashnode": "https://your-blog.hashnode.dev",
    "github": "https://github.com/your-username"
  }
}
```

### 2. Configure projects.json

The `projects.json` file contains metadata for all 30 projects. For each day, fill in:

```json
{
  "day_1": {
    "title": "Your Project Title",
    "repo_name": "project-repo-name",
    "local_path": "./projects/day-01-project-name",
    // ... other fields
  }
}
```

**Important fields to customize:**
- `local_path`: Where your actual project code is stored
- `intro`, `hld_explanation`, `implementation`: Your content
- `linkedin_summary`: Short description for LinkedIn
- `key_learnings`: Array of bullet points

### 3. Create .env File (for local testing)

```bash
# Create .env file
cat > .env << EOF
GITHUB_TOKEN=your_github_token
HASHNODE_TOKEN=your_hashnode_token
LINKEDIN_TOKEN=your_linkedin_token
EOF
```

**Important:** Add `.env` to `.gitignore` to avoid committing secrets!

---

## Project Structure

```
30-days-hld-automation/
├── automation/
│   ├── daily_automation.py      # Main automation script
│   ├── config.json              # Configuration file
│   ├── projects.json            # All 30 projects metadata
│   ├── requirements.txt         # Python dependencies
│   ├── test_local.sh           # Local testing script
│   ├── linkedin_auth.py        # LinkedIn OAuth helper
│   └── .env                    # Local secrets (gitignored)
├── projects/
│   ├── day-01-url-shortener/   # Day 1 project code
│   │   ├── app.py
│   │   ├── README.md
│   │   └── requirements.txt
│   ├── day-02-rate-limiter/    # Day 2 project code
│   └── ...                     # Days 3-30
├── .github/
│   └── workflows/
│       └── daily-automation.yml # GitHub Actions workflow
└── README.md
```

---

## Testing Locally

Before setting up automation, test manually:

### 1. Prepare Today's Project

```bash
# Make sure your project code is ready
cd projects/day-01-url-shortener/

# Test that it works
python app.py  # or npm start, etc.

# Ensure README.md exists
```

### 2. Run Test Script

```bash
cd ../automation/
chmod +x test_local.sh
./test_local.sh
```

This will:
- Check your configuration
- Calculate which day you're on
- Ask for confirmation
- Run the full automation pipeline

### 3. Verify Results

Check `automation_results.json` for:
- GitHub repository URL
- Hashnode article URL
- LinkedIn post ID

---

## GitHub Actions Setup

To run automatically every day:

### 1. Push to GitHub

```bash
# Create a new repository on GitHub (don't initialize with README)
# Then:

git init
git add .
git commit -m "Initial commit - 30 Days HLD Automation"
git branch -M main
git remote add origin https://github.com/your-username/30-days-hld.git
git push -u origin main
```

### 2. Add GitHub Secrets

Go to your repository → Settings → Secrets and variables → Actions

Add these secrets:
- `GH_PAT`: Your GitHub Personal Access Token
- `HASHNODE_TOKEN`: Your Hashnode API token
- `LINKEDIN_TOKEN`: Your LinkedIn access token
- `EMAIL_USERNAME`: (Optional) For failure notifications
- `EMAIL_PASSWORD`: (Optional) For failure notifications

### 3. Enable GitHub Actions

- Go to Actions tab in your repository
- Enable workflows
- The automation will run daily at 9 AM UTC (modify in `.github/workflows/daily-automation.yml`)

### 4. Modify Schedule (Optional)

Edit `.github/workflows/daily-automation.yml`:

```yaml
schedule:
  # Change to your preferred time (cron format)
  # Example: 1:00 PM IST = 7:30 AM UTC
  - cron: '30 7 * * *'
```

**Cron Helper:**
- `0 9 * * *` = 9:00 AM UTC daily
- `30 13 * * *` = 1:30 PM UTC daily
- Use [crontab.guru](https://crontab.guru/) to generate schedules

---

## Customization

### Customize Article Template

Edit `daily_automation.py` → `generate_hashnode_article()` method:

```python
def generate_hashnode_article(self, github_url):
    content = f"""
# Your custom header

{self.project_info['intro']}

## Your custom sections
...
    """
    return content
```

### Customize LinkedIn Post

Edit `generate_linkedin_post()` method:

```python
def generate_linkedin_post(self, github_url, hashnode_url):
    post = f"""
    Your custom LinkedIn format
    
    Use emojis: 🚀 💡 ⚡
    Add hashtags: #YourTags
    """
    return post
```

### Add More Projects Metadata

Edit `projects.json` and add entries for days 6-30:

```json
{
  "day_6": {
    "title": "API Gateway",
    // ... all required fields
  },
  // ... continue to day_30
}
```

---

## Troubleshooting

### Common Issues

#### 1. "GitHub API rate limit exceeded"

**Solution:** 
- Wait 1 hour for rate limit reset
- Use authenticated requests (check token is set correctly)
- GitHub Actions has higher limits than local runs

#### 2. "Hashnode publish failed"

**Possible causes:**
- Invalid publication ID
- Expired token
- Duplicate title (Hashnode doesn't allow same title twice)

**Solution:**
- Verify publication ID in Hashnode dashboard
- Regenerate token if expired
- Add date to title: `f"Day {self.current_day}: {title} - {date}"`

#### 3. "LinkedIn post failed with 401"

**Solution:**
- LinkedIn tokens expire after 60 days
- Re-run OAuth flow to get new token
- For production, implement token refresh logic

#### 4. "Project not found for day X"

**Solution:**
- Check `projects.json` has entry for `day_X`
- Verify `local_path` exists and has code
- Ensure `start_date` in config.json is correct

#### 5. Git push fails

**Solution:**
```bash
# Check if git repo is initialized
cd projects/day-01-url-shortener/
git status

# If not initialized:
git init
```

---

## Advanced Features

### 1. Add Analytics Tracking

Track views and engagement:

```python
# Add to automation results
'hashnode_views': get_hashnode_views(hashnode_url),
'linkedin_impressions': get_linkedin_stats(post_id)
```

### 2. Add Email Digest

Send weekly summary email:

```python
def send_weekly_digest(self):
    if self.current_day % 7 == 0:
        # Send email with week's projects
        pass
```

### 3. Cross-post to Dev.to

Add Dev.to publishing:

```python
def publish_to_devto(self, github_url):
    # Use Dev.to API
    # Similar to Hashnode publishing
    pass
```

### 4. Generate OG Images

Auto-generate social media preview images:

```python
from PIL import Image, ImageDraw, ImageFont

def generate_og_image(self, title, day):
    # Create custom OG image for each project
    pass
```

---

## Best Practices

1. **Test Locally First**: Always run `test_local.sh` before committing
2. **Backup Tokens**: Store tokens securely (password manager)
3. **Version Control**: Don't commit `.env` or tokens
4. **Monitor Results**: Check `automation_results.json` daily
5. **Handle Failures**: Review GitHub Actions logs if automation fails
6. **Engage on Posts**: Respond to comments on LinkedIn/Hashnode
7. **Track Progress**: Keep a spreadsheet of metrics (views, stars, engagement)

---

## Security Notes

⚠️ **Important Security Practices:**

1. **Never commit tokens to Git**
   ```bash
   # Add to .gitignore
   echo ".env" >> .gitignore
   echo "config.json" >> .gitignore  # If it contains tokens
   ```

2. **Use environment variables in production**
   ```python
   token = os.getenv('GITHUB_TOKEN') or config['github']['token']
   ```

3. **Rotate tokens regularly**
   - GitHub PAT: Every 90 days
   - Hashnode: Every 6 months
   - LinkedIn: Every 60 days (forced expiry)

4. **Use minimal permissions**
   - Only grant necessary scopes
   - GitHub: Only `repo` scope needed

---

## Getting Help

If you encounter issues:

1. Check GitHub Actions logs
2. Review `automation_results.json`
3. Test locally with verbose logging
4. Check API documentation:
   - [GitHub API Docs](https://docs.github.com/en/rest)
   - [Hashnode API Docs](https://apidocs.hashnode.com/)
   - [LinkedIn API Docs](https://docs.microsoft.com/en-us/linkedin/)

---

## License

MIT License - Feel free to modify and use for your own projects!

---

## Next Steps

1. ✅ Complete this setup guide
2. ✅ Test automation locally
3. ✅ Deploy to GitHub Actions
4. ✅ Build and complete all 30 projects
5. ✅ Share your journey and inspire others!

Good luck with your 30 Days of High-Level Design challenge! 🚀

---

**Pro Tip:** Create a private Discord/Slack channel to get daily notifications about your automation runs. This helps you stay on track and celebrate daily wins!
