from django.db import models

class Finance(models.Model):
    paid_in = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    paid_out = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    profit = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Finance Summary (Profit: {self.profit} Ksh)"
