"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from bookapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # path('admin/', admin.site.urls),
    path("user/register",views.UserRegisterView.as_view(),name="user_register"),
    path("",views.UserLoginView.as_view(),name="user_login"),
    path("forget/password",views.ForgetPasswordView.as_view(),name="user_forget_password"),
    path("user/home",views.HomeView.as_view(),name="home_view"),
    path("story/view/<int:id>",views.StoryDetailView.as_view(),name="story_view"),
    path("novel/view/<int:id>",views.NovelDetailView.as_view(),name="novel_view"),
    path("all/story",views.AllstoryView.as_view(),name="all_story"),
    path("all/novel",views.AllNovelView.as_view(),name="all_novel"),
    path("story/category/<str:story_category>",views.StoryCategory.as_view(),name="story_category"),
    path("novel/category/<str:novel_category>",views.NovelCategory.as_view(),name="novel_category"),
    path("create/story",views.CreateStory.as_view(),name="create_story"),
    path("create/novel",views.CreateNovel.as_view(),name="create_novel"),
    path("my/story",views.MyStory.as_view(),name="my_story"),
    path("crud/story/<int:id>",views.CrudMyStory.as_view(),name="crud_story"),
    path("crud/novel/<int:id>",views.CrudMyNovel.as_view(),name="crud_novel"),
    path("my/novel",views.MyNovel.as_view(),name="my_novel"),
    path("watch/later",views.WacthLaterView.as_view(),name="watch_later"),
    path("remove/watch/later/<int:id>",views.RemoveWatchLaterView.as_view(),name="remove_watch_later"),
    path("comment/story/<int:id>",views.StoryCommentView.as_view(),name="story_comment"),
    path("comment/novel/<int:id>",views.NovelCommentView.as_view(),name="novel_comment"),
    path("like/story/<int:id>",views.StoryLikesView.as_view(),name="story_likes"),
    path("like/novel/<int:id>",views.NovelLikesView.as_view(),name="novel_likes"),
    path("update/story/<int:id>",views.UpdateStory.as_view(),name="update_story"),
    path("update/novel/<int:id>",views.UpdateNovel.as_view(),name="update_novel"),
    path("delete/story/<int:id>",views.DeleteStory.as_view(),name="delete_story"),
    path("delete/novel/<int:id>",views.DeleteNovel.as_view(),name="delete_novel"),
    path("search/bar",views.SearchBarView.as_view(),name="search_bar"),
    path("user/logout",views.LogoutView.as_view(),name="user_logout"),
    path("admin/home",views.AdminHome.as_view(),name="admin_home"), 
    path("admin/story/update/<int:id>",views.AdminStoryUpdateView.as_view(),name="admin_story_update"), 
    path("admin/story/delete/<int:id>",views.AdminDeleteStoryView.as_view(),name="admin_story_delete"), 
    path("admin/story/create",views.AdminStoryCreateView.as_view(),name="admin_story_create"), 
    path("admin/novel/update/<int:id>",views.AdminNovelUpdateView.as_view(),name="admin_novel_update"), 
    path("admin/novel/delete/<int:id>",views.AdminDeleteNovelView.as_view(),name="admin_novel_delete"), 
    path("admin/novel/create",views.AdminNovelCreateView.as_view(),name="admin_novel_create"), 
     



]




if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
