from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Course, Lesson, Enrollment, LessonProgress

class LessonSerializer(serializers.ModelSerializer):
	class Meta:
		model = Lesson
		fields = ['id', 'title', 'content', 'order']

class CourseSerializer(serializers.ModelSerializer):
	lessons = LessonSerializer(many=True, read_only=True)
	class Meta:
		model = Course
		fields = ['id', 'title', 'description', 'created_at', 'lessons']

class EnrollmentSerializer(serializers.ModelSerializer):
	class Meta:
		model = Enrollment
		fields = ['id', 'course', 'created_at']

class LessonProgressSerializer(serializers.ModelSerializer):
	class Meta:
		model = LessonProgress
		fields = ['id', 'lesson', 'completed']

class RegisterSerializer(serializers.ModelSerializer):
	password = serializers.CharField(write_only=True)
	class Meta:
		model = User
		fields = ['id', 'username', 'password', 'email']

	def create(self, validated_data):
		user = User.objects.create_user(
			username=validated_data['username'],
			email=validated_data.get('email'),
			password=validated_data['password']
		)
		return user
