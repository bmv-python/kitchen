from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views import generic

from kitchen.models import Cook, Dish, DishType


class DishTypeListView(LoginRequiredMixin, generic.ListView):
    model = DishType
    paginate_by = 2


class DishListView(LoginRequiredMixin, generic.ListView):
    model = Dish
    paginate_by = 2


class DishDetailView(LoginRequiredMixin, generic.DetailView):
    model = Dish
    queryset = Dish.objects.select_related("dish_type").prefetch_related(
        "cooks"
    )


class CookListView(LoginRequiredMixin, generic.ListView):
    model = Cook
    paginate_by = 2


class CookDetailView(LoginRequiredMixin, generic.DetailView):
    model = Cook
    queryset = Cook.objects.prefetch_related("dishes__dish_type")


@login_required
def index(request):
    context = {
        "num_cooks": Cook.objects.count(),
        "num_dishes": Dish.objects.count(),
        "num_dish_types": DishType.objects.count(),
    }
    return render(request, "kitchen/index.html", context=context)


