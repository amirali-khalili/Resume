# یادداشت‌های تبدیل به Django

## خلاصه تغییرات

این پروژه از یک وب‌سایت ساده HTML/CSS/JS به یک اپلیکیشن کامل Django با الگوی MVT تبدیل شده است.

## تغییرات اصلی

### 1. ساختار پروژه
- **قبل**: فایل‌های HTML، CSS، JS مستقل
- **بعد**: ساختار استاندارد Django با تفکیک Model, View, Template

### 2. مدیریت داده‌ها
- **قبل**: داده‌های هاردکد شده در HTML
- **بعد**: مدل‌های Django با دیتابیس SQLite
  - 10 مدل برای بخش‌های مختلف
  - پنل ادمین کامل برای مدیریت محتوا
  - روابط بین جداول

### 3. فایل‌های استاتیک
- **قبل**: مسیرهای نسبی مستقیم (`./resources/css/theme.css`)
- **بعد**: استفاده از سیستم استاتیک Django (`{% static 'css/theme.css' %}`)
- تمام فایل‌های CSS، JS و تصاویر به `resume_app/static/` منتقل شدند

### 4. تمپلیت
- **قبل**: HTML خالص با داده‌های ثابت
- **بعد**: Django Template با:
  - Template tags (`{% load static %}`, `{% for %}`, `{% if %}`)
  - Template filters (`|default`, `|date`, `|linebreaks`)
  - Context variables از View
  - CSRF protection برای فرم‌ها

### 5. فرم تماس
- **قبل**: فرم بدون عملکرد backend
- **بعد**: 
  - ارسال POST به Django view
  - ذخیره در دیتابیس
  - نمایش پیام موفقیت
  - مدیریت از پنل ادمین

## مدل‌های ایجاد شده

1. **Profile** - اطلاعات شخصی و تماس
2. **Service** - خدمات ارائه شده
3. **Testimonial** - نظرات مشتریان
4. **Client** - لوگوی مشتریان
5. **Education** - سوابق تحصیلی
6. **Experience** - سوابق کاری
7. **Skill** - مهارت‌ها با درصد
8. **Project** - نمونه کارها با دسته‌بندی
9. **BlogPost** - پست‌های بلاگ
10. **ContactMessage** - پیام‌های دریافتی

## ویژگی‌های اضافه شده

### پنل مدیریت
- دسترسی کامل به تمام داده‌ها
- امکان ویرایش، حذف و اضافه کردن
- آپلود تصاویر
- مرتب‌سازی با فیلد order
- فیلترها و جستجو

### امنیت
- CSRF protection
- SQL injection prevention (Django ORM)
- XSS protection (Django template escaping)
- Secure password hashing

### قابلیت توسعه
- ساختار modular
- جداسازی concerns
- آماده برای اضافه کردن API
- قابلیت اضافه کردن authentication
- آماده برای deploy

## نکات مهم

### Static Files
در حالت توسعه، Django به صورت خودکار فایل‌های استاتیک را سرو می‌کند.
برای production باید:
```bash
python manage.py collectstatic
```

### Media Files
برای آپلود تصاویر، باید در `settings.py` تنظیمات زیر را اضافه کنید:
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

و در `urls.py` اصلی:
```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### داده‌های نمونه
برای نمایش بهتر، داده‌های نمونه در تمپلیت با `{% empty %}` اضافه شده‌اند.
بعد از اضافه کردن داده‌های واقعی از پنل ادمین، این داده‌ها نمایش داده نخواهند شد.

## مراحل بعدی (پیشنهادی)

1. اضافه کردن صفحات جزئیات برای پروژه‌ها و بلاگ
2. پیاده‌سازی سیستم کامنت
3. اضافه کردن REST API با Django REST Framework
4. پیاده‌سازی سیستم جستجو
5. اضافه کردن چند زبانه (i18n)
6. بهینه‌سازی برای SEO
7. اضافه کردن sitemap و RSS feed
8. پیاده‌سازی caching
9. اضافه کردن تست‌های واحد
10. آماده‌سازی برای deploy (Docker, Nginx, Gunicorn)

## فایل‌های اصلی

- `manage.py` - ابزار مدیریت Django
- `resume_project/settings.py` - تنظیمات پروژه
- `resume_project/urls.py` - URL routing اصلی
- `resume_app/models.py` - مدل‌های دیتابیس
- `resume_app/views.py` - لوجیک view
- `resume_app/admin.py` - تنظیمات پنل ادمین
- `resume_app/templates/resume_app/home.html` - تمپلیت اصلی
- `resume_app/static/` - فایل‌های CSS, JS, Images

## سازگاری

- Python 3.8+
- Django 4.2+
- تمام استایل‌ها و JavaScript اصلی حفظ شده‌اند
- طراحی RTL و فارسی بدون تغییر
- تمام انیمیشن‌ها و تعاملات کار می‌کنند
