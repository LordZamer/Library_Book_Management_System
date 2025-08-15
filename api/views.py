from django.shortcuts import render
from rest_framework import viewsets, generics
from rest_framework.views import APIView
from api.serializers import (BookSerializer, CategorySerializer, AuthorSerializer,
                             SingleBookSerializer, CreateBookSerializer, CreateBorrowRecordSerializer,
                             UpdateBorrowRecordSerializer, ListBorrowRecordSerializer,ListOverdueSerializer
                             )
from api.models import Book, Category, Author, BorrowRecord
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
# Create your views here.
class BooksViewSet(viewsets.ModelViewSet):
    serializer_class = BookSerializer
    queryset = Book.objects.exclude(available_copies=0)

    def retrieve(self, request, *args, **kwargs):
        self.serializer_class = SingleBookSerializer
        return super().retrieve(request, *args, **kwargs)
    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return CreateBookSerializer
        return super().get_serializer_class()

class CategoryListCreateView(generics.ListCreateAPIView):
    serializer_class = CategorySerializer
    queryset = Category.objects.all()


class AuthorListCreateView(generics.ListCreateAPIView):
    serializer_class = AuthorSerializer
    queryset = Author.objects.all()

class BorrowRecordCreateView(generics.CreateAPIView):
    serializer_class = CreateBorrowRecordSerializer
    queryset = BorrowRecord.objects.all()
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class BorrowRecordUpdateView(generics.UpdateAPIView):
    serializer_class = UpdateBorrowRecordSerializer
    queryset = BorrowRecord.objects.all()
    permission_classes = [IsAuthenticated]
    def perform_update(self, serializer):
        serializer.save(user=self.request.user)

class BorrowRecordListView(generics.ListAPIView):
    serializer_class = ListBorrowRecordSerializer
    queryset = BorrowRecord.objects.filter(is_returned=False)
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

class BorrowRecordListOverdueView(generics.ListAPIView):
    serializer_class = ListOverdueSerializer
    queryset = BorrowRecord.objects.filter(is_returned=False)
    permission_classes = [IsAdminUser]

class AnalyticsAPIView(APIView):
    def get(self, request):
        pass


