"""
URL configuration for education_project project.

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
from education import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Home_Page_View,name='index'),
    path('index',views.Home_Page_View,name='index'),
    path('about',views.About_Page_View,name='about'),
    path('blog-home',views.Blog_home_Page_View,name='blog-home'),
    path('blog-single',views.Blog_single_Page_View,name='blog-single'),
    path('contact',views.Contact_Page_View,name='contact'),
    path('course-details',views.Course_details_Page_View,name='course-details'),
    path('courses',views.Courses_Page_View,name='courses'),
    path('elements',views.Elements_Page_View,name='elements'),
    path('event',views.Event_Page_View,name='event'),
    path('events',views.Events_Page_View,name='events'),
    path('gallery',views.Gallery_page_View,name='gallery')
]
