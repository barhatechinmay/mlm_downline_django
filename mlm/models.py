from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.crypto import get_random_string
from decimal import Decimal

class User(AbstractUser):
    phone = models.CharField(max_length=20, blank=True)
    referral_code = models.CharField(max_length=12, blank=True, null=True)
    referrer = models.ForeignKey('self', null=True, blank=True, related_name='referrals', on_delete=models.SET_NULL)
    wallet_balance = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    rank = models.PositiveSmallIntegerField(default=1)  # 1,2,3 based on tier

    def save(self, *args, **kwargs):
        if not self.referral_code:
            self.referral_code = (get_random_string(8)).upper()
        super().save(*args, **kwargs)

class Commission(models.Model):
    to_user = models.ForeignKey(User, related_name='commissions', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    level = models.PositiveSmallIntegerField()  # 1..5
    created_at = models.DateTimeField(auto_now_add=True)
    note = models.TextField(blank=True)
