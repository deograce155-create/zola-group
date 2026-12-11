from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone
import django.utils.text

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Category",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, unique=True, verbose_name="Nom")),
                ("slug", models.SlugField(blank=True, max_length=140, unique=True, verbose_name="Identifiant URL")),
                ("description", models.TextField(blank=True, verbose_name="Description")),
                ("image", models.ImageField(blank=True, null=True, upload_to="categories/", verbose_name="Image")),
                ("is_active", models.BooleanField(default=True, verbose_name="Active")),
                ("display_order", models.PositiveIntegerField(default=0, verbose_name="Ordre d'affichage")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créée le")),
            ],
            options={"verbose_name": "Catégorie", "verbose_name_plural": "Catégories", "ordering": ["display_order", "name"]},
        ),
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=180, verbose_name="Nom du produit")),
                ("slug", models.SlugField(blank=True, max_length=200, unique=True, verbose_name="Identifiant URL")),
                ("short_description", models.CharField(blank=True, max_length=255, verbose_name="Description courte")),
                ("description", models.TextField(blank=True, verbose_name="Description complète")),
                ("price", models.DecimalField(decimal_places=2, max_digits=12, verbose_name="Prix (USD)")),
                ("old_price", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, verbose_name="Ancien prix (USD)")),
                ("image", models.ImageField(blank=True, null=True, upload_to="products/", verbose_name="Image principale")),
                ("stock_status", models.CharField(choices=[("in_stock", "En stock"), ("out_of_stock", "Rupture de stock"), ("on_order", "Sur commande")], default="in_stock", max_length=20, verbose_name="Disponibilité")),
                ("is_active", models.BooleanField(default=True, verbose_name="Publié")),
                ("is_featured", models.BooleanField(default=False, verbose_name="Produit vedette")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Créé le")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Modifié le")),
                ("category", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="products", to="catalog.category", verbose_name="Catégorie")),
            ],
            options={"verbose_name": "Produit", "verbose_name_plural": "Produits", "ordering": ["-created_at"]},
        ),
    ]
