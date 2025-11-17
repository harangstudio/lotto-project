import random
from django.shortcuts import render, redirect
from .models import LottoTicket, DrawResult
from django.contrib.auth.decorators import login_required

@login_required
def my_tickets(request):
    tickets = LottoTicket.objects.filter(user=request.user).order_by('-purchased_at')
    return render(request, 'lotto/my_tickets.html', {'tickets': tickets})

def generate_lotto_numbers():
    return sorted(random.sample(range(1, 46), 6))

# Create your views here.

@login_required
def check_winnings(request):
    latest_draw = DrawResult.objects.order_by('-draw_date').first()
    if not latest_draw:
        return render(request, 'lotto/no_draw.html')

    winning_numbers = set(map(int, latest_draw.numbers.split(',')))
    bonus = latest_draw.bonus_number

    tickets = LottoTicket.objects.filter(user=request.user)
    results = []

    for ticket in tickets:
        ticket_numbers = set(map(int, ticket.numbers.split(',')))
        match_count = len(winning_numbers & ticket_numbers)
        has_bonus = bonus in ticket_numbers

        if match_count == 6:
            rank = "1등"
        elif match_count == 5 and has_bonus:
            rank = "2등"
        elif match_count == 5:
            rank = "3등"
        elif match_count == 4:
            rank = "4등"
        elif match_count == 3:
            rank = "5등"
        else:
            rank = "꽝"

        results.append({
            'ticket': ticket,
            'rank': rank
        })

    return render(request, 'lotto/check_winnings.html', {'results': results, 'draw': latest_draw})

@login_required
def buy_lotto(request):
    if request.method == 'POST':
        mode = request.POST.get('mode')
        if mode == 'auto':
            numbers = sorted(random.sample(range(1, 46), 6))
            is_auto = True
        else:
            try:
                nums = [int(request.POST.get(f'num{i}')) for i in range(1, 7)]
                if len(set(nums)) != 6 or not all(1 <= n <= 45 for n in nums):
                    raise ValueError("중복 또는 범위 오류")
                numbers = sorted(nums)
                is_auto = False
            except:
                return render(request, 'lotto/buy.html', {'error': '수동 번호 입력이 잘못되었습니다.'})

        numbers_str = ",".join(map(str, numbers))
        LottoTicket.objects.create(user=request.user, numbers=numbers_str, is_auto=is_auto)
        return render(request, 'lotto/buy_result.html', {'numbers': numbers})

    return render(request, 'lotto/buy.html')