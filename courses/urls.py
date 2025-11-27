from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, EnrollAPIView, LessonProgressAPIView, CourseProgressAPIView

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')

urlpatterns = [
	path('', include(router.urls)),
	path('courses/<int:pk>/progress/', CourseProgressAPIView.as_view(), name='course-progress'),
	path('enroll/', EnrollAPIView.as_view(), name='enroll'),
	path('lesson/<int:lesson_id>/progress/', LessonProgressAPIView.as_view(), name='lesson-progress'),
]
