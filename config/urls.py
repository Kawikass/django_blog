"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.index, name="home"),
    path("about/", views.about, name="about"),
    path("posts/", views.post_list, name="post_list"),
    path("posts/<slug:post_slug>/", views.post_detail, name="post_detail"),
]
