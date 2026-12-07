from django.db import models

# Create your models here.
class StudentData(models.Model):
	studentname=models.CharField(max_length=100,null=False)
	mobilenumber=models.CharField(max_length=10,null=False)
	emailid=models.CharField(max_length=10,null=False)
	password=models.CharField(max_length=100,null=False)
	education=models.CharField(max_length=100,null=False)
	registerddate=models.CharField(max_length=100,null=True,default="")
	registerdby=models.CharField(max_length=100,null=True,default="")
	softdelete=models.IntegerField(default=0)
	deletedon=models.CharField(max_length=100,null=True,default="")
	deletedby=models.CharField(max_length=100,null=True,default="")
	updateddate=models.CharField(max_length=100,null=True,default="")
	updatedby=models.CharField(max_length=100,null=True,default="")

class CourseData(models.Model):
	coursename=models.CharField(max_length=100,null=False)
	eligibility=models.CharField(max_length=10,null=False)
	scope=models.CharField(max_length=10,null=False)
	coursedetails=models.CharField(max_length=100,null=False)
	coursecompleted=models.CharField(max_length=100,null=False)
	registerddate=models.CharField(max_length=100,null=True,default="")
	registerdby=models.CharField(max_length=100,null=True,default="")
	softdelete=models.IntegerField(default=0)
	deletedon=models.CharField(max_length=100,null=True,default="")
	deletedby=models.CharField(max_length=100,null=True,default="")
	updateddate=models.CharField(max_length=100,null=True,default="")
	updatedby=models.CharField(max_length=100,null=True,default="")


class AdminData(models.Model):
	adminname=models.CharField(max_length=100,null=False)
	mobilenumber=models.CharField(max_length=10,null=False)
	emailid=models.CharField(max_length=10,null=False)
	password=models.CharField(max_length=100,null=False)
	registerddate=models.CharField(max_length=100,null=True,default="")
	registerdby=models.CharField(max_length=100,null=True,default="")
	softdelete=models.IntegerField(default=0)
	deletedon=models.CharField(max_length=100,null=True,default="")
	deletedby=models.CharField(max_length=100,null=True,default="")
	updateddate=models.CharField(max_length=100,null=True,default="")
	updatedby=models.CharField(max_length=100,null=True,default="")

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Test(models.Model):
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)

    # Responses for 12 questions
    q1 = models.IntegerField()
    q2 = models.IntegerField()
    q3 = models.IntegerField()
    q4 = models.IntegerField()
    q5 = models.IntegerField()
    q6 = models.IntegerField()
    q7 = models.IntegerField()
    q8 = models.IntegerField()
    q9 = models.IntegerField()
    q10 = models.IntegerField()
    q11 = models.IntegerField()
    q12 = models.IntegerField()

    # Calculated Scores for each type
    score_realistic = models.IntegerField(default=0)
    score_investigative = models.IntegerField(default=0)
    score_artistic = models.IntegerField(default=0)
    score_social = models.IntegerField(default=0)
    score_enterprising = models.IntegerField(default=0)
    score_conventional = models.IntegerField(default=0)

    # Top Interest Result
    top_interest_code = models.CharField(max_length=1, choices=[
        ('R', 'Realistic'),
        ('I', 'Investigative'),
        ('A', 'Artistic'),
        ('S', 'Social'),
        ('E', 'Enterprising'),
        ('C', 'Conventional'),
    ])
    top_interest_label = models.CharField(max_length=100)

    # Timestamp
    test_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.top_interest_label}"

    

