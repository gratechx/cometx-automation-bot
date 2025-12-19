# CometX Automation Bot

بوت أتمتة متكامل مع ذاكرة دائمة واتصال بـ GitHub, Azure DevOps, Teams, Canva

## المميزات
- ✅ ذاكرة دائمة (يحفظ كل المحادثات)
- ✅ اتصال GitHub (إنشاء Issues، إدارة Repos)
- ✅ اتصال Azure DevOps (تشغيل Pipelines)
- ✅ إرسال طلبات HTTP
- ✅ إشعارات Microsoft Teams
- ✅ تكامل Canva API
- ✅ يمكن تحويله لـ Windows .exe

## التثبيت

```bash
pip install -r requirements.txt
```

## الإعداد

1. انسخ `.env.example` إلى `.env`
2. ضع التوكنات الخاصة فيك في `.env`
3. شغل البوت:

```bash
python main.py
```

## تحويله لـ Windows EXE

```bash
python build_exe.py
```
