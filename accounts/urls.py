"""
URL routing for accounts app.
"""

from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import UserViewSet

router = SimpleRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    path(
        'register/',
        UserViewSet.as_view({'post': 'create'}),
        name='register'
    ),
    path('', include(router.urls)),
]
