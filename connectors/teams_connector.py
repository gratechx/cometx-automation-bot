"""
Microsoft Teams Connector
موصل Microsoft Teams لإرسال الإشعارات
"""

import os
import pymsteams
from dotenv import load_dotenv

load_dotenv()


class TeamsConnector:
    def __init__(self):
        self.webhook_url = os.getenv("TEAMS_WEBHOOK_URL")
        
        if not self.webhook_url:
            print("⚠️ TEAMS_WEBHOOK_URL مو موجود في .env")
    
    def send_message(self, title, message, color="00FF00"):
        """إرسال رسالة لـ Teams"""
        try:
            if not self.webhook_url:
                return {"error": "Teams Webhook مو محدد"}
            
            teams_message = pymsteams.connectorcard(self.webhook_url)
            teams_message.title(title)
            teams_message.text(message)
            teams_message.color(color)
            
            teams_message.send()
            
            return {
                "success": True,
                "message": "✅ تم إرسال الإشعار لـ Teams"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"❌ فشل إرسال الإشعار: {e}"
            }
    
    def send_automation_complete(self, github_url=None, azure_url=None, deploy_status=None):
        """إرسال إشعار اكتمال الأتمتة"""
        message_parts = ["🤖 **اكتمال عملية الأتمتة**"]
        
        if github_url:
            message_parts.append(f"✅ GitHub Issue: {github_url}")
        
        if azure_url:
            message_parts.append(f"✅ Azure Pipeline: {azure_url}")
        
        if deploy_status:
            message_parts.append(f"✅ Deploy: {deploy_status}")
        
        message = "\n\n".join(message_parts)
        
        return self.send_message(
            title="CometX Automation Complete",
            message=message,
            color="0076D7"
        )
    
    def send_error_notification(self, error_message):
        """إرسال إشعار خطأ"""
        return self.send_message(
            title="⚠️ CometX Automation Error",
            message=f"حدث خطأ في عملية الأتمتة:\n\n{error_message}",
            color="FF0000"
        )
