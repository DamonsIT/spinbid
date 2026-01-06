from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

from .models import AuctionItem, Bid, TeamAssignment


# -----------------------------
# AUCTION LIST
# -----------------------------
def auction_list(request):
    items = AuctionItem.objects.all().order_by('-created_at')
    return render(request, 'auctions/auction_list.html', {'items': items})


# -----------------------------
# AUCTION DETAIL
# -----------------------------
def auction_detail(request, item_id):
    item = get_object_or_404(AuctionItem, id=item_id)
    bids = item.bids.all().order_by('-timestamp')

    return render(request, 'auctions/auction_detail.html', {
        'item': item,
        'bids': bids
    })


# -----------------------------
# PLACE BID (Timed Bidding)
# -----------------------------
@login_required
def place_bid(request, item_id):
    item = get_object_or_404(AuctionItem, id=item_id)

    if request.method == "POST":
        amount = float(request.POST.get("amount", 0))

        # Reject bids after timer expires
        if item.end_time and timezone.now() > item.end_time:
            return redirect("auction_detail", item_id=item_id)

        # Accept bid
        if amount > float(item.current_price):
            Bid.objects.create(
                user=request.user,
                item=item,
                amount=amount
            )
            item.current_price = amount

            # Start timer if not running
            if not item.end_time:
                item.end_time = timezone.now() + timedelta(seconds=item.timer_duration)

            item.save()

    return redirect("auction_detail", item_id=item_id)


# -----------------------------
# SET TIMER (Host Only)
# -----------------------------
@staff_member_required
def set_timer(request, item_id):
    item = get_object_or_404(AuctionItem, id=item_id)

    if request.method == "POST":
        duration = int(request.POST.get("duration"))
        item.timer_duration = duration
        item.end_time = None  # reset timer
        item.save()

    return redirect("auction_detail", item_id=item_id)


# -----------------------------
# LIVE ROOM
# -----------------------------
@login_required
def live_room(request):
    return render(request, 'auctions/live_room.html')


# -----------------------------
# TEAM BOARD (Overlay)
# -----------------------------
@login_required
def team_board(request):
    assignments = TeamAssignment.objects.all().order_by('-assigned_at')
    return render(request, 'auctions/team_board.html', {'assignments': assignments})


# -----------------------------
# ASSIGN TEAM TO USER (Host Only)
# -----------------------------
@staff_member_required
def assign_team(request):
    if request.method == "POST":
        username = request.POST.get("username")
        team = request.POST.get("team")

        # Validate user exists
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            request.session['popup_message'] = f"User '{username}' not found!"
            return redirect('live_room')

        # Create assignment
        TeamAssignment.objects.create(user=user, team=team)

        # Popup message for live room
        request.session['popup_message'] = f"{username} gets {team}!"

        return redirect('live_room')

    return redirect('live_room')
