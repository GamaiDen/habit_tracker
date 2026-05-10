from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from habits.views import HabitViewSet, PublicHabitListView
from users.views import RegisterView, TelegramLinkView

schema_view = get_schema_view(
    openapi.Info(
        title="Habit Tracker API",
        default_version='v1',
        description="API для трекера полезных привычек\n\n"
                    "Дополнительные эндпоинты (не отображаются в Swagger):\n"
                    "- POST /api/telegram/ — привязка Telegram (chat_id)",
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

router = DefaultRouter()
router.register(r'habits', HabitViewSet, basename='habits')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/public/', PublicHabitListView.as_view(), name='public-habits'),
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/telegram/', TelegramLinkView.as_view(), name='telegram-link'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
