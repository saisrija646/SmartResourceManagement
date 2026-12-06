
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-resource/', views.add_resource, name='add_resource'),
    path('submit-idea/', views.submit_idea, name='submit_idea'),
    path('report-wastage/', views.report_wastage, name='report_wastage'),
]
