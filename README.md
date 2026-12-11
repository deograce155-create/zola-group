# ZOLA GROUP — starter e-commerce

Projet de départ : frontend HTML/CSS/JavaScript, backend Django + Django REST Framework,
base de données PostgreSQL (ou SQLite par défaut pour démarrer immédiatement), et Django Admin.

## 1. Prérequis

- Ubuntu
- Python 3.10 ou plus récent
- pip et venv
- PostgreSQL uniquement si tu souhaites l'utiliser dès le départ

## 2. Installation rapide (SQLite, sans config PostgreSQL)

Depuis le dossier `zola-group` :

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r ../requirements.txt
cp ../.env.example .env
python manage.py makemigrations catalog
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Ouvre ensuite :
- Site API : http://127.0.0.1:8000/api/
- Catégories : http://127.0.0.1:8000/api/categories/
- Produits : http://127.0.0.1:8000/api/products/
- Administration : http://127.0.0.1:8000/admin/

Pour afficher le frontend, ouvre un deuxième terminal à la racine du projet :

```bash
cd frontend
python3 -m http.server 5500
```

Puis ouvre http://127.0.0.1:5500

## 3. Utiliser PostgreSQL

Crée une base et un utilisateur PostgreSQL, puis renseigne les variables DB_* dans `backend/.env`.
Quand `DB_NAME` est renseigné, Django utilise PostgreSQL ; sinon il utilise SQLite.

Exemple de création (à adapter à ton choix de nom et mot de passe) dans `sudo -u postgres psql` :

```sql
CREATE DATABASE zola_group;
CREATE USER zola_user WITH PASSWORD 'choisir-un-mot-de-passe-solide';
GRANT ALL PRIVILEGES ON DATABASE zola_group TO zola_user;
\q
```

Dans `backend/.env` :

```env
DB_NAME=zola_group
DB_USER=zola_user
DB_PASSWORD=choisir-un-mot-de-passe-solide
DB_HOST=127.0.0.1
DB_PORT=5432
```

Puis relance les migrations :

```bash
python manage.py migrate
```

## 4. Ajouter du contenu

1. Lance le backend et connecte-toi à `/admin/`.
2. Crée d'abord les catégories.
3. Ajoute les produits en choisissant leur catégorie.
4. Téléverse les images dans les fiches produits.
5. Les éléments actifs apparaissent automatiquement dans les pages qui consomment l'API.

## 5. Structure

- `backend/config/` : configuration Django et routes API
- `backend/catalog/` : modèles, API et administration des catégories/produits
- `frontend/` : pages HTML, CSS et JavaScript
- `backend/media/` : images téléversées via l'administration (créé automatiquement)

## Important

Ceci est un socle fonctionnel de développement, pas encore une boutique prête pour la production.
Le paiement en ligne, les comptes clients, les commandes réelles, la sécurité de production,
les sauvegardes, les tests automatisés et le déploiement devront être ajoutés et vérifiés
avant toute mise en ligne commerciale.
