from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import QuoteViewSet, RegisterView, RandomQuoteView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register('quotes', QuoteViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view()),
    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('random-quote/', RandomQuoteView.as_view()),
]
