# Smartubi-Pantry — FastAPI Backend (Fly.io + Supabase)

Backend ל־PWA/מובייל של רשימת קניות חכמה: סריקת ברקוד, מיון למחלקות, קיטים, מצב סופר, סנכרון DB.
פריסה נועדה ל־**Fly.io** (רץ 24/7) עם **Supabase (PostgreSQL)**.

## ✨ פיצ'רים
- API פתוח (בשלב זה) עם Swagger ב־`/docs`
- הוספת מוצר לפי ברקוד דרך Open Food Facts (כולל תמונה)
- רשימת קניות: הוספה/עדכון/מחיקה, סימון "נקנה" (Store Mode)
- ערכות קבועות (Kits) + הוספה בבת אחת
- מיון אוטומטי לפי מחלקות בסופר
- יצירת סכימה ונתוני דוגמה באתחול (ללא Alembic כרגע; נוכל להוסיף בהמשך)

## 📦 התקנה מקומית

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # עדכן את הסיסמה שלך
uvicorn app.main:app --reload
```

בדיקה:
- מקומי: `http://localhost:8000/health` ו־`http://localhost:8000/docs`
- אחרי דיפלוי: `https://Smartubi-Pantry.fly.dev/health` ו־`https://Smartubi-Pantry.fly.dev/docs`

## 🔐 משתני סביבה
בקובץ `.env`:
```
DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@db.iskcwmqhazbebiabzxlr.supabase.co:5432/postgres
```

> הערה: SQLAlchemy ימיר אוטומטית ל־`postgresql+psycopg://...` אם צריך.

## 🚀 דיפלוי ל־Fly.io (דרך GitHub)
1. פתח Repo חדש ב־GitHub והעלה אליו את התוכן של הפרויקט הזה.
2. התקן CLI והתחבר:
   ```bash
   fly auth login
   ```
3. צור אפליקציה (ללא דיפלוי):
   ```bash
   fly launch --name Smartubi-Pantry --no-deploy
   ```
4. הגדר סודית DB:
   ```bash
   fly secrets set DATABASE_URL="postgresql://postgres:[YOUR-PASSWORD]@db.iskcwmqhazbebiabzxlr.supabase.co:5432/postgres"
   ```
5. חבר את Fly ל־GitHub מה־Dashboard (Deploy from GitHub) או הרץ ידנית:
   ```bash
   fly deploy
   ```

## 🧪 בדיקות לפני דיפלוי (מקומי + CI)
```bash
pip install -r requirements-dev.txt
pytest
# או:
pytest --maxfail=1 --disable-warnings -q
```

### GitHub Actions (CI)
בכל Push, ירוצו טסטים אוטומטית (ראה `.github/workflows/tests.yml`).

## 🧪 פקודות curl לדוגמה (מקומי וגם Fly)

### בריאות השרת
```bash
curl http://localhost:8000/health
curl https://Smartubi-Pantry.fly.dev/health
```

### הוספת מוצר לפי ברקוד (Open Food Facts)
```bash
curl -X POST http://localhost:8000/items/barcode -H "Content-Type: application/json" -d '{"barcode":"7290019333647"}'
curl -X POST https://Smartubi-Pantry.fly.dev/items/barcode -H "Content-Type: application/json" -d '{"barcode":"7290019333647"}'
```

### ניהול רשימת קניות
```bash
# כל הפריטים
curl http://localhost:8000/items
curl https://Smartubi-Pantry.fly.dev/items

# עדכון כמות
curl -X PATCH http://localhost:8000/items/7290019333647 -H "Content-Type: application/json" -d '{"quantity":3}'
curl -X PATCH https://Smartubi-Pantry.fly.dev/items/7290019333647 -H "Content-Type: application/json" -d '{"quantity":3}'

# סימון כנקנה
curl -X PATCH http://localhost:8000/items/7290019333647 -H "Content-Type: application/json" -d '{"purchased":true}'
curl -X PATCH https://Smartubi-Pantry.fly.dev/items/7290019333647 -H "Content-Type: application/json" -d '{"purchased":true}'

# מחיקה
curl -X DELETE http://localhost:8000/items/7290019333647
curl -X DELETE https://Smartubi-Pantry.fly.dev/items/7290019333647
```

### קיטים (ערכות קבועות)
```bash
# קבלת קיטים
curl http://localhost:8000/kits
curl https://Smartubi-Pantry.fly.dev/kits

# הוספת כל פריטי הקיט לרשימת הקניות (נניח kit_id=1)
curl -X POST http://localhost:8000/kits/1/add
curl -X POST https://Smartubi-Pantry.fly.dev/kits/1/add
```

## 📁 מבנה הפרויקט
```
.
├── app
│   ├── main.py
│   ├── api
│   │   ├── items.py
│   │   └── kits.py
│   ├── db
│   │   ├── session.py
│   │   └── seed.py
│   ├── models
│   │   ├── base.py
│   │   ├── item.py
│   │   └── kit.py
│   └── services
│       ├── off_client.py
│       └── departments.py
├── tests
│   ├── test_health.py
│   ├── test_items_flow.py
│   └── test_departments.py
├── .github/workflows/tests.yml
├── .env.example
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
├── fly.toml
└── README.md
```

## 📝 הערות
- כרגע אין שכבת Auth. נוכל להוסיף JWT/ Supabase Auth מבלי לשבור API.
- כרגע אין Alembic; הטבלאות נוצרות אוטומטית באתחול, יחד עם נתוני דוגמה (קיטים + כמה פריטים).
