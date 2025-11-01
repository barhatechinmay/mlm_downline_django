MLM Django Project - Minimal implementation


Instructions to run locally:

1. Install Python 3.9+ and pip.
2. Create a virtualenv and activate it.
   python -m venv venv
   source venv/bin/activate   (on Windows use venv\Scripts\activate)
3. Install Django:
   pip install Django
4. From the project root run:
   python manage.py makemigrations mlm
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
5. Go to http://127.0.0.1:8000/register/ to register users.

Notes:
- Commission distribution: up to 5 uplines (25%,18%,12%,7%,3%).
- Use Django admin to view referral codes and commissions.
- Timezone set to Asia/Kolkata.
