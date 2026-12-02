from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from kitchen.models import Cook, Dish, DishType

PASSWORD = "Pass123_"


class KitchenTests(TestCase):
    def setUp(self):
        self.user = Cook.objects.create_user(
            username="tester", password=PASSWORD, years_of_experience=1
        )
        self.misha = Cook.objects.create_user(
            username="Misha",
            password=PASSWORD,
            first_name="Mykhailo",
            last_name="Oliynyk",
            years_of_experience=5,
        )
        Cook.objects.create_user(
            username="Tolik", password=PASSWORD, years_of_experience=3
        )

        self.pasta = DishType.objects.create(name="Pasta")
        self.dessert = DishType.objects.create(name="Dessert")

        self.puttanesca = Dish.objects.create(
            name="Puttanesca",
            description="Pasta with tomatoes, olives, anchovies",
            price=Decimal("9.50"),
            dish_type=self.pasta,
        )
        self.pavlova = Dish.objects.create(
            name="Palvola",
            description="Meringue cake with fresh fruits",
            price=Decimal("5.00"),
            dish_type=self.dessert,
        )
        self.puttanesca.cooks.add(self.misha)

        self.dish_type_list_url = reverse("kitchen:dish-type-list")
        self.dish_list_url = reverse("kitchen:dish-list")
        self.cook_list_url = reverse("kitchen:cook-list")

        self.client.force_login(self.user)

    def test_models_str(self):
        self.assertEqual(str(self.pasta), "Pasta")
        self.assertEqual(str(self.puttanesca), "Puttanesca")
        self.assertEqual(str(self.misha), "Misha (Mykhailo Oliynyk)")

    def test_cook_dishes_relation(self):
        self.assertIn(self.puttanesca, self.misha.dishes.all())
        self.assertNotIn(self.pavlova, self.misha.dishes.all())

    def test_pages_require_login(self):
        self.client.logout()
        urls = [
            reverse("kitchen:index"),
            self.dish_type_list_url,
            self.dish_list_url,
            self.cook_list_url,
            reverse("kitchen:dish-detail", args=[self.puttanesca.pk]),
        ]
        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)
                self.assertTrue(response.url.startswith(reverse("login")))

    def test_index_counters(self):
        response = self.client.get(reverse("kitchen:index"))

        self.assertEqual(response.context["num_cooks"], 3)
        self.assertEqual(response.context["num_dishes"], 2)
        self.assertEqual(response.context["num_dish_types"], 2)

    def test_dish_detail_shows_its_cooks(self):
        response = self.client.get(
            reverse("kitchen:dish-detail", args=[self.puttanesca.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Misha")

    def test_dish_type_search_by_name(self):
        response = self.client.get(self.dish_type_list_url, {"name": "pa"})

        self.assertEqual(list(response.context["dishtype_list"]), [self.pasta])

    def test_dish_search_by_name(self):
        response = self.client.get(self.dish_list_url, {"name": "put"})

        self.assertEqual(
            list(response.context["dish_list"]), [self.puttanesca]
        )

    def test_cook_search_by_username(self):
        response = self.client.get(self.cook_list_url, {"username": "mi"})

        self.assertEqual(list(response.context["cook_list"]), [self.misha])
