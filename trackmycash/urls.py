
from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('add/',views.add_expense, name='add'),
    path('view/',views.expense_list, name='view'),
]
