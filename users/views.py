from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import User
from .serializers import RegisterSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class TelegramLinkView(APIView):
    """Связывает Telegram аккаунт с пользователем."""
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        chat_id = request.data.get('chat_id')
        if chat_id:
            request.user.telegram_chat_id = chat_id
            request.user.save()
            return Response({"message": "Telegram привязан!"})
        return Response({"error": "chat_id обязателен"}, status=status.HTTP_400_BAD_REQUEST)
