# ERPVIO_18 — NEXA Odoo 18 Custom POS Suite

Complete suite of custom Odoo 18.0 Community Edition POS addons, themes, dual-screen workflows, and demo assets built for multi-store retail & hospitality demonstrations.

## Custom Odoo 18 Addons

| Addon | Route / Location | Description |
|---|---|---|
| `nexa_modern_pos_screen` | `/nexa/pos` | Modern SaaS all-in-one POS screen (live clock, store switcher, category pills, 5-column product grid, qty steppers, 3×3 action grid, payment cards, receipt print) |
| `nexa_kitchen_display` | `/nexa/kitchen` | Real-time Kitchen Display System (KDS) synced every 3 seconds with Odoo POS Restaurant orders, color-coded timers, status workflow & sound chime |
| `nexa_fashion_queue` | `/nexa/fashion/order` & `/nexa/fashion/cashier` | Dual-screen clothing store workflow: barcode order entry issuing ticket numbers (no payment) + cashier pickup/payment by ticket # with 1-page A4 branded invoice |
| `nexa_pos_modern_ui` | Native Odoo POS | 4 switchable POS UI themes (`Premium Dark Mode`, `Arabic RTL`, `Restaurant & Floor Plan`, `Minimalist iOS`) with luxury dining tables & floor styling |
| `nexa_pos_receipt` | Native Odoo POS | Branded, structured 80mm thermal receipt CSS styling (`#0f766e` emerald + `#d97706` gold, RTL-safe bilingual footer) |

## Demo Package (`demo_package/`)
- `imports/` — UTF-8-SIG (Excel & Arabic ready) CSV files for POS categories, 28 products across 5 verticals, customers & suppliers
- `assets/` — Brand logo (`NEXA POS`), studio product photography, and restaurant floor-plan backgrounds
- `dashboard.html` — Interactive multi-store executive demo dashboard & live 80mm receipt preview
- `invoice_design.html` — Print-ready structured bilingual A4 tax invoice template
- `receipt_design.md` — 80mm thermal receipt QWeb/HTML reference
- `troubleshooting_playbook.md` — Real-world Odoo POS troubleshooting guide & Go-Live checklist

## Installation
1. Copy the `nexa_*` folders into your Odoo 18 `addons_path` (e.g. `custom_ad/`).
2. Restart the Odoo server.
3. Enable Developer Mode (`?debug=1`), go to **Apps → Update Apps List → Update**.
4. Remove the `Apps` filter, search `nexa_`, and click **Activate** on the desired modules.
