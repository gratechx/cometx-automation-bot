"""
HTTP Connector
موصل HTTP لإرسال الطلبات لأي سيرفر
"""

import os
import httpx
from dotenv import load_dotenv

load_dotenv()


class HTTPConnector:
    def __init__(self):
        self.deploy_url = os.getenv("DEPLOY_URL", "https://ai.gratech.sa/deploy")
        self.api_key = os.getenv("DEPLOY_API_KEY", "")
    
    async def send_deploy_request(self, data=None):
        """إرسال طلب Deploy للسيرفر"""
        try:
            headers = {}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            
            headers["Content-Type"] = "application/json"
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    self.deploy_url,
                    json=data or {},
                    headers=headers,
                    timeout=30.0
                )
                
                return {
                    "success": response.status_code in [200, 201, 202],
                    "status_code": response.status_code,
                    "response": response.text,
                    "message": f"✅ تم إرسال الطلب - Status: {response.status_code}"
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"❌ فشل إرسال الطلب: {e}"
            }
    
    async def send_custom_request(self, url, method="POST", data=None, headers=None):
        """إرسال طلب HTTP مخصص"""
        try:
            async with httpx.AsyncClient() as client:
                if method.upper() == "GET":
                    response = await client.get(url, headers=headers, timeout=30.0)
                elif method.upper() == "POST":
                    response = await client.post(url, json=data, headers=headers, timeout=30.0)
                elif method.upper() == "PUT":
                    response = await client.put(url, json=data, headers=headers, timeout=30.0)
                elif method.upper() == "DELETE":
                    response = await client.delete(url, headers=headers, timeout=30.0)
                else:
                    return {"error": "Method غير مدعوم"}
                
                return {
                    "success": response.status_code < 400,
                    "status_code": response.status_code,
                    "response": response.text
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
