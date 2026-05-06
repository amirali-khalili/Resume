#!/bin/bash

echo "=== راه‌اندازی پروژه رزومه Django ==="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "ایجاد محیط مجازی..."
    python3 -m venv venv
fi

echo "فعال‌سازی محیط مجازی..."
source venv/bin/activate

echo "نصب وابستگی‌ها..."
pip install -r requirements.txt

echo "اجرای مایگریشن‌ها..."
python manage.py makemigrations
python manage.py migrate

echo ""
echo "=== راه‌اندازی کامل شد! ==="
echo ""
echo "برای ایجاد سوپریوزر دستور زیر را اجرا کنید:"
echo "  python manage.py createsuperuser"
echo ""
echo "برای اجرای سرور دستور زیر را اجرا کنید:"
echo "  python manage.py runserver"
echo ""
