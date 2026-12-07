"""
URL configuration for AiCareerCounselling project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from career import views

urlpatterns = [
        path('', views.home, name='index'),
        path("studentregistration",views.studentregistration,name="studentregistration"),
        path("studentsearch",views.studentsearch,name="studentsearch"),
        path("studentdisplay",views.studentdisplay,name="studentdisplay"),
        path("studentlogin",views.studentlogin,name="studentlogin"),
        path("home",views.home,name="home"),
        path("adminhome",views.adminhome,name="adminhome"),
        path("studenthome",views.studenthome,name="studenthome"),
        path("coursemaster",views.coursemaster,name="coursemaster"),
        path("coursemastersearch",views.coursemastersearch,name="coursemastersearch"),
        path("coursesearch",views.coursesearch,name="coursesearch"),
        path("admin",views.admin,name="admin"),
        path("adminlogin",views.adminlogin,name="adminlogin"),
        path("adminsearch",views.adminsearch,name="adminsearch"),
        path("admindisplay",views.admindisplay,name="admindisplay"),
        path("studentchangepassword",views.studentchangepassword,name="studentchangepassword"),
        path("adminchangepassword",views.adminchangepassword,name="adminchangepassword"),
        path("studentforgotpassword",views.studentforgotpassword,name="studentforgotpassword"),
        path("adminforgotpassword",views.adminforgotpassword,name="adminforgotpassword"),
        path("test",views.test,name="test"),
        path("contact",views.contact,name="contact"),
        path("contactmessage",views.contactmessage,name="contactmessage"),
        path("download_report",views.download_report,name="download_report"),
        path("career_pdf_template",views.career_pdf_template,name="career_pdf_template")



]
