"""
Canva Integration (Optional)
تكامل Canva للتصميم
"""

import os
import httpx
from dotenv import load_dotenv

load_dotenv()


class CanvaConnector:
    def __init__(self):
        self.api_key = os.getenv("CANVA_API_KEY")
        self.base_url = "https://api.canva.com/v1"
        
        if not self.api_key:
            print("⚠️ CANVA_API_KEY مو موجود - تكامل Canva معطل")
    
    async def create_design(self, design_type="Poster", title="New Design"):
        """إنشاء تصميم جديد"""
        try:
            if not self.api_key:
                return {"error": "Canva API Key مو موجود"}
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "design_type": design_type,
                "title": title
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/designs",
                    json=data,
                    headers=headers
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return {
                        "success": True,
                        "design_id": result.get("id"),
                        "design_url": result.get("url"),
                        "message": "✅ تم إنشاء التصميم"
                    }
                else:
                    return {
                        "success": False,
                        "error": response.text
                    }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def export_design(self, design_id, format="PNG"):
        """تصدير تصميم"""
        try:
            if not self.api_key:
                return {"error": "Canva API Key مو موجود"}
            
            headers = {
                "Authorization": f"Bearer {self.api_key}"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/designs/{design_id}/export",
                    json={"format": format},
                    headers=headers
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return {
                        "success": True,
                        "export_url": result.get("url"),
                        "message": "✅ تم تصدير التصميم"
                    }
                else:
                    return {
                        "success": False,
                        "error": response.text
                    }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
