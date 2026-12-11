import os
from django.db import models
from django.utils.text import slugify


def category_upload_to(instance, filename):
    ext = os.path.splitext(filename)[1].lower()
    cat_slug = slugify(instance.slug or instance.name) or "categorie"
    base_name = slugify(os.path.splitext(filename)[0]) or "image"
    return f"categories/{cat_slug}/{base_name}{ext}"


def subcategory_upload_to(instance, filename):
    ext = os.path.splitext(filename)[1].lower()
    cat_slug = slugify(instance.category.slug or instance.category.name) if instance.category_id else "sans-categorie"
    sub_slug = slugify(instance.slug or instance.name) or "sous-categorie"
    base_name = slugify(os.path.splitext(filename)[0]) or "image"
    return f"subcategories/{cat_slug}/{sub_slug}/{base_name}{ext}"


def product_upload_to(instance, filename):
    ext = os.path.splitext(filename)[1].lower()
    cat_slug = slugify(instance.category.slug or instance.category.name) if instance.category_id else "sans-categorie"
    sub_slug = (
        slugify(instance.subcategory.slug or instance.subcategory.name)
        if instance.subcategory_id and instance.subcategory
        else "sans-sous-categorie"
    )
    prod_slug = slugify(instance.slug or instance.name) or "produit"
    base_name = slugify(os.path.splitext(filename)[0]) or prod_slug
    return f"products/{cat_slug}/{sub_slug}/{prod_slug}-{base_name}{ext}"


class Category(models.Model):
    name = models.CharField("Nom", max_length=120, unique=True)
    slug = models.SlugField("Identifiant URL", max_length=140, unique=True, blank=True)
    description = models.TextField("Description", blank=True)
    image = models.ImageField("Image", upload_to=category_upload_to, blank=True, null=True)
    is_active = models.BooleanField("Active", default=True)
    display_order = models.PositiveIntegerField("Ordre d'affichage", default=0)
    created_at = models.DateTimeField("Créée le", auto_now_add=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class SubCategory(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="subcategories",
        verbose_name="Catégorie",
    )
    name = models.CharField("Nom", max_length=120)
    slug = models.SlugField("Identifiant URL", max_length=140, blank=True)
    description = models.TextField("Description", blank=True)
    image = models.ImageField("Image", upload_to=subcategory_upload_to, blank=True, null=True)
    is_active = models.BooleanField("Active", default=True)
    display_order = models.PositiveIntegerField("Ordre d'affichage", default=0)
    created_at = models.DateTimeField("Créée le", auto_now_add=True)

    class Meta:
        ordering = ["display_order", "name"]
        unique_together = ("category", "slug")
        verbose_name = "Sous-catégorie"
        verbose_name_plural = "Sous-catégories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.category.name} — {self.name}"


class Product(models.Model):
    class StockStatus(models.TextChoices):
        IN_STOCK = "in_stock", "En stock"
        OUT_OF_STOCK = "out_of_stock", "Rupture de stock"
        ON_ORDER = "on_order", "Sur commande"

    name = models.CharField("Nom du produit", max_length=180)
    slug = models.SlugField("Identifiant URL", max_length=200, unique=True, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Catégorie",
    )
    subcategory = models.ForeignKey(
        SubCategory,
        on_delete=models.SET_NULL,
        related_name="products",
        verbose_name="Sous-catégorie",
        blank=True,
        null=True,
    )
    short_description = models.CharField("Description courte", max_length=255, blank=True)
    description = models.TextField("Description complète", blank=True)
    price = models.DecimalField("Prix (USD)", max_digits=12, decimal_places=2)
    old_price = models.DecimalField("Ancien prix (USD)", max_digits=12, decimal_places=2, blank=True, null=True)
    image = models.ImageField("Image principale", upload_to=product_upload_to, blank=True, null=True)
    stock_status = models.CharField(
        "Disponibilité",
        max_length=20,
        choices=StockStatus.choices,
        default=StockStatus.IN_STOCK,
    )
    is_active = models.BooleanField("Publié", default=True)
    is_featured = models.BooleanField("Produit vedette", default=False)
    created_at = models.DateTimeField("Créé le", auto_now_add=True)
    updated_at = models.DateTimeField("Modifié le", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Produit"
        verbose_name_plural = "Produits"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def stock_label(self):
        return self.get_stock_status_display()

    def __str__(self):
        return self.name