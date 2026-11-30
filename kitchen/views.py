from django.shortcuts import render
from django.views import generic

from kitchen.models import Cook, Dish, DishType


class DishTypeListView(generic.ListView):
    model = DishType
    paginate_by = 2


class DishListView(generic.ListView):
    model = Dish
    paginate_by = 2


class DishDetailView(generic.DetailView):
    model = Dish
    queryset = Dish.objects.select_related("dish_type").prefetch_related(
        "cooks"
    )


class CookListView(generic.ListView):
    model = Cook
    paginate_by = 2


class CookDetailView(generic.DetailView):
    model = Cook
    queryset = Cook.objects.prefetch_related("dishes__dish_type")


def index(request):
    context = {
        "num_cooks": Cook.objects.count(),
        "num_dishes": Dish.objects.count(),
        "num_dish_types": DishType.objects.count(),
    }
    return render(request, "kitchen/index.html", context=context)


