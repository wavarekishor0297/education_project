from django.db import models

# Create your models here.

class e_contact_tbl(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    subject=models.CharField(max_length=100)
    message=models.CharField(max_length=100)

class contact_tbl(models.Model):
    address=models.CharField(max_length=100,default="")
    email=models.EmailField()
    number=models.BigIntegerField()
    mapp=models.CharField(max_length=500,default="")

class event_tbl(models.Model):
    e_titel = models.CharField(max_length=100)
    e_p = models.CharField(max_length=500)
    e_pre = models.CharField(max_length=500)
    e_img = models.ImageField(upload_to="static/img", null=True, default=None)

    f_link = models.CharField(max_length=500, default="")   # <-- default दिला
    t_link = models.CharField(max_length=500, default="")   # <-- default दिला
    b_link = models.CharField(max_length=500, default="")   # <-- default दिला
    be_link = models.CharField(max_length=500, default="")  # <-- default दिला


class event_from_tbl(models.Model):
    Start_date=models.CharField(max_length=100)
    end_date=models.CharField(max_length=100)
    t_price=models.BigIntegerField()


class gallery_tbl(models.Model):
    

    g_img=models.ImageField(upload_to="static/img", null=True, default=None)



class events_tbl(models.Model):
    es_titel=models.CharField(max_length=100)
    es_date=models.CharField(max_length=200)
    es_p=models.CharField(max_length=500)
    es_img=models.ImageField(upload_to="static/img", null=True, default=None)


class courses_tbl(models.Model):
    c_titel=models.CharField(max_length=100)
    c_p=models.CharField(max_length=500)
    c_img=models.ImageField(upload_to="static/img", null=True, default=None)

class coursess_tbl(models.Model):
    cs_titel=models.CharField(max_length=100)
    cs_p=models.CharField(max_length=500)

class coursess1_tbl(models.Model):
    css_titel=models.CharField(max_length=100)
    css_p=models.CharField(max_length=500)
    
class coursess_from_tbl(models.Model):
    cf_name=models.CharField(max_length=100)
    cf_number=models.BigIntegerField()
    cf_email=models.EmailField()
    cf_courses=models.CharField(max_length=500 )

class coursess2_tbl(models.Model):
    c2_titel=models.CharField(max_length=100)
    c2_p=models.CharField(max_length=500)

class coursess3_tbl(models.Model):
    c3_img=models.ImageField(upload_to="static/img", null=True, default=None)
    c3_date=models.CharField(max_length=100)
    c3_titel=models.CharField(max_length=100)
    c3_p=models.CharField(max_length=500)

class about1_tbl(models.Model):
    a_titel=models.CharField(max_length=100)
    a_p=models.CharField(max_length=500)

class about2_tbl(models.Model):
    a1_img=models.ImageField(upload_to="static/img", null=True, default=None)
    a1_titel=models.CharField(max_length=100)
    a1_p=models.CharField(max_length=100)
    a1_pre=models.CharField(max_length=500)

class about3_tbl(models.Model):
    a2_titel=models.CharField(max_length=100)
    a2_p=models.CharField(max_length=500)


class about21_tbl(models.Model):
    a21_img=models.ImageField(upload_to="static/img", null=True, default=None)

class about22_tbl(models.Model):
    a22_titel=models.CharField(max_length=100)
    a22_info=models.CharField(max_length=500)


class about23_tbl(models.Model):
    a23_titel=models.CharField(max_length=100)
    a23_p=models.CharField(max_length=500)

class about24_tbl(models.Model):
    a24_titel=models.CharField(max_length=100)
    a24_p=models.CharField(max_length=500)
    
class about_from_tbl(models.Model):
    af_name=models.CharField(max_length=100)
    af_number=models.BigIntegerField()
    af_email=models.EmailField()
    af_courses=models.CharField(max_length=500 )

class about_R_tbl(models.Model):
    ar_titel=models.CharField(max_length=100)
    ar_info=models.CharField(max_length=500)
  
    
class top_tbl(models.Model):
    f_link=models.CharField(max_length=500)
    t_link=models.CharField(max_length=500)
    br_link=models.CharField(max_length=500)
    be_link=models.CharField(max_length=500)
    top_no=models.BigIntegerField()
    top_email=models.EmailField()


class Home1_tbl(models.Model):
    H_titel=models.CharField(max_length=100)
    H_p=models.CharField(max_length=500)

class home_tbl(models.Model):
    h_titel=models.CharField(max_length=100)
    h_p=models.CharField(max_length=500)
    

    