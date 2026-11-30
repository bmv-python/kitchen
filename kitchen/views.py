from django.shortcuts import render
from django.views import generic

from kitchen.models import Cook, Dish, DishType


class DishTypeListView(generic.ListView):
    model = DishType
    paginate_by = 2


class DishListView(generic.ListView):
    model = Dish
    paginate_by = 2


class CookListView(generic.ListView):
    model = Cook
    paginate_by = 2


def index(request):
    context = {
        "num_cooks": Cook.objects.count(),
        "num_dishes": Dish.objects.count(),
        "num_dish_types": DishType.objects.count(),
    }
    return render(request, "kitchen/index.html", context=context)
