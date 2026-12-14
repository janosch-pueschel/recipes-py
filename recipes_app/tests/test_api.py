from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from recipes_app.models import Recipe


class RecipeAPITestCaseHappy(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user("testuser", password="testuser")

        token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION="Token " + token.key)

        self.recipe_example_data = {
            "title": "Recipe Title",
            "description": "Recipe description",
            "author": self.user.id,
        }

    def test_recipes_list(self):
        url = reverse("recipe-list")

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_recipe(self):
        url = reverse("recipe-list")

        response = self.client.post(url, self.recipe_example_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_recipe_retrieve(self):
        recipe = Recipe.objects.create(
            title=self.recipe_example_data["title"],
            description=self.recipe_example_data["description"],
            author_id=self.recipe_example_data["author"],
        )

        url = reverse("recipe-detail", kwargs={"pk": recipe.id})

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)


class RecipeAPITestCaseUnhappy(APITestCase):
    def setUp(self):
        user = User.objects.create_user("testuser", password="testuser")

        self.recipe_example_data = {
            "title": "Recipe Title",
            "description": "Recipe description",
            "author": user.id,
        }

    def test_recipes_list(self):
        url = reverse("recipe-list")

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_recipe(self):
        url = reverse("recipe-list")

        response = self.client.post(url, self.recipe_example_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
