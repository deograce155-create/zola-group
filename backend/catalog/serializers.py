from rest_framework import serializers
from .models import Category, Product, SubCategory


def _build_image_url(image_field, context):
    if not image_field:
        return ""
    try:
        url = image_field.url
    except ValueError:
        return ""
    request = context.get("request")
    return request.build_absolute_uri(url) if request else url


class SubCategorySerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = SubCategory
        fields = [
            "id",
            "category",
            "name",
            "slug",
            "description",
            "image_url",
            "is_active",
            "display_order",
        ]

    def get_image_url(self, obj):
        return _build_image_url(obj.image, self.context)


class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.IntegerField(source="products.count", read_only=True)
    image_url = serializers.SerializerMethodField()
    subcategories = SubCategorySerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "image_url",
            "is_active",
            "display_order",
            "products_count",
            "subcategories",
        ]

    def get_image_url(self, obj):
        return _build_image_url(obj.image, self.context)


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    category_slug = serializers.CharField(source="category.slug", read_only=True)
    subcategory_name = serializers.CharField(source="subcategory.name", read_only=True, default="")
    subcategory_slug = serializers.CharField(source="subcategory.slug", read_only=True, default="")
    image_url = serializers.SerializerMethodField()
    stock_label = serializers.CharField(source="get_stock_status_display", read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "category",
            "category_name",
            "category_slug",
            "subcategory",
            "subcategory_name",
            "subcategory_slug",
            "short_description",
            "description",
            "price",
            "old_price",
            "image_url",
            "stock_status",
            "stock_label",
            "is_featured",
        ]

    def get_image_url(self, obj):
        return _build_image_url(obj.image, self.context)