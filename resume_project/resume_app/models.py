from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام')
    title = models.CharField(max_length=100, verbose_name='عنوان شغلی')
    avatar = models.ImageField(upload_to='avatars/', verbose_name='تصویر پروفایل')
    email = models.EmailField(verbose_name='ایمیل')
    phone = models.CharField(max_length=20, verbose_name='تلفن')
    birthday = models.CharField(max_length=50, verbose_name='تاریخ تولد')
    location = models.CharField(max_length=100, verbose_name='آدرس')
    about_text = models.TextField(verbose_name='درباره من')
    facebook_url = models.URLField(blank=True, verbose_name='فیسبوک')
    twitter_url = models.URLField(blank=True, verbose_name='توییتر')
    instagram_url = models.URLField(blank=True, verbose_name='اینستاگرام')

    class Meta:
        verbose_name = 'پروفایل'
        verbose_name_plural = 'پروفایل‌ها'

    def __str__(self):
        return self.name


class Service(models.Model):
    title = models.CharField(max_length=100, verbose_name='عنوان')
    description = models.TextField(verbose_name='توضیحات')
    icon = models.ImageField(upload_to='icons/', verbose_name='آیکون')
    order = models.IntegerField(default=0, verbose_name='ترتیب')

    class Meta:
        verbose_name = 'خدمت'
        verbose_name_plural = 'خدمات'
        ordering = ['order']

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام')
    avatar = models.ImageField(upload_to='testimonials/', verbose_name='تصویر')
    text = models.TextField(verbose_name='متن')
    date = models.DateField(verbose_name='تاریخ')

    class Meta:
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات'
        ordering = ['-date']

    def __str__(self):
        return self.name


class Client(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام')
    logo = models.ImageField(upload_to='clients/', verbose_name='لوگو')
    order = models.IntegerField(default=0, verbose_name='ترتیب')

    class Meta:
        verbose_name = 'مشتری'
        verbose_name_plural = 'مشتریان'
        ordering = ['order']

    def __str__(self):
        return self.name


class Education(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان')
    institution = models.CharField(max_length=200, verbose_name='موسسه')
    start_date = models.CharField(max_length=50, verbose_name='تاریخ شروع')
    end_date = models.CharField(max_length=50, verbose_name='تاریخ پایان')
    description = models.TextField(verbose_name='توضیحات')
    order = models.IntegerField(default=0, verbose_name='ترتیب')

    class Meta:
        verbose_name = 'تحصیلات'
        verbose_name_plural = 'تحصیلات'
        ordering = ['order']

    def __str__(self):
        return self.title


class Experience(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان')
    company = models.CharField(max_length=200, verbose_name='شرکت')
    start_date = models.CharField(max_length=50, verbose_name='تاریخ شروع')
    end_date = models.CharField(max_length=50, verbose_name='تاریخ پایان')
    description = models.TextField(verbose_name='توضیحات')
    order = models.IntegerField(default=0, verbose_name='ترتیب')

    class Meta:
        verbose_name = 'تجربه کاری'
        verbose_name_plural = 'تجربیات کاری'
        ordering = ['order']

    def __str__(self):
        return self.title


class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام')
    percentage = models.IntegerField(verbose_name='درصد')
    order = models.IntegerField(default=0, verbose_name='ترتیب')

    class Meta:
        verbose_name = 'مهارت'
        verbose_name_plural = 'مهارت‌ها'
        ordering = ['order']

    def __str__(self):
        return self.name


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web design', 'طراحی وب'),
        ('applications', 'اپلیکیشن'),
        ('web development', 'توسعه وب'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='عنوان')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name='دسته‌بندی')
    image = models.ImageField(upload_to='projects/', verbose_name='تصویر')
    order = models.IntegerField(default=0, verbose_name='ترتیب')

    class Meta:
        verbose_name = 'پروژه'
        verbose_name_plural = 'پروژه‌ها'
        ordering = ['order']

    def __str__(self):
        return self.title


class BlogPost(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان')
    category = models.CharField(max_length=100, verbose_name='دسته‌بندی')
    image = models.ImageField(upload_to='blog/', verbose_name='تصویر')
    excerpt = models.TextField(verbose_name='خلاصه')
    date = models.DateField(verbose_name='تاریخ')
    order = models.IntegerField(default=0, verbose_name='ترتیب')

    class Meta:
        verbose_name = 'پست بلاگ'
        verbose_name_plural = 'پست‌های بلاگ'
        ordering = ['-date']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    fullname = models.CharField(max_length=200, verbose_name='نام و نام خانوادگی')
    email = models.EmailField(verbose_name='ایمیل')
    message = models.TextField(verbose_name='پیام')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ارسال')

    class Meta:
        verbose_name = 'پیام تماس'
        verbose_name_plural = 'پیام‌های تماس'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.fullname} - {self.created_at}'
