from django.contrib import admin
from .models import  Home1_tbl,about_R_tbl,about_from_tbl,about24_tbl,top_tbl,about23_tbl,e_contact_tbl,contact_tbl,event_tbl,event_from_tbl,gallery_tbl,events_tbl,courses_tbl,coursess_tbl,coursess1_tbl,coursess_from_tbl,coursess2_tbl,coursess3_tbl,about1_tbl,about2_tbl,about3_tbl,about21_tbl,about22_tbl,home_tbl

# Register your models here.

class Admin_e_contact_tbl(admin.ModelAdmin):
    list_display=['name','email','subject','message']

admin.site.register(e_contact_tbl,Admin_e_contact_tbl)

class Admin_contact_tbl(admin.ModelAdmin):
    list_display=['address','email','number','mapp']

admin.site.register(contact_tbl,Admin_contact_tbl)

class Admin_event_tbl(admin.ModelAdmin):
    list_display=['e_img','e_titel','e_p','e_pre','f_link','t_link','b_link','be_link']

admin.site.register(event_tbl,Admin_event_tbl)


class Admin_event_from_tbl(admin.ModelAdmin):
    list_display=['Start_date','end_date','t_price']

admin.site.register(event_from_tbl,Admin_event_from_tbl)


class Admin_gallery_tbl(admin.ModelAdmin):
    list_display=['g_img']

admin.site.register(gallery_tbl,Admin_gallery_tbl)


class Admin_events_tbl(admin.ModelAdmin):
    list_display=['es_img','es_date','es_titel','es_p']

admin.site.register(events_tbl,Admin_events_tbl)

class Admin_courses_tbl(admin.ModelAdmin):
    list_display=['c_img','c_titel','c_p']

admin.site.register(courses_tbl,Admin_courses_tbl)

class Admin_coursess_tbl(admin.ModelAdmin):
    list_display=['cs_titel','cs_p']

admin.site.register(coursess_tbl,Admin_coursess_tbl)


class Admin_coursess1_tbl(admin.ModelAdmin):
    list_display=['css_titel','css_p']

admin.site.register(coursess1_tbl,Admin_coursess1_tbl)


class Admin_coursess_from_tbl(admin.ModelAdmin):
    list_display=['cf_name','cf_number','cf_email','cf_courses']

admin.site.register(coursess_from_tbl,Admin_coursess_from_tbl)

class Admin_coursess2_tbl(admin.ModelAdmin):
    list_display=['c2_titel','c2_p']

admin.site.register(coursess2_tbl,Admin_coursess2_tbl)

class Admin_coursess3_tbl(admin.ModelAdmin):
    list_display=['c3_img','c3_date','c3_titel','c3_p']

admin.site.register(coursess3_tbl,Admin_coursess3_tbl)

class Admin_about1_tbl(admin.ModelAdmin):
    list_display=['a_titel','a_p']

admin.site.register(about1_tbl,Admin_about1_tbl)

class Admin_about2_tbl(admin.ModelAdmin):
    list_display=['a1_img','a1_titel','a1_p','a1_pre']

admin.site.register(about2_tbl,Admin_about2_tbl)

class Admin_about3_tbl(admin.ModelAdmin):
    list_display=['a2_titel','a2_p']

admin.site.register(about3_tbl,Admin_about3_tbl)

class Admin_about21_tbl(admin.ModelAdmin):
    list_display=['a21_img']

admin.site.register(about21_tbl,Admin_about21_tbl)

class Admin_about22_tbl(admin.ModelAdmin):
    list_display=['a22_titel','a22_info']

admin.site.register(about22_tbl,Admin_about22_tbl)

class Admin_about23_tbl(admin.ModelAdmin):
    list_display=['a23_titel','a23_p']

admin.site.register(about23_tbl,Admin_about23_tbl)

class Admin_about24_tbl(admin.ModelAdmin):
    list_display=['a24_titel','a24_p']

admin.site.register(about24_tbl,Admin_about24_tbl)

class Admin_about_from_tbl(admin.ModelAdmin):
    list_display=['af_name','af_number','af_email','af_courses']

admin.site.register(about_from_tbl,Admin_about_from_tbl)


class Admin_about_R_tbl(admin.ModelAdmin):
    list_display=['ar_titel','ar_info']

admin.site.register(about_R_tbl,Admin_about_R_tbl)


class Admin_top_tbl(admin.ModelAdmin):
    list_display=['f_link','t_link','br_link','be_link','top_no','top_email']

admin.site.register(top_tbl,Admin_top_tbl)


class Admin_Home1_tbl(admin.ModelAdmin):
    list_display=['H_titel','H_p']

admin.site.register(Home1_tbl,Admin_Home1_tbl)


class Admin_home_tbl(admin.ModelAdmin):
    list_display=['h_titel','h_p']

admin.site.register(home_tbl,Admin_home_tbl)





