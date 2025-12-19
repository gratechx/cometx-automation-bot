"""
GitHub Integration
تكامل GitHub - إنشاء Issues والتحكم بالـ Repos
"""

import os
from github import Github, GithubException
from dotenv import load_dotenv

load_dotenv()


class GitHubConnector:
    def __init__(self):
        self.token = os.getenv("GITHUB_TOKEN")
        self.repo_name = os.getenv("GITHUB_REPO")
        
        if not self.token:
            raise ValueError("❌ GITHUB_TOKEN مو موجود في .env")
        
        self.github = Github(self.token)
        self.repo = None
        
        if self.repo_name:
            try:
                self.repo = self.github.get_repo(self.repo_name)
            except GithubException as e:
                print(f"⚠️ ما قدرنا نوصل للـ repo: {e}")
    
    def create_issue(self, title, body="", labels=None):
        """إنشاء Issue جديد في GitHub"""
        try:
            if not self.repo:
                return {"error": "Repo مو محدد"}
            
            issue = self.repo.create_issue(
                title=title,
                body=body,
                labels=labels or []
            )
            
            return {
                "success": True,
                "issue_number": issue.number,
                "issue_url": issue.html_url,
                "message": f"✅ تم إنشاء Issue #{issue.number}"
            }
        except GithubException as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"❌ فشل إنشاء Issue: {e}"
            }
    
    def get_issues(self, state="open"):
        """الحصول على قائمة Issues"""
        try:
            if not self.repo:
                return {"error": "Repo مو محدد"}
            
            issues = self.repo.get_issues(state=state)
            issues_list = [
                {
                    "number": issue.number,
                    "title": issue.title,
                    "state": issue.state,
                    "url": issue.html_url
                }
                for issue in issues[:10]  # أول 10 issues
            ]
            
            return {
                "success": True,
                "issues": issues_list,
                "count": len(issues_list)
            }
        except GithubException as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def close_issue(self, issue_number):
        """إغلاق Issue"""
        try:
            if not self.repo:
                return {"error": "Repo مو محدد"}
            
            issue = self.repo.get_issue(issue_number)
            issue.edit(state="closed")
            
            return {
                "success": True,
                "message": f"✅ تم إغلاق Issue #{issue_number}"
            }
        except GithubException as e:
            return {
                "success": False,
                "error": str(e)
            }
