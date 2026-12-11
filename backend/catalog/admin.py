from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, SubCategory


def _image_preview(image_field):
    if not image_field:
        return "Aucune image"
    try:
        return format_html(
            '<img src="{}" alt="" style="height:44px;width:64px;object-fit:cover;border-radius:6px;" />',
            image_field.url,
        )
    except ValueError:
        return "Image invalide"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("image_preview", "name", "storage_path", "is_active", "display_order", "created_at")
    list_editable = ("is_active", "display_order")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("display_order", "name")

    @admin.display(description="Aperçu")
    def image_preview(self, obj):
        return _image_preview(obj.image)

    @admin.display(description="Fichier local")
    def storage_path(self, obj):
        return obj.image.name if obj.image else "—"


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ("image_preview", "name", "category", "storage_path", "is_active", "display_order")
    list_filter = ("category", "is_active")
    list_editable = ("is_active", "display_order")
    search_fields = ("name", "description", "category__name")
    prepopulated_fields = {"slug": ("name",)}
    autocomplete_fields = ("category",)
    ordering = ("category__name", "display_order", "name")

    @admin.display(description="Aperçu")
    def image_preview(self, obj):
        return _image_preview(obj.image)

    @admin.display(description="Fichier local")
    def storage_path(self, obj):
        return obj.image.name if obj.image else "—"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "image_preview",
        "name",
        "category",
        "subcategory",
        "storage_path",
        "price",
        "stock_status",
        "is_featured",
        "is_active",
    )
    list_filter = ("category", "subcategory", "stock_status", "is_featured", "is_active")
    list_editable = ("price", "stock_status", "is_featured", "is_active")
    search_fields = ("name", "short_description", "description", "category__name", "subcategory__name")
    prepopulated_fields = {"slug": ("name",)}
    autocomplete_fields = ("category", "subcategory")

    @admin.display(description="Aperçu")
    def image_preview(self, obj):
        return _image_preview(obj.image)

    @admin.display(description="Fichier local")
    def storage_path(self, obj):
        return obj.image.name if obj.image else "—"