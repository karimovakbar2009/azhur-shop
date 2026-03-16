from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=100)


class Size(models.Model):
    name = models.CharField(max_length=10, verbose_name="Размер")

    def __str__(self):
        return self.name

class Content(models.Model):


    GENDER_CHOICES = [
        ('men', 'Мужское'),
        ('women', 'Женское'),
    ]


    title = models.CharField(max_length=150, verbose_name='Название контента')
    description = models.TextField(verbose_name='Описание контента')
    photo = models.ImageField(upload_to='images/',  verbose_name='Фото контента')
    category = models.ManyToManyField(Category, verbose_name='Категория контента')
    price = models.IntegerField(default = 0, verbose_name='цена')
    sizes = models.ManyToManyField(Size, blank=True, verbose_name="Доступные размеры")

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        default='men',
        verbose_name='Пол'
    )

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    photo = models.ImageField(upload_to='profiles/', verbose_name='Фото', null=True, blank=True)

    def __str__(self):
        return f'Профиль пользователя: {self.user.username}'

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'

    def get_photo(self):
        if self.photo:
            return self.photo.url
        else:
            return 'https://freeimage.host/content/images/users/HCTM0b/av_1753351400.jpg'
