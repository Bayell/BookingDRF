from django.contrib import admin
from .models import Country, City, Service, Hotel, Room, UserProfile, Review, HotelImage, RoomImage, Booking
from modeltranslation.admin import TranslationAdmin

class BaseTranslationAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Country)
class CountyAdmin(BaseTranslationAdmin):
    pass

@admin.register(City)
class CityAdmin(BaseTranslationAdmin):
    pass

@admin.register(Service)
class ServiceAdmin(BaseTranslationAdmin):
    pass

@admin.register(Hotel)
class HotelAdmin(BaseTranslationAdmin):
    pass

@admin.register(Room)
class RoomAdmin(BaseTranslationAdmin):
    pass

admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(HotelImage)
admin.site.register(RoomImage)
admin.site.register(Booking)