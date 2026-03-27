from django.urls import path

from foods.views import FoodCategoryListView

urlpatterns = [
    path("foods/", FoodCategoryListView.as_view(), name="foods-list"),
]
