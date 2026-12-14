from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from recipes_app.models import Recipe
from recipes_app.api.serializers import RecipeSerializer


class RecipeViewSet(ModelViewSet):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
