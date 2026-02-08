"""
Daily Automation Script for 30 Days HLD Projects
Deploys to GitHub, publishes to Hashnode, and posts to LinkedIn
"""

import os
import json
import requests
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
import time

class DailyAutomation:
    def __init__(self, config_path='config.json'):
        """Initialize automation with configuration"""
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        self.github_token = os.getenv('GITHUB_TOKEN') or self.config['github']['token']
        self.hashnode_token = os.getenv('HASHNODE_TOKEN') or self.config['hashnode']['token']
        self.linkedin_token = os.getenv('LINKEDIN_TOKEN') or self.config['linkedin']['token']
        
        self.current_day = self.get_current_day()
        self.project_info = self.load_project_info()
        
    def get_current_day(self):
        """Calculate which day we're on based on start date"""
        start_date = datetime.strptime(self.config['start_date'], '%Y-%m-%d')
        today = datetime.now()
        day_number = (today - start_date).days + 1
        
        if day_number < 1 or day_number > 30:
            print(f"Not in active 30-day period. Day {day_number}")
            return None
        
        return day_number
    
    def load_project_info(self):
        """Load project information from JSON"""
        with open('projects.json', 'r') as f:
            projects = json.load(f)
        return projects.get(f'day_{self.current_day}', None)
    
    def create_github_repo(self):
        """Create GitHub repository for the project"""
        if not self.project_info:
            return None
            
        repo_name = self.project_info['repo_name']
        
        headers = {
            'Authorization': f'token {self.github_token}',
            'Accept': 'application/vnd.github.v3+json'
        }
        
        data = {
            'name': repo_name,
            'description': self.project_info['description'],
            'private': False,
            'auto_init': True
        }
        
        response = requests.post(
            'https://api.github.com/user/repos',
            headers=headers,
            json=data
        )
        
        if response.status_code == 201:
            print(f"✓ GitHub repo created: {repo_name}")
            return response.json()['html_url']
        else:
            print(f"✗ GitHub repo creation failed: {response.text}")
            return None
    
    def push_code_to_github(self, repo_url):
        """Initialize git and push code to GitHub"""
        if not self.project_info:
            return False
            
        project_dir = self.project_info['local_path']
        
        try:
            # Initialize git repository
            subprocess.run(['git', 'init'], cwd=project_dir, check=True)
            subprocess.run(['git', 'add', '.'], cwd=project_dir, check=True)
            subprocess.run(
                ['git', 'commit', '-m', f"Day {self.current_day}: {self.project_info['title']}"],
                cwd=project_dir,
                check=True
            )
            
            # Add remote and push
            repo_url_with_token = repo_url.replace('https://', f'https://{self.github_token}@')
            subprocess.run(
                ['git', 'remote', 'add', 'origin', repo_url_with_token],
                cwd=project_dir,
                check=True
            )
            subprocess.run(
                ['git', 'branch', '-M', 'main'],
                cwd=project_dir,
                check=True
            )
            subprocess.run(
                ['git', 'push', '-u', 'origin', 'main'],
                cwd=project_dir,
                check=True
            )
            
            print(f"✓ Code pushed to GitHub")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"✗ Git operation failed: {e}")
            return False
    
    def publish_to_hashnode(self, github_url):
        """Publish article to Hashnode"""
        if not self.project_info:
            return None
            
        # GraphQL query for Hashnode
        query = """
        mutation PublishPost($input: PublishPostInput!) {
            publishPost(input: $input) {
                post {
                    id
                    title
                    url
                }
            }
        }
        """
        
        # Generate article content
        article_content = self.generate_hashnode_article(github_url)
        
        variables = {
            "input": {
                "title": f"Day {self.current_day}: {self.project_info['title']} - 30 Days of HLD",
                "contentMarkdown": article_content,
                "tags": self.project_info.get('tags', []),
                "publicationId": self.config['hashnode']['publication_id'],
                "coverImageOptions": {
                    "coverImageURL": self.project_info.get('cover_image', '')
                }
            }
        }
        
        headers = {
            'Authorization': self.hashnode_token,
            'Content-Type': 'application/json'
        }
        
        response = requests.post(
            'https://gql.hashnode.com/',
            headers=headers,
            json={'query': query, 'variables': variables}
        )
        
        if response.status_code == 200:
            result = response.json()
            if 'data' in result and result['data']['publishPost']:
                article_url = result['data']['publishPost']['post']['url']
                print(f"✓ Hashnode article published: {article_url}")
                return article_url
            else:
                print(f"✗ Hashnode publish failed: {result}")
                return None
        else:
            print(f"✗ Hashnode API error: {response.text}")
            return None
    
    def generate_hashnode_article(self, github_url):
        """Generate article content for Hashnode"""
        content = f"""
# {self.project_info['title']}

## Introduction

Welcome to Day {self.current_day} of my **30 Days of High-Level Design** challenge! Today's project focuses on: **{self.project_info['concept']}**

{self.project_info['intro']}

## High-Level Design Concept

{self.project_info['hld_explanation']}

## Architecture Overview

```
{self.project_info['architecture_diagram']}
```

## Key Components

{self.project_info['key_components']}

## Implementation Highlights

{self.project_info['implementation']}

## Code Structure

The complete implementation is available on GitHub: [View Project]({github_url})

### Technologies Used
{self.format_technologies()}

## Challenges & Learnings

{self.project_info['challenges']}

## Scaling Considerations

{self.project_info['scaling']}

## What's Next?

Tomorrow, I'll be working on: **{self.get_next_project_title()}**

## Resources

{self.project_info['resources']}

---

**GitHub Repository:** {github_url}

**Series:** [30 Days of High-Level Design](your-series-link)

**Connect with me:** [LinkedIn](your-linkedin) | [Twitter](your-twitter)

#SystemDesign #HighLevelDesign #30DaysOfCode #{self.project_info['primary_tech']}
"""
        return content
    
    def format_technologies(self):
        """Format technologies as markdown list"""
        techs = self.project_info.get('technologies', [])
        return '\n'.join([f"- {tech}" for tech in techs])
    
    def get_next_project_title(self):
        """Get next day's project title"""
        if self.current_day >= 30:
            return "Completion and Reflection!"
        
        with open('projects.json', 'r') as f:
            projects = json.load(f)
        
        next_project = projects.get(f'day_{self.current_day + 1}', {})
        return next_project.get('title', 'Stay tuned!')
    
    def post_to_linkedin(self, github_url, hashnode_url):
        """Post update to LinkedIn"""
        if not self.project_info:
            return None
            
        # Get user ID first
        headers = {
            'Authorization': f'Bearer {self.linkedin_token}',
            'Content-Type': 'application/json'
        }
        
        # Get user URN
        user_response = requests.get(
            'https://api.linkedin.com/v2/userinfo',
            headers=headers
        )
        
        if user_response.status_code != 200:
            print(f"✗ LinkedIn user fetch failed: {user_response.text}")
            return None
        
        user_id = user_response.json()['sub']
        
        # Create post content
        post_text = self.generate_linkedin_post(github_url, hashnode_url)
        
        # Create UGC post
        post_data = {
            "author": f"urn:li:person:{user_id}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": post_text
                    },
                    "shareMediaCategory": "ARTICLE",
                    "media": [
                        {
                            "status": "READY",
                            "originalUrl": hashnode_url,
                            "title": {
                                "text": f"Day {self.current_day}: {self.project_info['title']}"
                            }
                        }
                    ]
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }
        
        response = requests.post(
            'https://api.linkedin.com/v2/ugcPosts',
            headers=headers,
            json=post_data
        )
        
        if response.status_code == 201:
            print(f"✓ LinkedIn post created")
            return response.json()['id']
        else:
            print(f"✗ LinkedIn post failed: {response.text}")
            return None
    
    def generate_linkedin_post(self, github_url, hashnode_url):
        """Generate LinkedIn post content"""
        post = f"""🚀 Day {self.current_day}/30: {self.project_info['title']}

I'm on a mission to master High-Level Design by building 30 real-world projects in 30 days!

Today's Focus: {self.project_info['concept']}

🎯 What I Built:
{self.project_info['linkedin_summary']}

💡 Key Learnings:
{chr(10).join([f'• {learning}' for learning in self.project_info['key_learnings']])}

🔗 Full Article: {hashnode_url}
💻 Source Code: {github_url}

Tomorrow: {self.get_next_project_title()}

#SystemDesign #SoftwareEngineering #100DaysOfCode #TechChallenge #{self.project_info['primary_tech']} #HighLevelDesign #Architecture

What system design concepts would you like to see next? Drop a comment! 👇
"""
        return post
    
    def run(self):
        """Execute the full automation pipeline"""
        if not self.current_day:
            print("Not in active 30-day period")
            return False
        
        if not self.project_info:
            print(f"No project info for day {self.current_day}")
            return False
        
        print(f"\n{'='*60}")
        print(f"Day {self.current_day} Automation Pipeline")
        print(f"Project: {self.project_info['title']}")
        print(f"{'='*60}\n")
        
        # Step 1: Create GitHub repo
        print("Step 1: Creating GitHub repository...")
        github_url = self.create_github_repo()
        if not github_url:
            return False
        
        # Step 2: Push code to GitHub
        print("\nStep 2: Pushing code to GitHub...")
        if not self.push_code_to_github(github_url):
            return False
        
        # Step 3: Publish to Hashnode
        print("\nStep 3: Publishing to Hashnode...")
        hashnode_url = self.publish_to_hashnode(github_url)
        if not hashnode_url:
            print("Warning: Hashnode publish failed, continuing...")
        
        # Step 4: Post to LinkedIn
        print("\nStep 4: Posting to LinkedIn...")
        linkedin_post = self.post_to_linkedin(github_url, hashnode_url)
        
        # Save results
        self.save_results(github_url, hashnode_url, linkedin_post)
        
        print(f"\n{'='*60}")
        print(f"✓ Day {self.current_day} automation completed successfully!")
        print(f"{'='*60}\n")
        
        return True
    
    def save_results(self, github_url, hashnode_url, linkedin_id):
        """Save automation results to tracking file"""
        result = {
            'day': self.current_day,
            'date': datetime.now().isoformat(),
            'project': self.project_info['title'],
            'github_url': github_url,
            'hashnode_url': hashnode_url,
            'linkedin_id': linkedin_id
        }
        
        # Load existing results
        results_file = 'automation_results.json'
        if os.path.exists(results_file):
            with open(results_file, 'r') as f:
                results = json.load(f)
        else:
            results = []
        
        results.append(result)
        
        with open(results_file, 'w') as f:
            json.dump(results, indent=2, fp=f)
        
        print(f"✓ Results saved to {results_file}")


if __name__ == '__main__':
    automation = DailyAutomation()
    automation.run()
