from django.db import models
from django.conf import settings

class Course(models.Model):
	title = models.CharField(max_length=255)
	description = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.title

class Lesson(models.Model):
	course = models.ForeignKey(Course, related_name='lessons', on_delete=models.CASCADE)
	title = models.CharField(max_length=255)
	content = models.TextField(blank=True)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ['order']

	def __str__(self):
		return f"{self.course.title} - {self.title}"

class Enrollment(models.Model):
	user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='enrollments', on_delete=models.CASCADE)
	course = models.ForeignKey(Course, related_name='enrollments', on_delete=models.CASCADE)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		unique_together = ('user', 'course')

	def __str__(self):
		return f"{self.user} -> {self.course}"

class LessonProgress(models.Model):
	user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='lesson_progress', on_delete=models.CASCADE)
	lesson = models.ForeignKey(Lesson, related_name='progress', on_delete=models.CASCADE)
	completed = models.BooleanField(default=False)

	class Meta:
		unique_together = ('user', 'lesson')

	def __str__(self):
		return f"{self.user} - {self.lesson} ({self.completed})"
