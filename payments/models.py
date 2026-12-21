from django.db import models
from core.models import TimeStampedModel
class PaymentMonth(TimeStampedModel):
    student=models.ForeignKey("students.StudentProfile",on_delete=models.CASCADE,related_name="payment_months")
    year=models.PositiveSmallIntegerField()
    month=models.PositiveSmallIntegerField()
    amount_due=models.DecimalField(max_digits=10,decimal_places=2)
    due_date=models.DateField()
    class Meta: constraints=[models.UniqueConstraint(fields=["student","year","month"],name="unique_student_month_payment")]
    @property
    def amount_paid(self): return self.payments.aggregate(total=models.Sum("amount"))["total"] or 0
    @property
    def balance(self): return self.amount_due-self.amount_paid
    @property
    def status(self):
        if self.balance<=0: return "paid"
        if self.amount_paid>0: return "partial"
        if self.due_date < __import__("datetime").date.today(): return "overdue"
        return "unpaid"
class Payment(TimeStampedModel):
    payment_month=models.ForeignKey(PaymentMonth,on_delete=models.CASCADE,related_name="payments")
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    method=models.CharField(max_length=30,default="cash")
    reference=models.CharField(max_length=100,blank=True)
    received_by=models.ForeignKey("accounts.User",on_delete=models.PROTECT)
    note=models.CharField(max_length=250,blank=True)
