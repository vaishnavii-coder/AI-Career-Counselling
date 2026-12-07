from django.shortcuts import render,redirect
from career.models import*
import json
from django.http import JsonResponse
import joblib
from django.contrib import messages
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa


def render_to_pdf(template_src, context_dict={}):
    template = get_template(template_src)
    html = template.render(context_dict)
    response = HttpResponse(content_type='application/pdf')
    pisa_status = pisa.CreatePDF(html, dest=response)
    return response if not pisa_status.err else HttpResponse('Error generating PDF')

def download_report(request):
    # Get career_interest from URL parameter
    career_interest = request.GET.get("career_interest", "Artistic")

    # Define recommended courses for each career type
    courses = {
        "Artistic": [
            {"name": "Graphic Design", "scope": "Media, UI/UX", "salary": "3–7 LPA"},
            {"name": "Fine Arts", "scope": "Galleries, Freelance", "salary": "2–6 LPA"},
        ],
        "Realistic": [
            {"name": "Mechanical Engineering", "scope": "Robotics, Manufacturing", "salary": "4–10 LPA"},
            {"name": "Automobile Technician", "scope": "R&D Labs, Workshops", "salary": "2–5 LPA"},
        ],
        "Investigative": [
            {"name": "Data Science", "scope": "Analytics, AI/ML", "salary": "6–20 LPA"},
            {"name": "B.Sc Physics", "scope": "Research, ISRO", "salary": "4–12 LPA"},
        ],
        "Social": [
            {"name": "Psychology", "scope": "Clinical, Counseling", "salary": "3–8 LPA"},
            {"name": "Teaching (B.Ed)", "scope": "Schools, Colleges", "salary": "2.5–6 LPA"},
        ],
        "Enterprising": [
            {"name": "BBA / MBA", "scope": "Management, Strategy", "salary": "4–20 LPA"},
            {"name": "Entrepreneurship", "scope": "Startups", "salary": "Variable"},
        ],
        "Conventional": [
            {"name": "B.Com / M.Com", "scope": "Banking, Finance", "salary": "3–10 LPA"},
            {"name": "Data Entry / MIS", "scope": "Operations", "salary": "2–5 LPA"},
        ]
    }

    context = {
        'career_interest': career_interest,
        'course_list': courses.get(career_interest, [])
    }

    return render_to_pdf('career_pdf_template.html', context)

def career_pdf_template(request):
	msg=""
	return render(request,"career_pdf_template.html",{"msg":msg})


# Create your views here.
def home(request):
	msg=""
	return render(request,"home.html",{"msg":msg})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        ContactUs.objects.create(name=name, email=email, subject=subject, message=message)
        messages.success(request, "Thank you! Your message has been sent.")
        return redirect("contact")  # replace with your contact page URL name
    return render(request, "contact.html")

def contactmessage(request):
    if request.method == 'POST' and 'btndelete' in request.POST:
        cid = request.POST.get("cid")
        Contact.objects.filter(id=cid).delete()
        messages.success(request, "Message deleted successfully.")
        return redirect('contactmessage')

    contactdata = Contact.objects.all().order_by('-created_at')
    return render(request, 'contactmessage.html', {"contactdata": contactdata})



def studentregistration(request):
	msg=""
	if request.method=="POST":
		sd=StudentData()
		sd.studentname=request.POST["studentname"]
		sd.mobilenumber=request.POST["mobilenumber"]
		sd.emailid=request.POST["emailid"]
		sd.education=request.POST["education"]
		sd.password=request.POST["password"]
		sd.save()
		msg="Registered Successfully"
	return render(request,"studentregistration.html",{"msg":msg})

def studentlogin(request):
	msg=""
	if request.method=="POST":
		mobilenumber=request.POST["mobilenumber"]
		password=request.POST["password"]
		if StudentData.objects.filter(mobilenumber=mobilenumber,password=password,softdelete=0).exists():
			return redirect("studenthome")
		else:
			msg="Invalid login details"
	return render(request,"studentlogin.html",{"msg":msg})
	

def studentsearch(request):
	msg=""
	studentdata=""
	if request.method=="POST":
		if request.POST.get("btndelete","")=="X":
			if StudentData.objects.filter(id=request.POST["sid"]).exists():
				StudentData.objects.filter(id=request.POST["sid"]).delete()
				msg="Record Deleted"
		else:
			if StudentData.objects.filter(studentname__icontains=request.POST["studentname"]).exists():
				studentdata=StudentData.objects.filter(studentname__icontains=request.POST["studentname"])
				print(studentdata)
			else:
				msg="Record Not Found"
	return render(request,"studentsearch.html",{"msg":msg,"studentdata":studentdata})


def studentdisplay(request):
	msg=""
	studentdata=StudentData.objects.all()
	return render(request,"studentdisplay.html",{"msg":msg,"studentdata":studentdata})


def coursemaster(request):
	msg=""
	if request.method=="POST":
		cd=CourseData()
		cd.coursename=request.POST["coursename"]
		cd.eligibility=request.POST["eligibility"]
		cd.scope=request.POST["scope"]
		cd.coursedetails=request.POST["coursedetails"]
		cd.save()
		msg="Registered Successfully"
	return render(request,"coursemaster.html",{"msg":msg})

def coursemastersearch(request):
	msg=""
	coursedata=""
	if request.method=="POST":
		if request.POST.get("btndelete","")=="X":
			if CourseData.objects.filter(id=request.POST["sid"]).exists():
				CourseData.objects.filter(id=request.POST["sid"]).delete()
				msg="Record Deleted"
		else:
			if CourseData.objects.filter(coursename__icontains=request.POST["coursename"]).exists():
				coursedata=CourseData.objects.filter(coursename__icontains=request.POST["coursename"])
				print(coursedata)
			else:
				msg="Record Not Found"
	return render(request,"coursemastersearch.html",{"msg":msg,"coursedata":coursedata})


def coursesearch(request):
	msg=""
	coursedata=""
	if request.method=="POST":
		if request.POST.get("btndelete","")=="X":
			if CourseData.objects.filter(id=request.POST["sid"]).exists():
				CourseData.objects.filter(id=request.POST["sid"]).delete()
				msg="Record Deleted"
		else:
			if CourseData.objects.filter(coursename__icontains=request.POST["coursename"]).exists():
				coursedata=CourseData.objects.filter(coursename__icontains=request.POST["coursename"])
				print(coursedata)
			else:
				msg="Record Not Found"
	return render(request,"coursesearch.html",{"msg":msg,"coursedata":coursedata})


def admin(request):
	msg=""
	if request.method=="POST":
		ad=AdminData()
		ad.adminname=request.POST["adminname"]
		ad.mobilenumber=request.POST["mobilenumber"]
		ad.emailid=request.POST["emailid"]
		ad.password=request.POST["password"]
		ad.save()
		msg="Admin Registered Successfully"
	return render(request,"admin.html",{"msg":msg})	


def adminlogin(request):
	msg=""
	if request.method=="POST":
		mobilenumber=request.POST["mobilenumber"]
		password=request.POST["password"]
		if AdminData.objects.filter(mobilenumber=mobilenumber,password=password,softdelete=0).exists():
			return redirect("adminhome")
		else:
			msg="Invalid login details"
	return render(request,"adminlogin.html",{"msg":msg})

def adminsearch(request):
	msg=""
	admindata=""
	if request.method=="POST":
		if request.POST.get("btndelete","")=="X":
			if AdminData.objects.filter(id=request.POST["aid"]).exists():
				AdminData.objects.filter(id=request.POST["aid"]).delete()
				msg="Record Deleted"
		else:
			if AdminData.objects.filter(adminname__icontains=request.POST["adminname"]).exists():
				admindata=AdminData.objects.filter(adminname__icontains=request.POST["adminname"])
				print(admindata)
			else:
				msg="Record Not Found"
	return render(request,"adminsearch.html",{"msg":msg,"admindata":admindata})

def admindisplay(request):
	msg=""
	admindata=AdminData.objects.all()
	return render(request,"admindisplay.html",{"msg":msg,"admindata":admindata})

def adminhome(request):
	msg=""
	return render(request,"adminhome.html",{"msg":msg})

def studenthome(request):
	msg=""
	return render(request,"studenthome.html",{"msg":msg})

def studentchangepassword(request):
	msg=""
	if request.method=="POST":
		currentpassword=request.POST["currentpassword"]
		newpassword=request.POST["newpassword"]
		confirmpassword=request.POST["confirmpassword"]
		if confirmpassword==newpassword:
			if StudentData.objects.filter(password=currentpassword).exists():
				StudentData.objects.filter(password=currentpassword).update(password=newpassword)
			elif StudentData.objects.filter(password=currentpassword).exists():
				StudentData.objects.filter(password=currentpassword).update(password=newpassword)
			else:
				msg="Current password is Invalid"
		else:
			msg="Password Changed Successfully"
	return render(request,"studentchangepassword.html",{"msg":msg})

def studentforgotpassword(request):
	msg=""
	return render(request,"studentforgotpassword.html")

def adminchangepassword(request):
	msg=""
	if request.method=="POST":
		currentpassword=request.POST["currentpassword"]
		newpassword=request.POST["newpassword"]
		confirmpassword=request.POST["confirmpassword"]
		if confirmpassword==newpassword:
			if AdminData.objects.filter(password=currentpassword).exists():
				AdminData.objects.filter(password=currentpassword).update(password=newpassword)
			elif AdminData.objects.filter(password=currentpassword).exists():
				AdminData.objects.filter(password=currentpassword).update(password=newpassword)
			else:
				msg="Current password is Invalid"
		else:
			msg="Password Changed Successfully"
	return render(request,"adminchangepassword.html",{"msg":msg})

def adminforgotpassword(request):
	msg=""
	return render(request,"adminforgotpassword.html")

def test(request):
    msg = ""
    if request.method == "POST":
        # Collect responses
        scores = {
            "R": int(request.POST.get("q1", 0)) + int(request.POST.get("q2", 0)),
            "I": int(request.POST.get("q3", 0)) + int(request.POST.get("q4", 0)),
            "A": int(request.POST.get("q5", 0)) + int(request.POST.get("q6", 0)),
            "S": int(request.POST.get("q7", 0)) + int(request.POST.get("q8", 0)),
            "E": int(request.POST.get("q9", 0)) + int(request.POST.get("q10", 0)),
            "C": int(request.POST.get("q11", 0)) + int(request.POST.get("q12", 0)),
        }

        top_interest = max(scores, key=scores.get)
        interest_map = {
            "R": "Realistic – Engineering, Technician, Mechanic careers",
            "I": "Investigative – Scientist, Analyst, Researcher roles",
            "A": "Artistic – Designer, Writer, Artist careers",
            "S": "Social – Teacher, Counselor, Social Worker",
            "E": "Enterprising – Manager, Entrepreneur, Lawyer",
            "C": "Conventional – Accountant, Admin, Data Analyst"
        }

        msg = f"Your top career interest is: {interest_map[top_interest]}"

    return render(request, "test.html", {"msg": msg})


    model = joblib.load('elevate_app/career_model.pkl')

def test(request):
    career_interest = ""
    msg = ""

    if request.method == "POST":
        try:
            answers = [int(request.POST.get(f'q{i}')) for i in range(1, 13)]
            prediction = model.predict([answers])[0]
            career_interest = prediction
            msg = "Test submitted successfully!"
        except Exception as e:
            msg = "Please answer all questions correctly."

    return render(request, "test.html", {
        "career_interest": career_interest,
        "msg": msg
    })



    # Example career interest mapping logic
def test(request):
    msg = ""
    career_interest = None
    if request.method == "POST":
        total = {
            "Realistic": int(request.POST["q1"]) + int(request.POST["q2"]),
            "Investigative": int(request.POST["q3"]) + int(request.POST["q4"]),
            "Artistic": int(request.POST["q5"]) + int(request.POST["q6"]),
            "Social": int(request.POST["q7"]) + int(request.POST["q8"]),
            "Enterprising": int(request.POST["q9"]) + int(request.POST["q10"]),
            "Conventional": int(request.POST["q11"]) + int(request.POST["q12"])
        }
        career_interest = max(total, key=total.get)
        msg = "Test submitted successfully. Based on your interests, we suggest the career domain: " + career_interest

    return render(request, "test.html", {"msg": msg, "career_interest": career_interest})





