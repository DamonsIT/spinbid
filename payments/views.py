import stripe
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from auctions.models import AuctionItem, Winner
from .models import Payment

stripe.api_key = settings.STRIPE_SECRET_KEY

@login_required
def start_payment(request, item_id):
    item = get_object_or_404(AuctionItem, id=item_id)

    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': item.title},
                'unit_amount': int(item.current_price * 100),
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url=request.build_absolute_uri('/payments/success/'),
        cancel_url=request.build_absolute_uri(f'/auctions/{item_id}/'),
    )

    return redirect(checkout_session.url)


def payment_success(request):
    # Get last payment by this user
    payment = Payment.objects.filter(user=request.user).order_by('-created_at').first()

    # Determine win order
    win_count = Winner.objects.count() + 1

    Winner.objects.create(
        user=request.user,
        item=payment.item,
        win_order=win_count
    )

    return render(request, 'payments/success.html')
