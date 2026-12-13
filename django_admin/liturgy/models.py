from django.db import models
from admin_sortable2.models import SortableInlineAdminMixin

class Category(models.Model):
    name_ar = models.CharField(max_length=100)
    name_en = models.CharField(max_length=100)
    def __str__(self): return self.name_ar

class Prayer(models.Model):
    title_ar = models.CharField(max_length=200)
    text_ar = models.TextField()
    title_coptic = models.CharField(max_length=200, blank=True)
    text_coptic = models.TextField(blank=True)
    title_en = models.CharField(max_length=200, blank=True)
    text_en = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    is_common = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    def __str__(self): return self.title_ar

class Liturgy(models.Model):  # "Main Prayer" مع كثير صلوات
    title = models.CharField(max_length=200)
    occasion = models.CharField(max_length=100)  # عيد الميلاد، أسبوع الآلام...
    prayers = models.ManyToManyField(Prayer, through='LiturgyPrayerOrder')

    def __str__(self): return self.title

class LiturgyPrayerOrder(models.Model):
    liturgy = models.ForeignKey(Liturgy, on_delete=models.CASCADE)
    prayer = models.ForeignKey(Prayer, on_delete=models.CASCADE)
    order = models.PositiveIntegerField()

    class Meta:
        ordering = ['order']