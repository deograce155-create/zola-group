from rest_framework import viewsets, filters
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Product, SubCategory
from .serializers import CategorySerializer, ProductSerializer, SubCategorySerializer


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    queryset = (
        Category.objects.filter(is_active=True)
        .prefetch_related("subcategories")
        .order_by("display_order", "name")
    )


class SubCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SubCategorySerializer
    permission_classes = [AllowAny]
    queryset = (
        SubCategory.objects.filter(is_active=True)
        .select_related("category")
        .order_by("display_order", "name")
    )
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["category__slug", "slug"]
    search_fields = ["name", "description", "category__name"]
    ordering_fields = ["display_order", "name"]


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    queryset = (
        Product.objects.filter(is_active=True)
        .select_related("category", "subcategory")
    )
    lookup_field = "slug"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["category__slug", "subcategory__slug", "stock_status", "is_featured"]
    search_fields = ["name", "short_description", "description", "category__name", "subcategory__name"]
    ordering_fields = ["price", "created_at", "name"]