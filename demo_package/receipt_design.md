# NEXA POS — دليل تصميم الإيصال الحراري (80mm Thermal Receipt)

## التصميم المقترح (HTML / QWeb / CSS جاهز للدمج في Odoo)
يمكنك استخدام هذا التصميم كمرجع لملف `pos_receipt_custom.xml` أو لصقه داخل موديول مخصص لـ Odoo POS لتظهر الفاتورة باسم وشعار المتجر وبالتنسيق العربي/الإنجليزي الاحترافي:

```xml
<templates id="template" xml:space="preserve">
    <t t-name="nexa_pos_receipt.ReceiptHeader" t-inherit="point_of_sale.ReceiptHeader" t-inherit-mode="extension">
        <xpath expr="//div[hasclass('pos-receipt-contact')]" position="replace">
            <div class="nexa-receipt-header" style="text-align:center; font-family:'Cairo','Segoe UI',sans-serif; border-bottom:2px dashed #0f766e; padding-bottom:8px; margin-bottom:8px;">
                <h2 style="margin:4px 0 2px; font-size:18px; color:#0f766e; letter-spacing:1px;">NEXA RETAIL GROUP</h2>
                <div style="font-size:12px; color:#334155;">مجموعة نيكسا للتجزئة ونقاط البيع</div>
                <div style="font-size:11px; color:#64748b; margin-top:4px;">
                    <span>Branch / الفرع: <t t-esc="props.data.company.name"/></span><br/>
                    <span>Cairo, Egypt — القاهرة، مصر</span><br/>
                    <span>Hotline / الخط الساخن: 19999</span><br/>
                    <span>Tax ID / الرقم الضريبي: 100-200-300</span>
                </div>
            </div>
        </xpath>
    </t>
</templates>
```

## بيانات التذييل (Receipt Footer)
تُضاف مباشرة من **Point of Sale → Configuration → Point of Sale → Bills & Receipts → Footer**:
```
Thank you for shopping with NEXA!
شكراً لتسوقكم معنا!
Exchange & return within 14 days with original receipt.
الاستبدال والاسترجاع خلال 14 يوماً بأصل الفاتورة.
Instagram / WhatsApp: @nexa.pos.eg
```
