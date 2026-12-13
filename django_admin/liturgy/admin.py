from django.contrib import admin
from admin_sortable2.admin import SortableAdminMixin, SortableInlineAdminMixin
from .models import Category, Prayer, Liturgy, LiturgyPrayerOrder

class PrayerInline(SortableInlineAdminMixin, admin.TabularInline):
    model = LiturgyPrayerOrder
    extra = 1

@admin.register(Liturgy)
class LiturgyAdmin(SortableAdminMixin, admin.ModelAdmin):
    inlines = [PrayerInline]

@admin.register(Prayer)
class PrayerAdmin(admin.ModelAdmin):
    list_display = ['title_ar', 'category', 'is_common']
    list_filter = ['category', 'is_common']

admin.site.register(Category)