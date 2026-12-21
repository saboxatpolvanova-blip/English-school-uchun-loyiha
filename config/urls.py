from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from dashboard.views import DashboardStatsView
from students.views import StudentViewSet
from groups_app.views import GroupViewSet
from attendance.views import AttendanceViewSet
from payments.views import PaymentViewSet
from homework.views import HomeworkViewSet
from teachers.views import TeacherViewSet
router=DefaultRouter()
router.register("students",StudentViewSet)
router.register("groups",GroupViewSet)
router.register("attendance",AttendanceViewSet)
router.register("payments",PaymentViewSet)
router.register("homework",HomeworkViewSet)
router.register("teachers",TeacherViewSet)
urlpatterns=[
 path("admin/",admin.site.urls),path("api/auth/login/",TokenObtainPairView.as_view()),
 path("api/auth/token/refresh/",TokenRefreshView.as_view()),path("api/auth/",include("accounts.urls")),
 path("api/",include(router.urls)),path("api/dashboard/stats/",DashboardStatsView.as_view()),
 path("api/schema/",SpectacularAPIView.as_view()),path("api/docs/",SpectacularSwaggerView.as_view(url_name="schema")),
 path("",include("core.urls")),
]
