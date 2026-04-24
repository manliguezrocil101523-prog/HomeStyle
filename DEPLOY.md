# Homestyle — Deployment Guide (Render + Supabase)

## 1. Create Supabase Tables

Before deploying, you **must** create the database tables in Supabase.

1. Go to your Supabase Dashboard: https://supabase.com/dashboard/project/kypvywycduhcgsgpbmhs
2. Open the **SQL Editor** (left sidebar).
3. Click **New Query**.
4. Copy the entire contents of `sql_schema.sql` from this project and paste it into the editor.
5. Click **Run**.

This creates the following tables:
- `customers`
- `orders`
- `order_items`
- `payments`
- `inventory`

## 2. Get Your Supabase Service Role Key

1. In Supabase Dashboard, go to **Project Settings → API**.
2. Copy the **`service_role` secret** (NOT the `anon` public key).
3. You will paste this into Render in the next step.

## 3. Deploy to Render

### Option A: Using `render.yaml` (Blueprints)
1. Push this project to a GitHub repository.
2. In Render Dashboard, click **Blueprints → New Blueprint Instance**.
3. Connect your GitHub repo and select `render.yaml`.
4. When prompted, enter your `SUPABASE_KEY` (service role key).

### Option B: Manual Web Service
1. Push this project to a GitHub repository.
2. In Render Dashboard, click **New → Web Service**.
3. Connect your GitHub repo.
4. Set the following:
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Add **Environment Variables**:
   - `SUPABASE_URL` = `https://kypvywycduhcgsgpbmhs.supabase.co`
   - `SUPABASE_KEY` = `your-service-role-key-here`
6. Click **Create Web Service**.

## 4. Verify Everything Works

1. Visit your Render URL (e.g., https://evaluationhub.onrender.com/).
2. Add items to the cart and go to checkout.
3. Fill in the form and click **Confirm & Place Order**.
4. Check your Supabase Dashboard → **Table Editor** to confirm rows were inserted into `customers`, `orders`, `order_items`, and `payments`.

## 5. Troubleshooting

| Problem | Solution |
|---------|----------|
| "Supabase client not initialized" | Double-check `SUPABASE_URL` and `SUPABASE_KEY` env vars in Render. |
| "No customer created, check tables/RLS" | Make sure you ran `sql_schema.sql` in Supabase SQL Editor. |
| 500 error on place-order | Check Render logs (Dashboard → Logs) for Python traceback. |
| Search/filter not working | Ensure `script.js` and `index.html` IDs match (`#furniture`). |

## 6. Files Changed for Deployment

- `requirements.txt` — added `gunicorn` and `pydantic`
- `app.py` — configured production host/port
- `db.py` — added connection error handling
- `Procfile` — tells Render how to start the app
- `static/script.js` — fixed `booksDiv` → `furnitureDiv` bug
- `templates/index.html` — fixed grid container ID to match JS

