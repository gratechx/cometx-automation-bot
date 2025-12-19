"""
Build Windows EXE
تحويل البوت لبرنامج Windows .exe
"""

import PyInstaller.__main__
import os

# إعدادات البناء
app_name = "CometX-Bot"
main_file = "main.py"
icon_file = None  # يمكنك إضافة أيقونة .ico

build_args = [
    main_file,
    f'--name={app_name}',
    '--onefile',  # ملف واحد
    '--windowed',  # بدون نافذة console (شيل هذا السطر إذا تبي console)
    '--clean',
    '--noconfirm',
    
    # إضافة الملفات المطلوبة
    '--add-data=.env.example;.',
    '--add-data=README.md;.',
    
    # إضافة المكتبات المخفية
    '--hidden-import=uvicorn',
    '--hidden-import=fastapi',
    '--hidden-import=sqlalchemy',
    '--hidden-import=github',
    '--hidden-import=azure.devops',
    '--hidden-import=pymsteams',
    '--hidden-import=httpx',
]

# إضافة أيقونة إذا موجودة
if icon_file and os.path.exists(icon_file):
    build_args.append(f'--icon={icon_file}')

print("🔨 بناء البرنامج...")
print("=" * 60)

PyInstaller.__main__.run(build_args)

print("=" * 60)
print(f"✅ تم البناء بنجاح!")
print(f"📁 البرنامج موجود في: dist/{app_name}.exe")
print("=" * 60)
print("\nملاحظات:")
print("1. لا تنسى تنسخ ملف .env بجانب البرنامج")
print("2. البرنامج يحتاج Python runtime")
print("3. تأكد من التوكنات قبل التوزيع")
