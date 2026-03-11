from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Phone(models.Model):
    # id создаётся автоматически
    
    name = models.CharField(
        max_length=50, 
        verbose_name="Название"
    )
    
    price = models.PositiveIntegerField(
        verbose_name="Цена"
    )
    
    image = models.ImageField(
        upload_to='phones/', 
        verbose_name="Изображение",
        blank=True,  # можно не загружать фото
        null=True    # в БД может быть NULL
    )
    
    release_date = models.DateField(
        verbose_name="Дата выхода"
    )
    
    lte_exists = models.BooleanField(
        verbose_name="Поддержка LTE"
    )
    
    slug = models.SlugField(
        max_length=255,
        unique=True,
        verbose_name="URL",
        db_index=True,  # для быстрого поиска по slug
        blank=True,     # разрешаем пустое значение при создании
        null=False      # в БД не может быть NULL
    )
    
    def save(self, *args, **kwargs):
        # Автоматически создаём slug из name, если он не указан
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name} ({self.price} руб.)"
    
    class Meta:
        verbose_name = "Телефон"
        verbose_name_plural = "Телефоны"
        ordering = ['-release_date']  # сортировка по дате (новые сверху)