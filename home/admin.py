from django.contrib import admin
from home.models import ContactMessage
from home.models import DefaultNote
from home.models import Library
from home.models import Note
# Register your models here.
admin.site.register(ContactMessage)
admin.site.register(DefaultNote)
admin.site.register(Library)
admin.site.register(Note)