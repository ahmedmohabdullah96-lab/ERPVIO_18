# -*- coding: utf-8 -*-
"""
Generates ready-to-import Odoo CSV files (UTF-8 with BOM for Excel & Arabic support)
for the NEXA Multi-Store POS Demo Suite covering 4 verticals:
  1. Coffee & Bistro (كافيه ومطعم)
  2. Tech Store (متجر إلكترونيات)
  3. Mini-Market (سوبرماركت / بقالة)
  4. Fashion Boutique (أزياء وملابس)
Currency: EGP (الجنيه المصري)
"""
import csv
from pathlib import Path

OUT_DIR = Path(__file__).parent / "imports"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. POS Categories
pos_categories = [
    ("pos_cat_cafe", "Coffee & Bistro / كافيه ومطعم"),
    ("pos_cat_cafe_drinks", "Hot & Iced Drinks / مشروبات"),
    ("pos_cat_cafe_bakery", "Bakery & Desserts / مخبوزات وحلويات"),
    ("pos_cat_tech", "Tech Store / إلكترونيات وإكسسوارات"),
    ("pos_cat_market", "Mini-Market / سوبرماركت وبقالة"),
    ("pos_cat_fashion", "Fashion Boutique / أزياء وملابس"),
]

with (OUT_DIR / "01_pos_categories.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "name"])
    w.writerows(pos_categories)

# 2. Products (Odoo product.template import format)
# Columns: id, name, default_code, barcode, list_price, standard_price, available_in_pos, type, categ_id, pos_categ_ids, description_sale
products = [
    # Coffee & Bistro
    ("prod_cafe_01", "Iced Spanish Latte | سبانش لاتيه مثلج", "CAF-001", "6221000001011", 95.00, 32.00, "True", "consu", "All", "Hot & Iced Drinks / مشروبات", "Double shot espresso with chilled condensed milk and velvety cream."),
    ("prod_cafe_02", "Cappuccino Classic | كابتشينو كلاسيك", "CAF-002", "6221000001028", 75.00, 22.00, "True", "consu", "All", "Hot & Iced Drinks / مشروبات", "Rich espresso topped with micro-foamed fresh milk."),
    ("prod_cafe_03", "Matcha Latte | ماتشا لاتيه", "CAF-003", "6221000001035", 110.00, 42.00, "True", "consu", "All", "Hot & Iced Drinks / مشروبات", "Ceremonial grade Japanese matcha whisked with milk."),
    ("prod_cafe_04", "Butter Croissant | كرواسون زبدة", "CAF-004", "6221000001042", 55.00, 18.00, "True", "consu", "All", "Bakery & Desserts / مخبوزات وحلويات", "Freshly baked flaky French butter croissant."),
    ("prod_cafe_05", "San Sebastian Cheesecake | تشيز كيك سان سيباستيان", "CAF-005", "6221000001059", 125.00, 45.00, "True", "consu", "All", "Bakery & Desserts / مخبوزات وحلويات", "Creamy Basque burnt cheesecake slice with warm chocolate drizzle."),
    ("prod_cafe_06", "Turkish Coffee | قهوة تركي", "CAF-006", "6221000001066", 45.00, 10.00, "True", "consu", "All", "Hot & Iced Drinks / مشروبات", "Finely ground dark roast served traditional style."),

    # Tech Store
    ("prod_tech_01", "Wireless Headphones Pro | سماعات لاسلكية برو", "TCH-001", "6222000002018", 2850.00, 1950.00, "True", "consu", "All", "Tech Store / إلكترونيات وإكسسوارات", "Active Noise Cancellation, 40h battery, Bluetooth 5.3, 12-month warranty."),
    ("prod_tech_02", "Titanium Smartwatch X | ساعة ذكية تيتانيوم", "TCH-002", "6222000002025", 4200.00, 3100.00, "True", "consu", "All", "Tech Store / إلكترونيات وإكسسوارات", "AMOLED display, GPS, heart-rate sensor, water resistant 5ATM."),
    ("prod_tech_03", "GaN Fast Charger 65W | شاحن سريع 65 وات", "TCH-003", "6222000002032", 950.00, 580.00, "True", "consu", "All", "Tech Store / إلكترونيات وإكسسوارات", "Dual USB-C + USB-A compact GaN charger for laptop and phone."),
    ("prod_tech_04", "USB-C Braided Cable 2m | كابل تايب سي 2 متر", "TCH-004", "6222000002049", 290.00, 115.00, "True", "consu", "All", "Tech Store / إلكترونيات وإكسسوارات", "100W PD fast-charging nylon braided cable."),
    ("prod_tech_05", "Power Bank 20000mAh | باور بانك 20000 ملي أمبير", "TCH-005", "6222000002056", 1450.00, 960.00, "True", "consu", "All", "Tech Store / إلكترونيات وإكسسوارات", "Slim aluminum body with digital battery indicator and 22.5W output."),
    ("prod_tech_06", "Mechanical Keyboard | كيبورد ميكانيكال لاسلكي", "TCH-006", "6222000002063", 2150.00, 1420.00, "True", "consu", "All", "Tech Store / إلكترونيات وإكسسوارات", "Hot-swappable switches, Arabic/English keycaps, tri-mode connectivity."),

    # Mini-Market
    ("prod_mkt_01", "Arabica Coffee Beans 500g | بن أرابيكا 500 جم", "MKT-001", "6223000003015", 380.00, 265.00, "True", "consu", "All", "Mini-Market / سوبرماركت وبقالة", "Medium roast whole Arabica coffee beans in resealable kraft pouch."),
    ("prod_mkt_02", "Extra Virgin Olive Oil 500ml | زيت زيتون بكر 500 مل", "MKT-002", "6223000003022", 420.00, 310.00, "True", "consu", "All", "Mini-Market / سوبرماركت وبقالة", "Cold-pressed Mediterranean extra virgin olive oil."),
    ("prod_mkt_03", "Organic Honey Jar 500g | عسل نحل طبيعي 500 جم", "MKT-003", "6223000003039", 295.00, 195.00, "True", "consu", "All", "Mini-Market / سوبرماركت وبقالة", "100% pure clover blossom raw honey."),
    ("prod_mkt_04", "Mineral Water Pack (6x1.5L) | كرتونة مياه معدنية", "MKT-004", "6223000003046", 55.00, 38.00, "True", "consu", "All", "Mini-Market / سوبرماركت وبقالة", "Pack of 6 natural mineral water bottles 1.5L."),
    ("prod_mkt_05", "Dark Chocolate Bar 70% | شوكولاتة داكنة 70%", "MKT-005", "6223000003053", 85.00, 52.00, "True", "consu", "All", "Mini-Market / سوبرماركت وبقالة", "Belgian 70% cocoa dark chocolate bar 100g."),
    ("prod_mkt_06", "Basmati Rice 1kg | أرز بسمتي هندي 1 كجم", "MKT-006", "6223000003060", 115.00, 82.00, "True", "consu", "All", "Mini-Market / سوبرماركت وبقالة", "Extra long grain aged basmati rice."),

    # Fashion Boutique
    ("prod_fsh_01", "Camel Cotton Overshirt | جاكيت أوفر شيرت كاميل", "FSH-001", "6224000004012", 1450.00, 780.00, "True", "consu", "All", "Fashion Boutique / أزياء وملابس", "Tailored 100% heavyweight cotton overshirt, regular fit."),
    ("prod_fsh_02", "Minimal Leather Sneakers | سنيكرز جلد أبيض وساند", "FSH-002", "6224000004029", 1850.00, 1020.00, "True", "consu", "All", "Fashion Boutique / أزياء وملابس", "Full-grain leather & suede casual sneakers with cushioned sole."),
    ("prod_fsh_03", "Linen Summer Shirt | قميص كتان صيفي", "FSH-003", "6224000004036", 890.00, 440.00, "True", "consu", "All", "Fashion Boutique / أزياء وملابس", "Breathable natural linen button-down shirt."),
    ("prod_fsh_04", "Classic Slim Chinos | بنطلون شينو كلاسيك", "FSH-004", "6224000004043", 980.00, 510.00, "True", "consu", "All", "Fashion Boutique / أزياء وملابس", "Stretch cotton twill slim-fit chino trousers."),
    ("prod_fsh_05", "Leather Crossbody Bag | شنطة كروس جلد طبيعي", "FSH-005", "6224000004050", 1650.00, 890.00, "True", "consu", "All", "Fashion Boutique / أزياء وملابس", "Handcrafted genuine leather everyday crossbody bag."),
    ("prod_fsh_06", "Cotton Essential T-Shirt | تيشيرت قطن مصري", "FSH-006", "6224000004067", 450.00, 195.00, "True", "consu", "All", "Fashion Boutique / أزياء وملابس", "240gsm combed Egyptian cotton crew-neck tee."),
]

with (OUT_DIR / "02_products_all_stores.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "name", "default_code", "barcode", "list_price", "standard_price", "available_in_pos", "type", "categ_id", "pos_categ_ids", "description_sale"])
    w.writerows(products)

# 3. Customers & Suppliers (res.partner)
partners = [
    ("cust_01", "Ahmed Hassan | أحمد حسن", "ahmed.hassan@demo.eg", "+201001112233", "Cairo", "EG", 1, 0),
    ("cust_02", "Sara El-Sayed | سارة السيد", "sara.sayed@demo.eg", "+201002223344", "Alexandria", "EG", 1, 0),
    ("cust_03", "Omar Khaled | عمر خالد", "omar.khaled@demo.eg", "+201003334455", "Giza", "EG", 1, 0),
    ("cust_04", "Mona Abdelrahman | منى عبدالرحمن", "mona.a@demo.eg", "+201004445566", "New Cairo", "EG", 1, 0),
    ("cust_05", "Youssef Mahmoud | يوسف محمود", "youssef.m@demo.eg", "+201005556677", "Maadi", "EG", 1, 0),
    ("supp_01", "Nile Roasters Co. | شركة النيل للتحميص", "orders@nileroasters.eg", "+20225551100", "Cairo", "EG", 0, 1),
    ("supp_02", "Delta Tech Distribution | دلتا للتوزيع التقني", "b2b@deltatech.eg", "+20225552200", "Cairo", "EG", 0, 1),
    ("supp_03", "El-Nour Food Imports | النور للاستيراد الغذائي", "sales@elnourfood.eg", "+20345553300", "Alexandria", "EG", 0, 1),
    ("supp_04", "Cairo Apparel Factory | مصنع القاهرة للملابس", "supply@cairoapparel.eg", "+20225554400", "10th of Ramadan", "EG", 0, 1),
]

with (OUT_DIR / "03_customers_and_suppliers.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "name", "email", "phone", "city", "country_id/code", "customer_rank", "supplier_rank"])
    w.writerows(partners)

print(f"Generated 3 CSV files in {OUT_DIR}")
print(f"  - 01_pos_categories.csv: {len(pos_categories)} categories")
print(f"  - 02_products_all_stores.csv: {len(products)} products across 4 verticals")
print(f"  - 03_customers_and_suppliers.csv: {len(partners)} partners")
