from django.db import models

# Create your models here.
class Settings(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название сайта")
    description = models.TextField(verbose_name="Описание сайта")
    logo = models.ImageField(upload_to='logos/')
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")
    address = models.TextField(verbose_name="Адрес")
    working_hours = models.CharField(max_length=255, verbose_name="Часы работы")
    facebook = models.URLField(verbose_name="Facebook")
    instagram = models.URLField(verbose_name="Instagram")
    twitter = models.URLField(verbose_name="Twitter")
    youtube = models.URLField(verbose_name="YouTube")
    pinterest = models.URLField(verbose_name="Pinterest")
    copyright = models.CharField(max_length=255, verbose_name="Авторские права")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "1) Настройки"
        verbose_name_plural = "1) Настройки"