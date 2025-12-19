# 🌐 تشغيل من Azure Cloud Shell

## الخطوات:

### 1️⃣ افتح Azure Cloud Shell
```
https://portal.azure.com
اضغط أيقونة >_ (Cloud Shell) فوق
اختر Bash أو PowerShell
```

### 2️⃣ نصّب Python packages
```bash
pip3 install --user requests pyjwt cryptography
```

### 3️⃣ انسخ السكربت
```bash
# انسخ محتوى create_github_app_manifest.py
# والصقه في ملف جديد:
cat > create_app.py << 'EOF'
# (الصق كود السكربت كامل هنا)
EOF
```

### 4️⃣ شغّل
```bash
python3 create_app.py
```

### 5️⃣ المشكلة!
❌ **Azure Cloud Shell ما يقدر يفتح متصفح تلقائياً!**

**الحل:**
1. انسخ الرابط من Output
2. افتحه في متصفحك يدوياً
3. اضغط Create
4. ارجع لـ Cloud Shell والصق الكود

---

## 💡 التوصية

**خلك في PowerShell المحلي!** 
- السكربت شغال
- المتصفح انفتح
- فقط كمّل العملية!

Azure Cloud Shell **ما يختلف شيء** - بس يعقّد الأمور 😅
