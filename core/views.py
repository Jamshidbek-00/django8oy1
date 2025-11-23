from rest_framework import generics
from .serializers import RegisterSerializer, QuoteSerializer, RandomQuoteSerializer
from django.contrib.auth.models import User
from rest_framework.permissions import BasePermission, IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from .models import Quote, UserRandomQuote
from rest_framework.response import Response
from rest_framework.views import APIView
from datetime import date
import random






class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer



class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user
    
class QuoteViewSet(ModelViewSet):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class RandomQuoteView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = date.today()
        user = request.user

        try:
            record = UserRandomQuote.objects.get(user=user)

            if record.date == today:
                serializer = RandomQuoteSerializer(record.quote, many=False)
                return Response(serializer.data)
        except UserRandomQuote.DoesNotExist:
            record = None

        quotes = Quote.objects.all()
        random_quote = random.choice(quotes)

        if record:
            record.quote = random_quote
            record.date = today
            record.save()
        else:
            UserRandomQuote.objects.create(
                user=user,
                quote=random_quote,
                date=today
            )

        serializer = RandomQuoteSerializer(random_quote)
        return Response(serializer.data)





    

