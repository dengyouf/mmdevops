from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class UserProfile(AbstractUser):
    class Meta:
        db_table = 'auth_user'
        verbose_name = "自定义用户模型"

    phone = models.CharField(max_length=32, null=True, blank=True, verbose_name="电话号码")