from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.views import RegisterView, ProfileView
from recommendations.views import RecommendationView
from rest_framework.routers import DefaultRouter
from jobs.views import JobViewSet

router = DefaultRouter()
router.register(r'jobs', JobViewSet, basename='job')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Auth Endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/register/', RegisterView.as_view(), name='register'),
    
    # Profile & Recommendations
    path('api/profile/', ProfileView.as_view(), name='profile'),
    path('api/recommendations/', RecommendationView.as_view(), name='recommendations'),
    
    # Jobs (Router handles /api/jobs/)
    path('api/', include(router.urls)),
]