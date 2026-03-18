from django.shortcuts import get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import Article


# Helper function (clean code)
def is_owner_or_admin(user, article):
    return user.is_staff or article.author == user


@login_required
def edit_article(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if not is_owner_or_admin(request.user, article):
        return HttpResponseForbidden("You cannot edit this article")

    return HttpResponse("You can edit this article")


@require_POST
@login_required
def delete_article(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if not is_owner_or_admin(request.user, article):
        return HttpResponseForbidden("You cannot delete this article")

    article.delete()
    return HttpResponse("Article deleted")
