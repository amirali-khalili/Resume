# راهنمای سریع شروع کار

## روش 1: استفاده از اسکریپت خودکار (توصیه می‌شود)

```bash
cd resume_project
chmod +x setup.sh
./setup.sh
```

سپس:
```bash
python manage.py createsuperuser
python manage.py runserver
```

---

## روش 2: راه‌اندازی دستی

### گام 1: ایجاد محیط مجازی
```bash
cd resume_project
python3 -m venv venv
source venv/bin/activate  # لینوکس/مک
# یا
venv\Scripts\activate  # ویندوز
```

### گام 2: نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

### گام 3: اجرای مایگریشن‌ها
```bash
python manage.py makemigrations
python manage.py migrate
```

### گام 4: ایجاد سوپریوزر
```bash
python manage.py createsuperuser
```
اطلاعات خواسته شده را وارد کنید:
- نام کاربری
- ایمیل (اختیاری)
- رمز عبور

### گام 5: اجرای سرور
```bash
python manage.py runserver
```

---

## دسترسی به سایت

- **صفحه اصلی**: http://127.0.0.1:8000/
- **پنل مدیریت**: http://127.0.0.1:8000/admin/

---

## اولین قدم‌ها بعد از راه‌اندازی

### 1. ورود به پنل ادمین
- برو به: http://127.0.0.1:8000/admin/
- با نام کاربری و رمز عبور سوپریوزر وارد شو

### 2. اضافه کردن پروفایل
- در پنل ادمین، روی **Profiles** کلیک کن
- **Add Profile** را بزن
- اطلاعات شخصی خود را وارد کن:
  - نام
  - عنوان شغلی
  - ایمیل
  - تلفن
  - تاریخ تولد
  - آدرس
  - متن درباره من
  - لینک‌های شبکه‌های اجتماعی
- تصویر پروفایل را آپلود کن
- ذخیره کن

### 3. اضافه کردن خدمات
- روی **Services** کلیک کن
- برای هر خدمت:
  - عنوان
  - توضیحات
  - آیکون (تصویر)
  - ترتیب نمایش
- ذخیره کن

### 4. اضافه کردن مهارت‌ها
- روی **Skills** کلیک کن
- برای هر مهارت:
  - نام مهارت
  - درصد تسلط (0-100)
  - ترتیب نمایش

### 5. اضافه کردن پروژه‌ها
- روی **Projects** کلیک کن
- برای هر پروژه:
  - عنوان
  - دسته‌بندی (طراحی وب، اپلیکیشن، توسعه وب)
  - تصویر
  - ترتیب نمایش

### 6. مشاهده نتیجه
- برو به صفحه اصلی: http://127.0.0.1:8000/
- اطلاعات وارد شده را ببین!

---

## نکات مهم

### تصاویر
- تصاویر موجود در `static/images/` برای نمایش پیش‌فرض هستند
- تصاویر آپلود شده در `media/` ذخیره می‌شوند
- می‌توانید تصاویر موجود را به `media/` کپی کنید

### داده‌های نمونه
- اگر داده‌ای در دیتابیس نباشد، داده‌های نمونه نمایش داده می‌شوند
- بعد از اضافه کردن داده‌های واقعی، داده‌های نمونه پنهان می‌شوند

### فرم تماس
- پیام‌های ارسال شده در **Contact messages** در پنل ادمین قابل مشاهده هستند
- می‌توانید پیام‌ها را بخوانید و مدیریت کنید

---

## دستورات مفید

### اجرای سرور
```bash
python manage.py runserver
```

### اجرای سرور روی پورت دیگر
```bash
python manage.py runserver 8080
```

### ایجاد سوپریوزر جدید
```bash
python manage.py createsuperuser
```

### ایجاد مایگریشن بعد از تغییر مدل‌ها
```bash
python manage.py makemigrations
python manage.py migrate
```

### جمع‌آوری فایل‌های استاتیک (برای production)
```bash
python manage.py collectstatic
```

### باز کردن shell Django
```bash
python manage.py shell
```

---

## رفع مشکلات رایج

### خطای "No module named django"
```bash
pip install django
```

### خطای "No such table"
```bash
python manage.py migrate
```

### فراموشی رمز عبور ادمین
```bash
python manage.py changepassword username
```

### تصاویر نمایش داده نمی‌شوند
- مطمئن شوید `MEDIA_URL` و `MEDIA_ROOT` در `settings.py` تنظیم شده‌اند
- مطمئن شوید `urls.py` برای سرو کردن media files تنظیم شده

---

## مراحل بعدی

1. ✅ راه‌اندازی پروژه
2. ✅ ورود به پنل ادمین
3. ✅ اضافه کردن اطلاعات شخصی
4. ✅ اضافه کردن محتوا (خدمات، مهارت‌ها، پروژه‌ها)
5. 📝 سفارشی‌سازی استایل (اختیاری)
6. 📝 اضافه کردن ویژگی‌های جدید (اختیاری)
7. 🚀 Deploy کردن (Heroku, DigitalOcean, etc.)

---

## کمک و پشتیبانی

- مستندات Django: https://docs.djangoproject.com/
- فایل‌های راهنما در پروژه:
  - `README.md` - راهنمای کامل
  - `CONVERSION_NOTES.md` - جزئیات تبدیل
  - `PROJECT_STRUCTURE.md` - ساختار پروژه
  - `BEFORE_AFTER.md` - مقایسه قبل و بعد
  - `MEDIA_SETUP.md` - تنظیمات media

موفق باشید! 🎉
