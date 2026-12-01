from django.contrib import admin
from .models import LeafScan


@admin.register(LeafScan)
class LeafScanAdmin(admin.ModelAdmin):
    list_display = ('plant_id', 'field_zone', 'predicted_label', 'confidence', 'review_status', 'scanned_at')
    list_filter = ('predicted_label', 'review_status', 'field_zone')
    search_fields = ('plant_id', 'field_zone')
