from django.contrib import admin

from foods.models import Food, FoodCategory


@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ("name_ru", "order_id")


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ("name_ru", "category", "is_publish", "internal_code")
    list_filter = ("is_publish", "category")
