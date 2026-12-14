from rest_framework.routers import DefaultRouter

from recipes_app.api.views import RecipeViewSet

router = DefaultRouter()
router.register("recipes-list", RecipeViewSet)
urlpatterns = router.urls
