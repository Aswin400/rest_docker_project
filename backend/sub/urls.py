from django.urls import path
from . import views

urlpatterns = [
    path('',views.testing),
    path('model/',views.testing_model),
    path('views/',views.model_serilizers),
    path('list/',views.generics_view.as_view()),
    path('create/',views.create_view.as_view()),
    path('<int:pk>/delete/',views.delete_view.as_view()),
    path('<int:pk>/update/',views.update_view.as_view()),
    path('<int:pk>/',views.get_view_.as_view()),

]