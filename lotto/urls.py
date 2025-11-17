from django.urls import path
from . import views

urlpatterns = [
    path('buy/', views.buy_lotto, name='buy_lotto'),  # ✅ 통합 구매 뷰로 변경
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('check/', views.check_winnings, name='check_winnings'),
]
