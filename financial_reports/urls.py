from django.urls import path
from . import views

app_name = 'financial_reports'

urlpatterns = [
    path('', views.FinancialReportView.as_view(), name='report'),
]