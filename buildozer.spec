[app]

# اسم التطبيق
title = Quotex Signal

# اسم الباكيج (تقدّر تبدلو)
package.name = quotexsignal

# اسم الشركة/المؤلف (خليه عام)
package.domain = org.test

# الملف الرئيسي
source.dir = .
source.main = main.py

# النسخة
version = 1.0

# الأيقونة (تقدّر تزيدها فيما بعد)
icon.filename = %(source.dir)s/data/icon.png

# المكتبات اللي نحتاجها
requirements = python3,kivy

# لو عندك ملفات صوت
android.presplash = buy.wav
android.icon = sell.wav

# صلاحيات (لو تحتاج إنترنت زيدها)
android.permissions = INTERNET

# لغة Java
android.api = 33
android.minapi = 21
android.sdk = 33
android.ndk = 25b

orientation = portrait
fullscreen = 0
