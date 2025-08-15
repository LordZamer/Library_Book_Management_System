from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views


urlpatterns = [
    path('category/',views.CategoryListCreateView.as_view()),
    path('author/',views.AuthorListCreateView.as_view()),
    path('borrow/', views.BorrowRecordCreateView.as_view()),
    path('return/<int:pk>', views.BorrowRecordUpdateView.as_view()),
    path('my-borrowed-books/', views.BorrowRecordListView.as_view()),
    path('overdue/', views.BorrowRecordListOverdueView.as_view())
]

router = DefaultRouter()
router.register('book', views.BooksViewSet)

urlpatterns += router.urls