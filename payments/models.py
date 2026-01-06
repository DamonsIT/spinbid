from django.db import models
from django.contrib.auth.models import User
from auctions.models import AuctionItem

class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(AuctionItem, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    stripe_payment_intent = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def fee(self):
        return self.amount * 0.10

    def __str__(self):
        return f"Payment by {self.user.username} for {self.item.title}"
