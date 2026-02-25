from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # Individual pet detail pages
    path("pets/golden-retriever/", views.golden_retriever, name="golden_retriever"),
    path("pets/german-shepherd/", views.german_shepherd, name="german_shepherd"),
    path("pets/bulldog/", views.bulldog, name="bulldog"),
    path("pets/poodle/", views.poodle, name="poodle"),
    path("pets/beagle/", views.beagle, name="beagle"),
    path("pets/husky/", views.husky, name="husky"),
]
