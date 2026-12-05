from django.contrib import admin
from .models import Post, Ticket, News
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "approved", "created_at")
    list_filter = ("approved",)
    search_fields = ("title", "body", "author__username")
    actions = ("approve_posts",)
    @admin.action(description="Approve selected posts")
    def approve_posts(self, request, queryset):
        queryset.update(approved=True)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("subject", "owner", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("subject", "owner__username")
    readonly_fields = ("owner", "subject", "body", "created_at")
    def has_add_permission(self, request):
        return False

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("title", "published", "created_at")
    list_filter = ("published",)
    search_fields = ("title", "summary")
admin.site.site_header = "SotiFix Studio administration"
admin.site.site_title = "SotiFix Admin"
