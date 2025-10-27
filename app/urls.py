from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^blog/$', views.lista_posts, name='lista_posts'),

    re_path(
        r'^blog/post/(?P<ano>\d{4})/(?P<mes>\d{2})/(?P<slug>[-\w]+)/$',
        views.post,
        name='post'
    ),
]
