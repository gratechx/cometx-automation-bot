# CometX Bot - Quick Start Guide

## 🚀 البداية السريعة

### 1. التثبيت
```powershell
cd C:\Users\admin\CometX-Automation-Bot
pip install -r requirements.txt
```

### 2. الإعدادات
انسخ `.env.example` إلى `.env` وحط التوكنات الخاصة فيك:

```powershell
copy .env.example .env
notepad .env
```

### 3. التشغيل

**تشغيل السيرفر:**
```powershell
python main.py
```

السيرفر بيشتغل على: http://localhost:8000

**اختبار الأتمتة:**
```powershell
python automation_engine.py
```

### 4. الاستخدام

**عن طريق API:**
```powershell
# إرسال رسالة
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d "{\"user_id\":\"test\",\"message\":\"Start automation\"}"

# تشغيل الأتمتة
curl -X POST http://localhost:8000/automation/trigger -H "Content-Type: application/json" -d "{\"user_id\":\"test\"}"

# عرض التاريخ
curl http://localhost:8000/automation/history/test
```

**عن طريق المتصفح:**
افتح: http://localhost:8000/docs

### 5. تحويل لـ EXE
```powershell
python build_exe.py
```

البرنامج بيكون في: `dist/CometX-Bot.exe`

---

## 📋 الأوامر المهمة

| الأمر | الوصف |
|------|------|
| `Start automation` | تشغيل الأتمتة الكاملة |
| `history` | عرض تاريخ المحادثات |
| `status` | حالة آخر أتمتة |

---

## 🔧 استكشاف الأخطاء

**مشكلة: Token غير صحيح**
- تأكد من التوكنات في ملف `.env`
- تأكد من صلاحيات التوكنات

**مشكلة: فشل الاتصال**
- تأكد من الإنترنت
- تأكد من URLs في `.env`

**مشكلة: قاعدة البيانات**
- احذف `cometx_memory.db` وشغل من جديد

---

## 📞 الدعم

واجهتك مشكلة؟ 
- شوف ملف README.md الأساسي
- افحص الـ logs
- جرب الاختبار: `python automation_engine.py`
