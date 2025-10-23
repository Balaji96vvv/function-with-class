from django.urls import path
from . import views
app_name= 'blog'

urlpattern=[
       path("", views.index, name="index"), #this path name is index
       path("post/<str:post_id>", views.detail, name="detail"), #post/<int:post_id) can change
       path("new_url ", views.new_url_view, name="new_page_url"),
       path("old_url", views.old_url_redirect, name="old_url")

]
