from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JaggaViewSet, PathViewSet, kam_shob, banda_shob

router = DefaultRouter()
router.register(r'jaggas', JaggaViewSet)
router.register(r'paths', PathViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('kams/', kam_shob, name='kam_shob'),
    path('bandas/', banda_shob, name='banda_shob'),
]
