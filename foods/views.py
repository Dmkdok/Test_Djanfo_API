from django.db.models import Prefetch
from rest_framework.generics import ListAPIView

from foods.models import Food, FoodCategory
from foods.serializers import FoodListSerializer


class FoodCategoryListView(ListAPIView):
    """Категории с опубликованными блюдами.

    В каждой категории только позиции с is_publish=True.
    """

    serializer_class = FoodListSerializer

    def get_queryset(self):
        published = Food.objects.filter(is_publish=True)
        published_with_add = published.prefetch_related(
            Prefetch(
                "additional",
                queryset=Food.objects.filter(is_publish=True).exclude(
                    internal_code__isnull=True
                ),
            )
        )
        return (
            FoodCategory.objects.filter(food__is_publish=True)
            .distinct()
            .order_by("order_id", "name_ru")
            .prefetch_related(Prefetch("food", queryset=published_with_add))
        )
