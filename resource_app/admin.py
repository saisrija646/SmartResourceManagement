
from django.contrib import admin

from .models import (
    ResourceRecord,
    WastageReport,
    InnovationIdea
)

admin.site.register(ResourceRecord)


@admin.register(WastageReport)
class WastageReportAdmin(admin.ModelAdmin):
    list_display = ('resource_type', 'location',
                    'student', 'status', 'created_at')
    list_filter = ('status', 'resource_type')
    search_fields = ('location', 'resource_type', 'student__username')


admin.site.register(InnovationIdea)
