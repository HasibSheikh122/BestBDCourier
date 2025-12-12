from django.contrib import admin
from .models import User, Customer, Courier, Parcel
from .models import Parcel, ParcelImage


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('user', 'address')
    search_fields = ('user__email', 'user__full_name', 'address')

@admin.register(Courier)
class CourierAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_number', 'vehicle_type', 'is_available')
    search_fields = ('name', 'contact_number')
    list_filter = ('vehicle_type', 'is_available')


@admin.register(Parcel)
class ParcelAdmin(admin.ModelAdmin):
    list_display = ('tracking_number', 'sender_name', 'recipient_name', 'status', 'created_at')
    search_fields = ('tracking_number', 'sender_name', 'recipient_name', 'status')
    list_filter = ('status', 'created_at')

    def get_cost(self, obj):
        return obj.cost
    get_cost.admin_order_field = 'cost'  # আপনি যদি চাইলে sortingও করতে পারেন
    get_cost.short_description = 'Cost'  # আপনি যদি চাইলে sortingও করতে পারেন   

@admin.register(ParcelImage)
class PackageImageAdmin(admin.ModelAdmin):
    list_display = ('package', 'image', 'description')
    search_fields = ('package__id',)

