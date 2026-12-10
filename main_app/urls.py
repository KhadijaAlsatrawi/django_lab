from django.urls import path
from . import views


urlpatterns = [
    path('', views.homepage),
    path('auth/sign-up/', views.SignUpView.as_view()),

    path('books/', views.book_list),
    path('books/<int:id>/', views.book_details),
    path('books/create/', views.create_book),
    path('books/<int:id>/update/', views.update_book),
    path('books/<int:id>/delete/', views.delete_book),

    path('genres/', views.GenreListView.as_view()),
    path('genres/<int:id>/', views.GenreDetailsView.as_view()),
    path('genres/create/', views.GenreCreateView.as_view()),
    path('genres/<int:id>/update/', views.GenreUpdateView.as_view()),
    path('genres/<int:id>/delete/', views.GenreDeleteView.as_view()),
]
