from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("articles/", include("article.urls")),
    path("admin/", admin.site.urls),

    # 🔥 SHUNI QO‘SH
    path("accounts/", include("django.contrib.auth.urls")),
]
