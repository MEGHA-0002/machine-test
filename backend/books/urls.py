from django.urls import path
from .views import (
    BookCreateView,
    BookListView,
    BookDetailView,
    BookDeleteView
)

urlpatterns = [
    path("", BookListView.as_view()),          
    path("create/", BookCreateView.as_view()), 
    path("<str:id>/", BookDetailView.as_view()),
    path("delete/<str:id>/", BookDeleteView.as_view()),
]
