# ساختار کامل پروژه

```
resume_project/
│
├── manage.py                          # ابزار مدیریت Django
├── requirements.txt                   # وابستگی‌های Python
├── README.md                          # راهنمای اصلی پروژه
├── CONVERSION_NOTES.md                # یادداشت‌های تبدیل
├── MEDIA_SETUP.md                     # راهنمای تنظیم media
├── PROJECT_STRUCTURE.md               # این فایل
├── setup.sh                           # اسکریپت راه‌اندازی خودکار
├── .gitignore                         # فایل‌های نادیده گرفته شده توسط Git
│
├── db.sqlite3                         # دیتابیس (بعد از migrate ایجاد می‌شود)
│
├── venv/                              # محیط مجازی Python (باید ایجاد شود)
│
├── media/                             # فایل‌های آپلود شده توسط کاربر
│   ├── avatars/                       # تصاویر پروفایل
│   ├── icons/                         # آیکون‌های خدمات
│   ├── testimonials/                  # تصاویر نظرات
│   ├── clients/                       # لوگوی مشتریان
│   ├── projects/                      # تصاویر پروژه‌ها
│   └── blog/                          # تصاویر بلاگ
│
├── resume_project/                    # پکیج اصلی Django
│   ├── __init__.py
│   ├── settings.py                    # تنظیمات پروژه
│   ├── urls.py                        # URL routing اصلی
│   ├── wsgi.py                        # WSGI configuration
│   └── asgi.py                        # ASGI configuration
│
└── resume_app/                        # اپلیکیشن اصلی
    ├── __init__.py
    ├── apps.py                        # تنظیمات اپلیکیشن
    ├── models.py                      # مدل‌های دیتابیس (10 مدل)
    ├── views.py                       # View ها (MVT)
    ├── urls.py                        # URL routing اپلیکیشن
    ├── admin.py                       # تنظیمات پنل ادمین
    │
    ├── migrations/                    # مایگریشن‌های دیتابیس
    │   └── __init__.py
    │
    ├── static/                        # فایل‌های استاتیک
    │   ├── css/
    │   │   └── theme.css              # استایل اصلی (حفظ شده)
    │   ├── js/
    │   │   └── app.js                 # JavaScript اصلی (حفظ شده)
    │   └── images/                    # تصاویر استاتیک
    │       ├── my-avatar.png
    │       ├── icon-design.svg
    │       ├── icon-dev.svg
    │       ├── icon-app.svg
    │       ├── icon-photo.svg
    │       ├── icon-quote.svg
    │       ├── logo.ico
    │       ├── avatar-*.png
    │       ├── blog-*.jpg
    │       ├── project-*.jpg/png
    │       └── logo-*-color.png
    │
    └── templates/                     # تمپلیت‌های Django
        └── resume_app/
            └── home.html              # تمپلیت اصلی (تبدیل شده از HTML)
```

## توضیحات پوشه‌ها

### resume_project/ (پکیج اصلی)
- **settings.py**: تمام تنظیمات پروژه شامل دیتابیس، زبان، منطقه زمانی، اپلیکیشن‌ها
- **urls.py**: مسیریابی اصلی که به اپلیکیشن‌ها وصل می‌شود
- **wsgi.py/asgi.py**: برای deploy کردن پروژه

### resume_app/ (اپلیکیشن)
- **models.py**: 10 مدل برای مدیریت داده‌ها
- **views.py**: لوجیک نمایش داده‌ها
- **admin.py**: تنظیمات پنل مدیریت
- **static/**: فایل‌های CSS, JS, Images (از پروژه قبلی)
- **templates/**: تمپلیت HTML با Django template language

## فایل‌های کلیدی

### models.py
شامل 10 مدل:
1. Profile - اطلاعات شخصی
2. Service - خدمات
3. Testimonial - نظرات
4. Client - مشتریان
5. Education - تحصیلات
6. Experience - تجربیات
7. Skill - مهارت‌ها
8. Project - پروژه‌ها
9. BlogPost - بلاگ
10. ContactMessage - پیام‌های تماس

### views.py
- تابع `home()`: دریافت تمام داده‌ها از دیتابیس و ارسال به تمپلیت
- مدیریت فرم تماس با POST request

### admin.py
- ثبت تمام مدل‌ها در پنل ادمین
- تنظیمات نمایش، فیلتر و ویرایش

### home.html
- تبدیل شده از HTML خالص به Django template
- استفاده از template tags و filters
- نمایش داده‌های دینامیک از دیتابیس

## الگوی MVT

این پروژه از الگوی MVT استفاده می‌کند:

- **Model** (models.py): ساختار داده‌ها و ارتباط با دیتابیس
- **View** (views.py): لوجیک برنامه و پردازش درخواست‌ها
- **Template** (home.html): نمایش داده‌ها به کاربر

## جریان داده

1. کاربر درخواست می‌فرستد → `urls.py`
2. URL به View مناسب هدایت می‌شود → `views.py`
3. View داده‌ها را از Models می‌گیرد → `models.py`
4. View داده‌ها را به Template می‌فرستد → `home.html`
5. Template HTML نهایی را render می‌کند
6. پاسخ به کاربر برگردانده می‌شود

## مزایای این ساختار

✅ جداسازی concerns (Model, View, Template)
✅ قابلیت مدیریت محتوا از پنل ادمین
✅ امنیت بالا (CSRF, SQL Injection prevention)
✅ قابلیت توسعه و مقیاس‌پذیری
✅ استفاده از ORM برای کار با دیتابیس
✅ سیستم template قدرتمند Django
✅ آماده برای deploy
