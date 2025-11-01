from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from decimal import Decimal
from .forms import RegistrationForm
from .models import User, Commission

COMMISSION_PERCENTS = [25,18,12,7,3]  # levels 1..5
TIER_RANK = {'1999':1,'2999':2,'5999':3}

def index(request):
    return redirect('register')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    username = form.cleaned_data['username']
                    raw_pw = form.cleaned_data['password']
                    user = form.save(commit=False)
                    user.set_password(raw_pw)
                    tier = form.cleaned_data['tier']
                    user.rank = TIER_RANK.get(tier,1)
                    ref_code = form.cleaned_data.get('referral_code')
                    if ref_code:
                        try:
                            ref = User.objects.get(referral_code=ref_code)
                            if ref == user:
                                form.add_error('referral_code', 'Cannot refer yourself')
                                raise ValueError('self-referral')
                            user.referrer = ref
                        except User.DoesNotExist:
                            user.referrer = None
                    user.save()
                    distribute_commission(user, Decimal(tier))
                    login(request, user)
                    return redirect('dashboard')
            except Exception:
                # fall through to show errors
                pass
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})

def distribute_commission(new_user, amount):
    upline = new_user.referrer
    level = 1
    while upline and level <=5:
        percent = COMMISSION_PERCENTS[level-1]
        comm_amount = (amount * Decimal(percent) / Decimal(100)).quantize(Decimal('0.01'))
        from django.db import transaction
        with transaction.atomic():
            upline.wallet_balance += comm_amount
            upline.save()
            Commission.objects.create(to_user=upline, amount=comm_amount, level=level, note=f'From {new_user.username} signup')
        upline = upline.referrer
        level += 1

@login_required
def dashboard(request):
    user = request.user
    total_referrals = user.referrals.count()
    commissions = user.commissions.order_by('-created_at')[:10]
    return render(request, 'dashboard.html', {'user':user,'total_referrals':total_referrals,'commissions':commissions})

def user_tree(request, username=None):
    if username:
        node = get_object_or_404(User, username=username)
    else:
        node = request.user if request.user.is_authenticated else None
    tree = build_tree(node) if node else {}
    return render(request, 'tree.html', {'node': node, 'tree': tree})

def build_tree(root_user, max_level=3):
    def get_children(user, level):
        if level>max_level or not user:
            return []
        res = []
        children = user.referrals.all()
        for c in children:
            res.append({'user':c, 'children': get_children(c, level+1)})
        return res
    return {'user': root_user, 'children': get_children(root_user,1)}
