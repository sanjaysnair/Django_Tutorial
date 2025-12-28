from django.contrib import admin

from demo.models import Book, BookNumber, Character, Author


# Register your models here.
#admin.site.register(Book)
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # fields will restrict the fields visible in admin edit page
    #fields = []
    list_display = ('title','price','publish_date')
    list_filter = ('publish_date',)
    search_fields = ('title',)

admin.site.register(BookNumber)
admin.site.register(Character)
admin.site.register(Author)