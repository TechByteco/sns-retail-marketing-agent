import json
import os
import sqlite3

dbp = r'C:\Users\saali\.gemini\antigravity\brain\7266abaf-a043-475e-9671-b5ec8b30e371\scratch\backup_07dec\Database\37a64e83-514d-4b00-b90a-9af172dacdd6\9bcfb0b0-2cd2-11f1-9b4b-6fef85f604f9_2026-2027.db'
conn = sqlite3.connect(dbp)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

pv_cols = [c[1] for c in cur.execute('PRAGMA table_info("ProductVariants")').fetchall()]
print("ProductVariants cols:", pv_cols)
pv_count = cur.execute("SELECT COUNT(*) FROM ProductVariants").fetchone()[0]
print("ProductVariants count:", pv_count)

# Sample 5 rows from Products JOIN ProductVariants
rows = cur.execute("""
SELECT p.Id AS ProductId, p.Name, p.IsActive, p.HideOnline, p.TaxRate,
       pv.Id AS VariantId, pv.Code, pv.SalesRate, pv.Mrp, pv.PurchaseRate, pv.PurchaseCost, pv.PurRateTaxExcluded, pv.Margin, pv.Stock, pv.Units
FROM Products p
LEFT JOIN ProductVariants pv ON pv.ProductId = p.Id
WHERE p.IsActive = 1
LIMIT 5
""").fetchall()
for r in rows:
    print("SAMPLE:", dict(r))

# Check cost coverage
stats = cur.execute("""
SELECT COUNT(*) AS total,
       SUM(CASE WHEN pv.PurchaseCost > 0 THEN 1 ELSE 0 END) AS has_pcost,
       SUM(CASE WHEN pv.PurchaseRate > 0 THEN 1 ELSE 0 END) AS has_prate,
       SUM(CASE WHEN pv.PurRateTaxExcluded > 0 THEN 1 ELSE 0 END) AS has_prate_extax,
       SUM(CASE WHEN pv.Margin > 0 THEN 1 ELSE 0 END) AS has_margin,
       SUM(CASE WHEN pv.Mrp > 0 THEN 1 ELSE 0 END) AS has_mrp,
       SUM(CASE WHEN pv.SalesRate > 0 THEN 1 ELSE 0 END) AS has_salesrate
FROM Products p
JOIN ProductVariants pv ON pv.ProductId = p.Id
WHERE p.IsActive = 1
""").fetchone()
print("COST STATS:", dict(stats))

# Check latest transaction dates & Purchase bills (VouType)
tx_summary = cur.execute("""
SELECT VouType, COUNT(*) AS cnt, MIN(VoucherDate) AS min_dt, MAX(VoucherDate) AS max_dt
FROM Transactions
GROUP BY VouType
ORDER BY cnt DESC
""").fetchall()
print("TRANSACTIONS BY VOUTYPE:")
for r in tx_summary:
    print(" ", dict(r))

# Check latest ProductVariantBatches count & cost
batch_cnt = cur.execute("SELECT COUNT(*), SUM(CASE WHEN PurchaseCost>0 OR CostPrice>0 OR PurchaseRate>0 THEN 1 ELSE 0 END) FROM ProductVariantBatches").fetchone()
print("BATCHES:", tuple(batch_cnt))

# Compare against current products_catalog.json
cat = json.load(open('products_catalog.json', encoding='utf-8'))
cat_ids = {str(x.get('id')) for x in cat}
db_active = cur.execute("SELECT p.Id, p.Name, pv.Code, pv.SalesRate, pv.Mrp, pv.PurchaseCost, pv.PurchaseRate, pv.Margin FROM Products p JOIN ProductVariants pv ON pv.ProductId=p.Id WHERE p.IsActive=1").fetchall()
missing_in_cat = [dict(r) for r in db_active if str(r['Id']) not in cat_ids]
print("Active in DB:", len(db_active), "| Current catalog:", len(cat), "| New SKUs not in catalog:", len(missing_in_cat))
for m in missing_in_cat[:10]:
    print("  NEW SKU:", m)

conn.close()
