from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Course, Lesson, Enrollment, LessonProgress
from .serializers import CourseSerializer, EnrollmentSerializer, LessonProgressSerializer, RegisterSerializer

# Create your views here.

class RegisterAPIView(APIView):
	permission_classes = [AllowAny]
	def post(self, request):
		serializer = RegisterSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		user = serializer.save()
		return Response({'id': user.id, 'username': user.username}, status=status.HTTP_201_CREATED)

class CourseViewSet(viewsets.ModelViewSet):
	queryset = Course.objects.all()
	serializer_class = CourseSerializer
	permission_classes = [IsAuthenticated]

class EnrollAPIView(APIView):
	permission_classes = [IsAuthenticated]
	def post(self, request):
		course_id = request.data.get('course')
		if not course_id:
			return Response({'detail': 'course field required'}, status=status.HTTP_400_BAD_REQUEST)
		course = get_object_or_404(Course, id=course_id)
		enroll, created = Enrollment.objects.get_or_create(user=request.user, course=course)
		serializer = EnrollmentSerializer(enroll)
		return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)

class LessonProgressAPIView(APIView):
	permission_classes = [IsAuthenticated]
	def patch(self, request, lesson_id):
		lesson = get_object_or_404(Lesson, id=lesson_id)
		progress, created = LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)
		progress.completed = True
		progress.save()
		serializer = LessonProgressSerializer(progress)
		return Response(serializer.data)

class CourseProgressAPIView(APIView):
	permission_classes = [IsAuthenticated]
	def get(self, request, pk):
		course = get_object_or_404(Course, id=pk)
		total = course.lessons.count()
		if total == 0:
			return Response({'total_lessons': 0, 'completed': 0, 'percent': 0})
		completed = LessonProgress.objects.filter(user=request.user, lesson__course=course, completed=True).count()
		percent = round((completed / total) * 100, 2)
		return Response({'total_lessons': total, 'completed': completed, 'percent': percent})
