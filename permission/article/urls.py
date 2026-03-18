from django.urls import path
from .views import edit_article, delete_article

urlpatterns = [
    path("edit/<int:pk>/", edit_article, name="edit_article"),
    path("delete/<int:pk>/", delete_article, name="delete_article"),
]
