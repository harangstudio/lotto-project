from django.db import models
from django.contrib.auth.models import User

class LottoTicket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    numbers = models.CharField(max_length=20)  # 예: "1,5,12,23,34,45"
    is_auto = models.BooleanField(default=True)
    purchased_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.numbers}"

class DrawResult(models.Model):
    draw_date = models.DateField()
    winning_numbers = models.CharField(max_length=20)  # 예: "3,11,22,28,37,44"
    bonus_number = models.IntegerField()

    def __str__(self):
        return f"Draw on {self.draw_date}"
# Create your models here.
class DrawResult(models.Model):
    draw_date = models.DateField()
    numbers = models.CharField(max_length=20, null=True, blank=True)  # 예: "3,12,18,22,30,41"
    bonus_number = models.IntegerField()

    def __str__(self):
        return f"{self.draw_date} 추첨 결과"