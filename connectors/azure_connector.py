"""
Azure DevOps Integration
تكامل Azure DevOps - تشغيل Pipelines وإدارة المشاريع
"""

import os
from azure.devops.connection import Connection
from msrest.authentication import BasicAuthentication
from dotenv import load_dotenv

load_dotenv()


class AzureDevOpsConnector:
    def __init__(self):
        self.token = os.getenv("AZURE_DEVOPS_TOKEN")
        self.org = os.getenv("AZURE_ORG")
        self.project = os.getenv("AZURE_PROJECT")
        self.pipeline_id = os.getenv("AZURE_PIPELINE_ID")
        
        if not self.token or not self.org:
            raise ValueError("❌ Azure DevOps credentials مو موجودة في .env")
        
        self.org_url = f"https://dev.azure.com/{self.org}"
        credentials = BasicAuthentication('', self.token)
        self.connection = Connection(base_url=self.org_url, creds=credentials)
    
    def trigger_pipeline(self, pipeline_id=None, branch="main"):
        """تشغيل Pipeline"""
        try:
            pipeline_id = pipeline_id or self.pipeline_id
            
            if not pipeline_id:
                return {"error": "Pipeline ID مو محدد"}
            
            build_client = self.connection.clients.get_build_client()
            
            # إنشاء build جديد
            build = build_client.queue_build(
                build={
                    "definition": {"id": int(pipeline_id)},
                    "sourceBranch": f"refs/heads/{branch}"
                },
                project=self.project
            )
            
            return {
                "success": True,
                "build_id": build.id,
                "build_url": f"{self.org_url}/{self.project}/_build/results?buildId={build.id}",
                "message": f"✅ تم تشغيل Pipeline #{build.id}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"❌ فشل تشغيل Pipeline: {e}"
            }
    
    def get_build_status(self, build_id):
        """الحصول على حالة Build"""
        try:
            build_client = self.connection.clients.get_build_client()
            build = build_client.get_build(project=self.project, build_id=build_id)
            
            return {
                "success": True,
                "build_id": build.id,
                "status": build.status,
                "result": build.result,
                "url": f"{self.org_url}/{self.project}/_build/results?buildId={build.id}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_recent_builds(self, count=5):
        """الحصول على آخر Builds"""
        try:
            build_client = self.connection.clients.get_build_client()
            builds = build_client.get_builds(
                project=self.project,
                top=count
            )
            
            builds_list = [
                {
                    "id": build.id,
                    "status": build.status,
                    "result": build.result,
                    "definition": build.definition.name
                }
                for build in builds
            ]
            
            return {
                "success": True,
                "builds": builds_list
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
