from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    ROLE_CHOICES=[("super_admin","Super Admin"),("admin","Administrator"),("teacher","Teacher"),("student","Student")]
    role=models.CharField(max_length=20,choices=ROLE_CHOICES,default="student")
    phone=models.CharField(max_length=20,blank=True)
    def __str__(self): return f"{self.get_full_name() or self.username} ({self.role})"
