from django.contrib import admin
from .models import Profile, About, Education, Skill, Project, Experience, ContactMessage

admin.site.register(Profile)
admin.site.register(About)
admin.site.register(Education)
admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(Experience)
admin.site.register(ContactMessage)
