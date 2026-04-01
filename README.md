# Portofolio — Django + Alpine.js + Tailwind CSS

## Tech Stack

| Layer      | Tool               | Keterangan                          |
|------------|--------------------|-------------------------------------|
| Backend    | Django             | Web framework Python                |
| Dep. Mgr.  | Poetry             | Manajemen dependencies Python       |
| Styling    | Tailwind CSS       | Utility-first CSS via CLI           |
| JS         | Alpine.js          | Reaktivitas ringan via CDN          |
| Linting    | ESLint             | Konsistensi kode JavaScript         |

---

## Setup Awal (sekali saja)

### 1. Clone & masuk folder
```bash
git clone <repo-url>
cd portofolio
```

### 2. Install Python dependencies
```bash
poetry install
```

### 3. Salin dan isi file environment
```bash
cp .env.example .env
# Buka .env dan isi SECRET_KEY
```

### 4. Migrasi database
```bash
poetry run python manage.py migrate
```

### 5. Install Node dependencies
```bash
npm install
```

---

## Menjalankan Development

Butuh **dua terminal** yang berjalan bersamaan:

**Terminal 1 — Django:**
```bash
poetry run python manage.py runserver
```

**Terminal 2 — Tailwind watch:**
```bash
npm run tw:watch
```

Buka browser: **http://localhost:8000**

---

## Perintah Berguna

```bash
# Buat app Django baru
poetry run python manage.py startapp nama_app

# Buat migrasi setelah ubah models.py
poetry run python manage.py makemigrations
poetry run python manage.py migrate

# Buat superuser untuk Django admin
poetry run python manage.py createsuperuser

# Cek error di JS
npm run lint

# Auto-fix error JS yang bisa diperbaiki otomatis
npm run lint:fix
```

## Build untuk Production

```bash
# Minify CSS Tailwind
npm run tw:build

# Kumpulkan semua static files
poetry run python manage.py collectstatic
```

---

## Menambah Dependencies

**Python:**
```bash
poetry add nama-package
```

**Node (dev only):**
```bash
npm install -D nama-package
```