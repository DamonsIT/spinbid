from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


# -----------------------------
# AUCTION ITEM (FINAL + CLEAN)
# -----------------------------
class AuctionItem(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    current_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # TIMER SYSTEM
    timer_duration = models.IntegerField(default=30)  # seconds
    end_time = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    ends_at = models.DateTimeField(null=True, blank=True)  # optional legacy field
    image_url = models.URLField(blank=True, null=True)

    def time_left(self):
        if not self.end_time:
            return None
        diff = (self.end_time - timezone.now()).total_seconds()
        return max(0, int(diff))

    def __str__(self):
        return self.title


# -----------------------------
# BIDS
# -----------------------------
class Bid(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(AuctionItem, on_delete=models.CASCADE, related_name='bids')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} bid {self.amount} on {self.item.title}"


# -----------------------------
# WINNERS
# -----------------------------
class Winner(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(AuctionItem, on_delete=models.CASCADE)
    win_order = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} won {self.item.title}"


# -----------------------------
# CHAT MESSAGES
# -----------------------------
class ChatMessage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField(max_length=300)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.message[:20]}"


# -----------------------------
# GIVEAWAY SYSTEM
# -----------------------------
class Giveaway(models.Model):
    active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Active Giveaway" if self.active else "Inactive Giveaway"


class GiveawayEntry(models.Model):
    giveaway = models.ForeignKey(Giveaway, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('giveaway', 'user')

    def __str__(self):
        return f"{self.user.username} joined giveaway"


# -----------------------------
# TEAM WHEEL (SPORTS BREAKS)
# -----------------------------
class TeamWheel(models.Model):
    name = models.CharField(max_length=200, default="Team Randomizer")
    teams = models.TextField(help_text="Comma-separated list of teams")
    created_at = models.DateTimeField(auto_now_add=True)

    def team_list(self):
        return [t.strip() for t in self.teams.split(",") if t.strip()]

    def __str__(self):
        return self.name


# -----------------------------
# TEAM ASSIGNMENT
# -----------------------------
class TeamAssignment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    team = models.CharField(max_length=100)
    assigned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} → {self.team}"
