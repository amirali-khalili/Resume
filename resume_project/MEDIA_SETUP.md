# راهنمای تنظیم Media Files

برای اینکه آپلود تصاویر در پنل ادمین کار کند، باید تنظیمات زیر را انجام دهید:

## 1. تنظیمات settings.py

در انتهای فایل `resume_project/settings.py` این خطوط را اضافه کنید:

```python
# Media files (User uploaded files)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## 2. تنظیمات urls.py

در فایل `resume_project/urls.py` این تغییرات را اعمال کنید:

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('resume_app.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## 3. ایجاد پوشه media

```bash
mkdir -p media/{avatars,icons,testimonials,clients,projects,blog}
```

## نکته مهم

این تنظیمات فقط برای محیط توسعه (development) است.
در محیط production باید از وب سرور (مثل Nginx) برای سرو کردن فایل‌های media استفاده کنید.

## استفاده از تصاویر موجود

اگر می‌خواهید از تصاویر موجود در پوشه `static/images` استفاده کنید:

1. تصاویر را به پوشه‌های مناسب در `media` کپی کنید
2. از پنل ادمین، تصاویر را برای هر رکورد انتخاب کنید

یا می‌توانید تصاویر جدید آپلود کنید.
