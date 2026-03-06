from django.shortcuts import render
from .models import about_R_tbl,about_from_tbl,top_tbl,about24_tbl,about23_tbl,about22_tbl,e_contact_tbl,contact_tbl,event_tbl,event_from_tbl,gallery_tbl,events_tbl,courses_tbl,coursess_tbl,coursess_from_tbl,coursess1_tbl,coursess3_tbl,coursess2_tbl,about1_tbl,about2_tbl,about3_tbl,about21_tbl

# Create your views here.

# def Home_Page_View(request):
#     top_data=top_tbl.objects.first()
#     return render(request,'index.html',{'top_data':top_data})

def Home_Page_View(request):
    index_data = top_tbl.objects.all()
    return render(request,'index.html',{'index_data':index_data})



def About_Page_View(request):

    about_data=about1_tbl.objects.all()
    about1_data=about2_tbl.objects.first()
    about2_data=about3_tbl.objects.first()
    about21_data=about21_tbl.objects.first()
    about22_data=about22_tbl.objects.all()
    about23_data=about23_tbl.objects.first()
    about24_data=about24_tbl.objects.all()
    about_r_data=about_R_tbl.objects.all()

    if request.method=="GET":


     return render(request,'about.html',{'about_r_data':about_r_data,'about24_data':about24_data,'about23_data':about23_data,'about_data': about_data,'about1_data':about1_data,'about2_data':about2_data,'about21_data':about21_data,'about22_data':about22_data})
    
    else:
       
        about_from_tbl(
          af_name=request.POST.get('af_name'),
          af_number=request.POST.get('af_number'),
          af_email=request.POST.get('af_email'),
          af_courses=request.POST.get('af_courses')
         ).save()

    return render(request,'courses.html')

def Blog_home_Page_View(request):
    
    return render(request,'blog-home.html')

def Blog_single_Page_View(request):
    
    return render(request,'blog-single.html')

def Contact_Page_View(request):
   
  contact_data=contact_tbl.objects.first()

  if request.method=="GET":
       

    return render(request,'contact.html',{'contact_data':contact_data})
   

  else:
       
       e_contact_tbl(
          name=request.POST.get('c_name'),
          email=request.POST.get('c_email'),
          subject=request.POST.get('c_subject'),
          message=request.POST.get('c_message')
       ).save()

       return render(request,'contact.html')
   






  


def Course_details_Page_View(request):
    
    return render(request,'course-details.html')



def Courses_Page_View(request):
    courses_data=courses_tbl.objects.all()
    coursess_data=coursess_tbl.objects.first()
    coursess1_data=coursess1_tbl.objects.all()
    coursess2_data=coursess2_tbl.objects.first()
    coursess3_data=coursess3_tbl.objects.all()

    
    if request.method=="GET":
      return render(request,'courses.html',{'courses_data':courses_data,'coursess_data':coursess_data,'coursess1_data': coursess1_data,'coursess2_data':coursess2_data,'coursess3_data':coursess3_data})

    else:
       
        coursess_from_tbl(
          cf_name=request.POST.get('cf_name'),
          cf_number=request.POST.get('cf_number'),
          cf_email=request.POST.get('cf_email'),
          cf_courses=request.POST.get('cf_courses')
         ).save()

    return render(request,'courses.html')
   




def Elements_Page_View(request):

    
    return render(request,'elements.html')

def Event_Page_View(request):



    event_from_dat=event_from_tbl.objects.all()
    event_data=event_tbl.objects.first()

    
    return render(request,'event-details.html',{'event_data':event_data,'event_from_dat':event_from_dat})

def Events_Page_View(request):

    events_data=events_tbl.objects.all()
    
    return render(request,'events.html',{'events_data':events_data})

def Gallery_page_View(request):
    gallery_data=gallery_tbl.objects.all()
    return render(request,'gallery.html',{'gallery_data':gallery_data})
