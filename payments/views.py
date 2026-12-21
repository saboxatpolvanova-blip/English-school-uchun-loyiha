from rest_framework.viewsets import ModelViewSet
from accounts.permissions import AdminOnly
from .models import Payment
from .serializers import PaymentSerializer
class PaymentViewSet(ModelViewSet):
    queryset=Payment.objects.select_related("payment_month","received_by").all()
    serializer_class=PaymentSerializer
    permission_classes=[AdminOnly]
    filterset_fields=["payment_month","method"]
