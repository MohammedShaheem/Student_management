from django.urls import path
from .views import Homeview,AddStudent,EditStudent,Deletestudent

urlpatterns = [
    path('',Homeview.as_view(),name="Home"),
    path('add/',AddStudent.as_view(),name="add"),
    path('edit/<int:id>',EditStudent.as_view(),name="edit"),
    path('delete/<int:id>',Deletestudent.as_view(),name ='delete')
]