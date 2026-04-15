from django.urls import path

from .views import CVDetailView, CVListCreateView, LoginView, RegisterView


urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("cv/", CVListCreateView.as_view(), name="cv-list-create"),
    path("cv/<int:pk>/", CVDetailView.as_view(), name="cv-detail"),
]
