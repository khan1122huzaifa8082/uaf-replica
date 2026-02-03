from django.db import models
from django.contrib.auth.models import User

class StudentRegistration(models.Model):
    SEMESTER_CHOICES = [
        ('1', 'First'),
        ('2', 'Second'),
        ('3', 'Third'),
        ('4', 'Fourth'),
        ('5', 'Fifth'),
        ('6', 'Sixth'),
        ('7', 'Seventh'),
        ('8', 'Eighth'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    registration_number = models.CharField(max_length=50, unique=True)
    program = models.CharField(max_length=200)
    semester = models.CharField(max_length=1, choices=SEMESTER_CHOICES)
    gpa = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    enrollment_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Student Registration'
        verbose_name_plural = 'Student Registrations'
    
    def __str__(self):
        return f"{self.registration_number} - {self.user.get_full_name()}"


class EnrolledCourse(models.Model):
    GRADE_CHOICES = [
        ('A+', 'A+'),
        ('A', 'A'),
        ('B+', 'B+'),
        ('B', 'B'),
        ('C+', 'C+'),
        ('C', 'C'),
        ('D+', 'D+'),
        ('D', 'D'),
        ('F', 'F'),
        ('', 'Not Graded'),
    ]
    
    student = models.ForeignKey(StudentRegistration, on_delete=models.CASCADE, related_name='enrolled_courses')
    course_code = models.CharField(max_length=20)
    course_name = models.CharField(max_length=200)
    semester = models.CharField(max_length=20)
    credits = models.IntegerField(default=3)
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES, blank=True)
    enrollment_date = models.DateField(auto_now_add=True)
    
    class Meta:
        unique_together = ['student', 'course_code', 'semester']
    
    def __str__(self):
        return f"{self.student.registration_number} - {self.course_code}"


class Transcript(models.Model):
    student = models.OneToOneField(StudentRegistration, on_delete=models.CASCADE)
    cumulative_gpa = models.DecimalField(max_digits=3, decimal_places=2)
    total_credits = models.IntegerField(default=0)
    generated_date = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Transcript - {self.student.registration_number}"


class StudentPayment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue'),
        ('cancelled', 'Cancelled'),
    ]
    
    student = models.ForeignKey(StudentRegistration, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    description = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-due_date']
    
    def __str__(self):
        return f"{self.student.registration_number} - {self.description}"
