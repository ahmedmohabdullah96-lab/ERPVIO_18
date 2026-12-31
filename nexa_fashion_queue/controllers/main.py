# -*- coding: utf-8 -*-
from odoo import http, fields
from odoo.http import request


ORDER_HTML = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NEXA Fashion — شاشة تسجيل الأوردر بالباركود</title>
  <style>
    :root {
      --primary: #0f766e;
      --primary-dark: #115e59;
      --accent: #d97706;
      --bg: #f1f5f9;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #64748b;
      --border: #e2e8f0;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: "Cairo", "Segoe UI", Tahoma, sans-serif; background: var(--bg); color: var(--text); min-height: 100vh; }

    .topbar {
      background: linear-gradient(90deg, #0f172a 0%, #0f766e 100%);
      color: #fff; padding: 14px 24px;
      display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px;
      border-bottom: 3px solid var(--accent);
    }
    .topbar h1 { font-size: 19px; font-weight: 800; }
    .topbar p { font-size: 12px; color: #ccfbf1; }
    .nav-btn {
      background: rgba(255,255,255,0.14); color: #fff; border: 1px solid rgba(255,255,255,0.3);
      padding: 8px 14px; border-radius: 10px; text-decoration: none; font-weight: 700; font-size: 12.5px;
    }
    .nav-btn:hover { background: var(--accent); border-color: var(--accent); }

    .layout {
      max-width: 1400px; margin: 20px auto; padding: 0 20px 40px;
      display: grid; grid-template-columns: 1fr 410px; gap: 20px; align-items: start;
    }
    @media (max-width: 1024px) { .layout { grid-template-columns: 1fr; } }

    .panel {
      background: var(--card); border: 1px solid var(--border);
      border-radius: 16px; padding: 18px;
      box-shadow: 0 10px 26px rgba(15,23,42,0.06);
    }

    /* Barcode Box */
    .scan-box {
      display: flex; gap: 10px; margin-bottom: 16px;
      background: #f0fdfa; border: 2px solid #14b8a6; border-radius: 14px; padding: 12px;
    }
    .scan-box input {
      flex: 1; border: none; background: transparent; outline: none;
      font-size: 18px; font-weight: 800; color: var(--text); direction: ltr;
    }
    .scan-btn {
      background: var(--primary); color: #fff; border: none; padding: 10px 20px;
      border-radius: 10px; font-weight: 800; font-size: 14px; cursor: pointer;
    }
    .scan-msg { font-size: 12.5px; font-weight: 700; margin-bottom: 12px; min-height: 18px; }
    .scan-msg.ok { color: #059669; }
    .scan-msg.err { color: #dc2626; }

    /* Product Cards */
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 14px; }
    .p-card {
      border: 1px solid var(--border); border-radius: 14px; overflow: hidden;
      background: #fff; cursor: pointer; transition: all 0.15s;
    }
    .p-card:hover { transform: translateY(-3px); border-color: var(--primary); box-shadow: 0 10px 20px rgba(15,23,42,0.09); }
    .p-img { width: 100%; height: 140px; object-fit: cover; background: #f8fafc; display: block; }
    .p-body { padding: 10px; }
    .p-name { font-size: 13px; font-weight: 800; margin-bottom: 3px; line-height: 1.3; }
    .p-code { font-size: 10.5px; color: var(--muted); font-family: monospace; direction: ltr; margin-bottom: 6px; }
    .p-price { font-size: 15px; font-weight: 800; color: var(--primary); }

    /* Cart Panel */
    .cart-panel { position: sticky; top: 18px; }
    .panel-title { font-size: 16px; font-weight: 800; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center; }
    .badge-info { font-size: 11px; background: #fef3c7; color: #92400e; padding: 3px 9px; border-radius: 999px; font-weight: 800; }
    .cust-row { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 12px; }
    .cust-row input {
      border: 1px solid var(--border); border-radius: 9px; padding: 8px 10px; font-size: 12.5px; width: 100%;
    }
    .cart-list { max-height: 300px; overflow-y: auto; border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); margin-bottom: 12px; }
    .c-item {
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      padding: 9px 4px; border-bottom: 1px dashed var(--border);
    }
    .c-item:last-child { border-bottom: none; }
    .c-name { font-size: 12.5px; font-weight: 700; }
    .c-sub { font-size: 11px; color: var(--muted); }
    .qty-ctrl { display: flex; align-items: center; gap: 5px; }
    .qty-btn {
      width: 26px; height: 26px; border: 1px solid var(--border); background: #f8fafc;
      border-radius: 6px; font-weight: 800; cursor: pointer;
    }
    .totals { font-size: 13px; margin-bottom: 12px; }
    .t-row { display: flex; justify-content: space-between; padding: 3px 0; }
    .t-row.grand { font-size: 17px; font-weight: 800; color: var(--primary); border-top: 2px solid var(--primary); padding-top: 8px; margin-top: 6px; }
    .submit-btn {
      width: 100%; border: none; background: var(--primary); color: #fff;
      padding: 13px; border-radius: 12px; font-size: 15px; font-weight: 800; cursor: pointer;
      box-shadow: 0 8px 18px rgba(15,118,110,0.28);
    }
    .submit-btn:hover { background: var(--primary-dark); }
    .submit-btn:disabled { opacity: 0.5; cursor: not-allowed; }
    .note-box {
      margin-top: 10px; background: #fffbeb; border: 1px solid #fde68a; border-radius: 9px;
      padding: 8px 10px; font-size: 11.5px; color: #92400e; text-align: center; font-weight: 700;
    }

    /* Ticket Modal */
    .modal-bg {
      display: none; position: fixed; inset: 0; background: rgba(15,23,42,0.72);
      z-index: 50; align-items: center; justify-content: center; padding: 20px;
    }
    .modal-bg.open { display: flex; }
    .ticket-card {
      background: #fff; border-radius: 18px; width: 100%; max-width: 390px; padding: 24px;
      text-align: center; border-top: 8px solid var(--primary); border-bottom: 6px solid var(--accent);
      box-shadow: 0 24px 50px rgba(0,0,0,0.35);
    }
    .ticket-num {
      font-size: 56px; font-weight: 900; color: var(--primary); background: #f0fdfa;
      border: 2px dashed var(--primary); border-radius: 14px; padding: 10px; margin: 12px 0;
      letter-spacing: 3px; direction: ltr;
    }
    .m-actions { display: flex; gap: 10px; margin-top: 16px; }
    .m-btn { flex: 1; padding: 10px; border-radius: 10px; border: none; font-weight: 800; cursor: pointer; font-size: 13.5px; }
    .m-print { background: #0f172a; color: #fff; }
    .m-new { background: var(--primary); color: #fff; }

    @media print {
      body * { visibility: hidden !important; }
      #ticketModal, #ticketModal * { visibility: visible !important; }
      #ticketModal { position: static !important; background: #fff !important; }
      .m-actions { display: none !important; }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div>
      <h1>🏷️ NEXA Fashion — شاشة تسجيل الأوردر بالباركود (صالة المبيعات)</h1>
      <p>إدخال الأصناف وإصدار رقم للعميل فقط — الدفع يتم عند شاشة الكاشير</p>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a href="/nexa/fashion/cashier" class="nav-btn">💳 شاشة الكاشير (الدفع بالرقم)</a>
      <a href="/odoo/point-of-sale" class="nav-btn">← الرئيسية POS</a>
    </div>
  </header>

  <main class="layout">
    <section class="panel">
      <div class="scan-box">
        <span style="font-size:22px;">🔍</span>
        <input id="barcodeInput" type="text" placeholder="امسح الباركود أو اكتب الكود واضغط Enter (مثال: 6224000004012)" autofocus />
        <button class="scan-btn" id="scanAddBtn">إضافة</button>
      </div>
      <div id="scanMsg" class="scan-msg"></div>
      <div class="grid" id="productGrid"></div>
    </section>

    <aside class="panel cart-panel">
      <div class="panel-title">
        <span>سلة الطلب الجديد</span>
        <span class="badge-info">بدون دفع هنا</span>
      </div>
      <div class="cust-row">
        <input id="custName" type="text" placeholder="اسم العميل (اختياري)" />
        <input id="custPhone" type="text" placeholder="رقم الموبايل (اختياري)" dir="ltr" />
      </div>
      <div class="cart-list" id="cartList">
        <div style="text-align:center;color:#94a3b8;padding:24px 0;font-size:13px;">امسح باركود أي منتج للبدء</div>
      </div>
      <div class="totals">
        <div class="t-row"><span>المجموع الفرعي</span><span id="subVal">0.00 ج.م</span></div>
        <div class="t-row"><span>ضريبة القيمة المضافة 14%</span><span id="taxVal">0.00 ج.م</span></div>
        <div class="t-row grand"><span>الإجمالي المطلوب بالكاشير</span><span id="totVal">0.00 ج.م</span></div>
      </div>
      <button class="submit-btn" id="submitBtn" disabled>🎫 إصدار رقم الأوردر وإرسال للكاشير</button>
      <div class="note-box">⚠️ يتوجه العميل برقم الأوردر إلى الكاشير لإتمام الدفع واستلام الفاتورة</div>
    </aside>
  </main>

  <div class="modal-bg" id="ticketModal">
    <div class="ticket-card">
      <div style="font-size:13px;font-weight:800;color:#d97706;">NEXA FASHION BOUTIQUE</div>
      <div style="font-size:17px;font-weight:800;margin-top:4px;">رقم طلبك للاستلام عند الكاشير</div>
      <div class="ticket-num" id="issuedNum">#----</div>
      <div style="font-size:14px;font-weight:700;color:#334155;" id="issuedTotal"></div>
      <div style="font-size:12px;color:#64748b;margin-top:6px;">يرجى التوجه بهذا الرقم إلى الكاشير لإتمام الدفع</div>
      <div class="m-actions">
        <button class="m-btn m-print" onclick="window.print()">🖨️ طباعة الرقم</button>
        <button class="m-btn m-new" id="newOrderBtn">✓ طلب جديد</button>
      </div>
    </div>
  </div>

  <script>
    let products = [];
    let cart = [];

    function beep(ok = true) {
      try {
        const ctx = new (window.AudioContext || window.webkitAudioContext)();
        const o = ctx.createOscillator(), g = ctx.createGain();
        o.frequency.value = ok ? 920 : 260;
        g.gain.setValueAtTime(0.15, ctx.currentTime);
        g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.14);
        o.connect(g); g.connect(ctx.destination);
        o.start(); o.stop(ctx.currentTime + 0.14);
      } catch (e) {}
    }

    async function rpc(url, params) {
      const res = await fetch(url, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: params || {} })
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error.message || 'RPC Error');
      return data.result;
    }

    function escapeHtml(s) {
      return String(s || '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
    }

    async function loadProducts() {
      const res = await rpc('/nexa/fashion/products', {});
      products = res.products || [];
      document.getElementById('productGrid').innerHTML = products.map(p => `
        <div class="p-card" onclick="addProduct(${p.id})">
          <img class="p-img" src="${p.image_url}" alt="${escapeHtml(p.name)}" onerror="this.style.visibility='hidden'" />
          <div class="p-body">
            <div class="p-name">${escapeHtml(p.name)}</div>
            <div class="p-code">${escapeHtml(p.barcode || p.default_code || '')}</div>
            <div class="p-price">${Number(p.price).toLocaleString('en-US', {minimumFractionDigits:2})} ج.م</div>
          </div>
        </div>
      `).join('');
    }

    function showMsg(text, ok) {
      const el = document.getElementById('scanMsg');
      el.textContent = text;
      el.className = 'scan-msg ' + (ok ? 'ok' : 'err');
    }

    function addProduct(id) {
      const p = products.find(x => x.id === id);
      if (!p) return;
      const ex = cart.find(i => i.product_id === p.id);
      if (ex) ex.qty += 1;
      else cart.push({ product_id: p.id, name: p.name, barcode: p.barcode || '', price: p.price, qty: 1 });
      beep(true);
      showMsg(`✓ تمت إضافة: ${p.name}`, true);
      renderCart();
      document.getElementById('barcodeInput').focus();
    }

    function handleScan() {
      const inp = document.getElementById('barcodeInput');
      const code = (inp.value || '').trim();
      if (!code) return;
      const p = products.find(x =>
        (x.barcode && x.barcode.trim() === code) ||
        (x.default_code && x.default_code.trim().toLowerCase() === code.toLowerCase()) ||
        x.name.toLowerCase().includes(code.toLowerCase())
      );
      if (p) {
        addProduct(p.id);
        inp.value = '';
      } else {
        beep(false);
        showMsg(`✗ لم يتم العثور على منتج بالباركود: ${code}`, false);
        inp.select();
      }
    }

    function changeQty(idx, delta) {
      cart[idx].qty += delta;
      if (cart[idx].qty <= 0) cart.splice(idx, 1);
      renderCart();
    }

    function renderCart() {
      const list = document.getElementById('cartList');
      if (!cart.length) {
        list.innerHTML = '<div style="text-align:center;color:#94a3b8;padding:24px 0;font-size:13px;">امسح باركود أي منتج للبدء</div>';
      } else {
        list.innerHTML = cart.map((i, idx) => `
          <div class="c-item">
            <div>
              <div class="c-name">${escapeHtml(i.name)}</div>
              <div class="c-sub">${i.price.toFixed(2)} × ${i.qty} = ${(i.price*i.qty).toFixed(2)} ج.م</div>
            </div>
            <div class="qty-ctrl">
              <button class="qty-btn" onclick="changeQty(${idx}, -1)">-</button>
              <strong style="min-width:18px;text-align:center;">${i.qty}</strong>
              <button class="qty-btn" onclick="changeQty(${idx}, 1)">+</button>
            </div>
          </div>
        `).join('');
      }
      const sub = cart.reduce((s, i) => s + i.price * i.qty, 0);
      const tax = Math.round(sub * 0.14 * 100) / 100;
      const tot = sub + tax;
      document.getElementById('subVal').textContent = sub.toFixed(2) + ' ج.م';
      document.getElementById('taxVal').textContent = tax.toFixed(2) + ' ج.م';
      document.getElementById('totVal').textContent = tot.toFixed(2) + ' ج.م';
      document.getElementById('submitBtn').disabled = !cart.length;
    }

    async function submitOrder() {
      if (!cart.length) return;
      const btn = document.getElementById('submitBtn');
      btn.disabled = true;
      try {
        const res = await rpc('/nexa/fashion/create_order', {
          customer_name: document.getElementById('custName').value || 'Walk-in Customer',
          customer_phone: document.getElementById('custPhone').value || '',
          lines: cart.map(i => ({ product_id: i.product_id, qty: i.qty }))
        });
        if (!res.ok) throw new Error(res.error || 'Failed');
        document.getElementById('issuedNum').textContent = '#' + res.ticket;
        document.getElementById('issuedTotal').textContent = `الإجمالي عند الكاشير: ${Number(res.amount_total).toFixed(2)} ج.م`;
        document.getElementById('ticketModal').classList.add('open');
        cart = [];
        document.getElementById('custName').value = '';
        document.getElementById('custPhone').value = '';
        renderCart();
      } catch (e) {
        alert('تعذر حفظ الطلب: ' + e.message);
        btn.disabled = false;
      }
    }

    document.getElementById('barcodeInput').addEventListener('keydown', e => {
      if (e.key === 'Enter') { e.preventDefault(); handleScan(); }
    });
    document.getElementById('scanAddBtn').addEventListener('click', handleScan);
    document.getElementById('submitBtn').addEventListener('click', submitOrder);
    document.getElementById('newOrderBtn').addEventListener('click', () => {
      document.getElementById('ticketModal').classList.remove('open');
      document.getElementById('barcodeInput').focus();
    });

    loadProducts();
  </script>
</body>
</html>
"""


CASHIER_HTML = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NEXA Fashion — شاشة الكاشير (الاستلام بالرقم والدفع)</title>
  <style>
    :root {
      --primary: #0f766e;
      --accent: #d97706;
      --bg: #0f172a;
      --panel: #ffffff;
      --text: #0f172a;
      --muted: #64748b;
      --border: #e2e8f0;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: "Cairo", "Segoe UI", Tahoma, sans-serif; background: #f1f5f9; color: var(--text); min-height: 100vh; }

    .topbar {
      background: linear-gradient(90deg, #0f172a 0%, #115e59 100%);
      color: #fff; padding: 14px 24px;
      display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px;
      border-bottom: 3px solid var(--accent);
    }
    .topbar h1 { font-size: 19px; font-weight: 800; }
    .topbar p { font-size: 12px; color: #ccfbf1; }
    .nav-btn {
      background: rgba(255,255,255,0.14); color: #fff; border: 1px solid rgba(255,255,255,0.3);
      padding: 8px 14px; border-radius: 10px; text-decoration: none; font-weight: 700; font-size: 12.5px;
    }
    .nav-btn:hover { background: var(--accent); border-color: var(--accent); }

    .layout {
      max-width: 1360px; margin: 20px auto; padding: 0 20px 40px;
      display: grid; grid-template-columns: 340px 1fr; gap: 20px; align-items: start;
    }
    @media (max-width: 960px) { .layout { grid-template-columns: 1fr; } }

    .panel {
      background: var(--panel); border: 1px solid var(--border);
      border-radius: 16px; padding: 18px;
      box-shadow: 0 10px 26px rgba(15,23,42,0.06);
    }
    .lookup-box {
      display: flex; gap: 10px; margin-bottom: 18px;
      background: #f0fdfa; border: 2px solid var(--primary); border-radius: 14px; padding: 12px;
    }
    .lookup-box input {
      flex: 1; border: none; background: transparent; outline: none;
      font-size: 22px; font-weight: 900; color: var(--primary); direction: ltr; letter-spacing: 2px;
    }
    .lookup-btn {
      background: var(--primary); color: #fff; border: none; padding: 10px 24px;
      border-radius: 10px; font-size: 15px; font-weight: 800; cursor: pointer;
    }

    .q-title { font-size: 15px; font-weight: 800; margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center; }
    .q-item {
      border: 1px solid var(--border); border-right: 5px solid var(--accent);
      border-radius: 12px; padding: 11px 12px; margin-bottom: 10px; cursor: pointer;
      background: #fffbeb; transition: all 0.15s;
    }
    .q-item:hover { transform: translateX(-3px); border-color: var(--primary); background: #f0fdfa; }
    .q-num { font-size: 18px; font-weight: 900; color: var(--primary); direction: ltr; display: inline-block; }
    .q-meta { font-size: 11.5px; color: var(--muted); margin-top: 2px; }
    .q-tot { font-size: 14px; font-weight: 800; color: var(--text); float: left; }

    .order-card { border: 1px solid var(--border); border-radius: 14px; overflow: hidden; }
    .o-head {
      background: #f8fafc; padding: 14px 18px; border-bottom: 1px solid var(--border);
      display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;
    }
    .o-ticket { font-size: 28px; font-weight: 900; color: var(--primary); direction: ltr; }
    .status-pill {
      padding: 4px 12px; border-radius: 999px; font-size: 12px; font-weight: 800;
    }
    .status-pill.waiting { background: #fef3c7; color: #92400e; }
    .status-pill.paid { background: #d1fae5; color: #065f46; }

    table { width: 100%; border-collapse: collapse; font-size: 13px; }
    th { background: var(--primary); color: #fff; padding: 9px 12px; text-align: center; }
    th:first-child { text-align: right; }
    td { padding: 10px 12px; border-bottom: 1px solid var(--border); text-align: center; }
    td:first-child { text-align: right; font-weight: 700; }

    .pay-area { padding: 18px; background: #f8fafc; border-top: 1px solid var(--border); }
    .methods { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 12px 0; }
    .m-choice {
      border: 2px solid var(--border); background: #fff; border-radius: 12px; padding: 12px;
      text-align: center; font-weight: 800; cursor: pointer; font-size: 14px;
    }
    .m-choice.active { border-color: var(--primary); background: #f0fdfa; color: var(--primary); }
    .cash-row { display: flex; gap: 12px; align-items: center; margin-bottom: 12px; flex-wrap: wrap; }
    .cash-row input {
      width: 180px; padding: 9px 12px; border: 2px solid var(--border); border-radius: 10px;
      font-size: 16px; font-weight: 800; direction: ltr;
    }
    .change-box { font-size: 16px; font-weight: 800; color: #059669; }
    .pay-btn {
      width: 100%; border: none; background: #059669; color: #fff;
      padding: 14px; border-radius: 12px; font-size: 16px; font-weight: 800; cursor: pointer;
    }
    .pay-btn:hover { background: #047857; }
    .print-btn {
      margin-top: 10px; width: 100%; border: 2px solid var(--primary); background: #fff; color: var(--primary);
      padding: 10px; border-radius: 10px; font-size: 14px; font-weight: 800; cursor: pointer;
    }
    .totals-box { max-width: 340px; margin-right: auto; margin-bottom: 12px; }
    .t-line { display: flex; justify-content: space-between; padding: 4px 0; font-size: 13.5px; }
    .t-line.grand { font-size: 20px; font-weight: 900; color: var(--primary); border-top: 2px solid var(--primary); padding-top: 8px; margin-top: 4px; }

    /* Dedicated Branded Print-Only Invoice */
    #printInvoice { display: none; }

    @media print {
      @page { size: A4 portrait; margin: 10mm; }
      body { background: #fff !important; color: #0f172a !important; }
      .topbar, .layout, .no-print { display: none !important; }
      #printInvoice {
        display: block !important;
        width: 100%;
        font-family: "Cairo", "Segoe UI", Tahoma, sans-serif;
        border: 1px solid #cbd5e1;
        border-top: 8px solid #0f766e;
        border-bottom: 5px solid #d97706;
        border-radius: 10px;
        padding: 18px 22px;
        background: #fff;
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
      }
      .pi-head {
        display: flex; justify-content: space-between; align-items: center;
        border-bottom: 2px solid #0f766e; padding-bottom: 12px; margin-bottom: 14px;
      }
      .pi-brand { display: flex; align-items: center; gap: 12px; }
      .pi-brand img {
        width: 64px; height: 64px; object-fit: contain;
        border: 1px solid #e2e8f0; border-radius: 10px; padding: 4px;
      }
      .pi-brand h2 { font-size: 20px; font-weight: 800; color: #0f766e; margin: 0; }
      .pi-brand div.sub { font-size: 11.5px; color: #475569; }
      .pi-title {
        text-align: left; background: #f0fdfa; border: 1px solid #99f6e4;
        border-right: 4px solid #d97706; border-radius: 8px; padding: 8px 14px;
      }
      .pi-title .ar { font-size: 18px; font-weight: 800; color: #0f766e; }
      .pi-title .en { font-size: 10.5px; font-weight: 700; color: #d97706; letter-spacing: 1px; }
      .pi-title .num { font-size: 16px; font-weight: 900; color: #0f172a; direction: ltr; margin-top: 2px; }

      .pi-info {
        display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 14px;
      }
      .pi-box { border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; }
      .pi-box-h {
        background: #f1f5f9; border-bottom: 1px solid #cbd5e1; padding: 5px 10px;
        font-size: 11px; font-weight: 800; color: #0f766e;
      }
      .pi-box-b { padding: 8px 10px; font-size: 11.5px; line-height: 1.7; }
      .pi-kv { display: flex; justify-content: space-between; border-bottom: 1px dashed #e2e8f0; }
      .pi-kv:last-child { border-bottom: none; }

      .pi-table { width: 100%; border-collapse: collapse; margin-bottom: 14px; font-size: 11.5px; }
      .pi-table th {
        background: #0f766e; color: #fff; border: 1px solid #0d9488;
        padding: 7px 8px; text-align: center;
      }
      .pi-table th:nth-child(2) { text-align: right; }
      .pi-table td { border: 1px solid #cbd5e1; padding: 7px 8px; text-align: center; }
      .pi-table td:nth-child(2) { text-align: right; font-weight: 700; }
      .pi-table tr:nth-child(even) td { background: #f8fafc; }

      .pi-summary { display: grid; grid-template-columns: 1fr 290px; gap: 14px; align-items: start; margin-bottom: 14px; }
      .pi-note {
        border: 1px solid #fcd34d; background: #fffbeb; border-right: 4px solid #d97706;
        border-radius: 8px; padding: 10px 12px; font-size: 11.5px; color: #78350f;
      }
      .pi-totals { width: 100%; border-collapse: collapse; font-size: 12px; }
      .pi-totals td { border: 1px solid #cbd5e1; padding: 6px 10px; }
      .pi-totals td.lbl { background: #f8fafc; font-weight: 700; color: #475569; }
      .pi-totals td.val { text-align: left; font-weight: 800; direction: ltr; }
      .pi-totals tr.grand td { background: #0f766e; color: #fff; font-size: 14px; border-color: #0f766e; }

      .pi-sign {
        display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 14px 0 12px;
      }
      .pi-sign div {
        border: 1px dashed #94a3b8; border-radius: 6px; padding: 8px;
        text-align: center; height: 60px; font-size: 10.5px; color: #475569;
        display: flex; flex-direction: column; justify-content: space-between;
      }
      .pi-foot {
        border-top: 2px solid #0f766e; padding-top: 8px; text-align: center;
        font-size: 10.5px; color: #475569;
      }
      .pi-paid-badge {
        display: inline-block; background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7;
        padding: 1px 10px; border-radius: 999px; font-weight: 800; font-size: 11px;
      }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div>
      <h1>💳 NEXA Fashion — شاشة الكاشير (الاستلام بالرقم والدفع فقط)</h1>
      <p>أدخل رقم الطلب لاستدعاء الأصناف وإتمام الدفع وإصدار الفاتورة</p>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a href="/nexa/fashion/order" class="nav-btn">🏷️ شاشة تسجيل الطلبات بالباركود</a>
      <a href="/odoo/point-of-sale" class="nav-btn">← الرئيسية POS</a>
    </div>
  </header>

  <main class="layout">
    <aside class="panel">
      <div class="q-title">
        <span>طلبات بانتظار الدفع</span>
        <span id="qCount" style="background:#fef3c7;color:#92400e;padding:2px 10px;border-radius:999px;font-size:12px;">0</span>
      </div>
      <div id="waitingList"></div>
    </aside>

    <section class="panel">
      <div class="lookup-box">
        <input id="ticketInput" type="text" placeholder="أدخل رقم الطلب (مثال: 1001)" autofocus />
        <button class="lookup-btn" id="lookupBtn">🔍 استلام الطلب</button>
      </div>
      <div id="orderArea">
        <div style="text-align:center;color:#94a3b8;padding:60px 20px;">
          <div style="font-size:48px;margin-bottom:8px;">🧾</div>
          <h2>أدخل رقم الطلب أو اختره من قائمة الانتظار</h2>
        </div>
      </div>
    </section>
  </main>

  <div id="printInvoice"></div>

  <script>
    let currentOrder = null;
    let selectedMethod = 'cash';

    async function rpc(url, params) {
      const res = await fetch(url, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: params || {} })
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error.message || 'RPC Error');
      return data.result;
    }

    function escapeHtml(s) {
      return String(s || '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
    }

    async function loadWaiting() {
      try {
        const res = await rpc('/nexa/fashion/waiting_orders', {});
        const orders = res.orders || [];
        document.getElementById('qCount').textContent = orders.length;
        const el = document.getElementById('waitingList');
        if (!orders.length) {
          el.innerHTML = '<div style="text-align:center;color:#94a3b8;padding:24px 0;font-size:13px;">لا توجد طلبات بانتظار الدفع</div>';
          return;
        }
        el.innerHTML = orders.map(o => `
          <div class="q-item" onclick="findOrder('${escapeHtml(o.ticket)}')">
            <span class="q-tot">${Number(o.amount_total).toFixed(2)} ج.م</span>
            <div class="q-num">#${escapeHtml(o.ticket)}</div>
            <div class="q-meta">${escapeHtml(o.customer_name)} • ${o.item_count} أصناف • ${escapeHtml(o.time_str)}</div>
          </div>
        `).join('');
      } catch (e) {}
    }

    async function findOrder(ticketOverride) {
      const ticket = (ticketOverride || document.getElementById('ticketInput').value || '').replace('#','').trim();
      if (!ticket) return;
      document.getElementById('ticketInput').value = ticket;
      const res = await rpc('/nexa/fashion/find_order', { ticket });
      if (!res.ok) {
        document.getElementById('orderArea').innerHTML = `<div style="text-align:center;color:#dc2626;padding:40px;font-weight:800;">✗ لا يوجد طلب بالرقم #${escapeHtml(ticket)}</div>`;
        currentOrder = null;
        return;
      }
      currentOrder = res.order;
      selectedMethod = currentOrder.payment_method || 'cash';
      renderOrder();
    }

    function selectMethod(m) {
      selectedMethod = m;
      renderOrder();
    }

    function calcChange() {
      if (!currentOrder) return;
      const val = parseFloat(document.getElementById('tenderedInput')?.value || '0') || 0;
      const diff = val - currentOrder.amount_total;
      const el = document.getElementById('changeVal');
      if (el) {
        el.textContent = diff >= 0 ? `الباقي للعميل: ${diff.toFixed(2)} ج.م` : `المتبقي: ${Math.abs(diff).toFixed(2)} ج.م`;
        el.style.color = diff >= 0 ? '#059669' : '#dc2626';
      }
    }

    function renderOrder() {
      if (!currentOrder) return;
      const o = currentOrder;
      const isPaid = o.state === 'paid';
      const rows = (o.lines || []).map(l => `
        <tr>
          <td>${escapeHtml(l.product_name)}<div style="font-size:10.5px;color:#64748b;font-family:monospace;">${escapeHtml(l.barcode || '')}</div></td>
          <td>${l.qty}</td>
          <td dir="ltr">${Number(l.price_unit).toFixed(2)}</td>
          <td dir="ltr"><strong>${Number(l.price_subtotal).toFixed(2)}</strong></td>
        </tr>
      `).join('');

      document.getElementById('orderArea').innerHTML = `
        <div class="order-card">
          <div class="o-head">
            <div>
              <div class="o-ticket">#${escapeHtml(o.ticket)}</div>
              <div style="font-size:12.5px;color:#64748b;">العميل: <strong>${escapeHtml(o.customer_name)}</strong> ${o.customer_phone ? '• ' + escapeHtml(o.customer_phone) : ''}</div>
            </div>
            <span class="status-pill ${isPaid ? 'paid' : 'waiting'}">${isPaid ? '✓ تم الدفع' : '⏳ بانتظار الدفع'}</span>
          </div>
          <table>
            <thead>
              <tr><th>الصنف والباركود</th><th>الكمية</th><th>السعر</th><th>الإجمالي (ج.م)</th></tr>
            </thead>
            <tbody>${rows}</tbody>
          </table>
          <div class="pay-area">
            <div class="totals-box">
              <div class="t-line"><span>المجموع الفرعي</span><span dir="ltr">${Number(o.amount_untaxed).toFixed(2)} ج.م</span></div>
              <div class="t-line"><span>ضريبة 14%</span><span dir="ltr">${Number(o.amount_tax).toFixed(2)} ج.م</span></div>
              <div class="t-line grand"><span>الإجمالي</span><span dir="ltr">${Number(o.amount_total).toFixed(2)} ج.م</span></div>
            </div>
            ${isPaid ? `
              <div style="background:#d1fae5;color:#065f46;padding:12px;border-radius:10px;text-align:center;font-weight:800;">
                ✅ تم سداد الطلب بنجاح (${escapeHtml(o.payment_method || '').toUpperCase()})
              </div>
              <button class="print-btn" onclick="printInvoice()">🖨️ طباعة الفاتورة</button>
            ` : `
              <div style="font-weight:800;font-size:13.5px;">اختر طريقة الدفع:</div>
              <div class="methods">
                <div class="m-choice ${selectedMethod==='cash'?'active':''}" onclick="selectMethod('cash')">💵 نقدي / Cash</div>
                <div class="m-choice ${selectedMethod==='card'?'active':''}" onclick="selectMethod('card')">💳 بطاقة / Card</div>
                <div class="m-choice ${selectedMethod==='instapay'?'active':''}" onclick="selectMethod('instapay')">📱 إنستاباي / Instapay</div>
              </div>
              ${selectedMethod==='cash' ? `
                <div class="cash-row">
                  <label style="font-weight:700;font-size:13px;">المبلغ المدفوع:</label>
                  <input id="tenderedInput" type="number" step="0.01" value="${Number(o.amount_total).toFixed(2)}" oninput="calcChange()" />
                  <span class="change-box" id="changeVal">الباقي للعميل: 0.00 ج.م</span>
                </div>
              ` : ''}
              <button class="pay-btn" onclick="confirmPayment()">✅ تأكيد الدفع وإصدار الفاتورة</button>
            `}
          </div>
        </div>
      `;
    }

    function buildPrintInvoice(o) {
      const rows = (o.lines || []).map((l, i) => `
        <tr>
          <td>${i + 1}</td>
          <td>${escapeHtml(l.product_name)}<div style="font-size:9.5px;color:#64748b;font-family:monospace;">${escapeHtml(l.barcode || '')}</div></td>
          <td>${l.qty}</td>
          <td dir="ltr">${Number(l.price_unit).toFixed(2)}</td>
          <td dir="ltr"><strong>${Number(l.price_subtotal).toFixed(2)}</strong></td>
        </tr>
      `).join('');
      const payLabel = { cash: 'نقدي / Cash', card: 'بطاقة بنكية / Card', instapay: 'إنستاباي / Instapay' }[o.payment_method] || (o.payment_method || '-');
      const nowStr = new Date().toLocaleString('en-GB', { hour12: false });
      document.getElementById('printInvoice').innerHTML = `
        <div class="pi-head">
          <div class="pi-brand">
            <img src="/web/image?model=res.company&id=1&field=logo" alt="NEXA Logo" />
            <div>
              <h2>NEXA Fashion Boutique</h2>
              <div class="sub">مجموعة نيكسا للتجزئة والأزياء • القاهرة، مصر</div>
              <div class="sub">الخط الساخن: 19999 • البطاقة الضريبية: 100-200-300</div>
            </div>
          </div>
          <div class="pi-title">
            <div class="ar">فاتورة بيع ضريبية</div>
            <div class="en">TAX INVOICE</div>
            <div class="num">#${escapeHtml(o.ticket)}</div>
          </div>
        </div>

        <div class="pi-info">
          <div class="pi-box">
            <div class="pi-box-h">بيانات العميل / CUSTOMER</div>
            <div class="pi-box-b">
              <div class="pi-kv"><span>الاسم:</span><strong>${escapeHtml(o.customer_name || 'Walk-in Customer')}</strong></div>
              <div class="pi-kv"><span>الهاتف:</span><strong dir="ltr">${escapeHtml(o.customer_phone || '-')}</strong></div>
              <div class="pi-kv"><span>الحالة:</span><span class="pi-paid-badge">${o.state==='paid' ? '✓ مدفوعة / PAID' : 'بانتظار الدفع'}</span></div>
            </div>
          </div>
          <div class="pi-box">
            <div class="pi-box-h">تفاصيل الفاتورة / INVOICE INFO</div>
            <div class="pi-box-b">
              <div class="pi-kv"><span>رقم الفاتورة:</span><strong dir="ltr">#${escapeHtml(o.ticket)}</strong></div>
              <div class="pi-kv"><span>التاريخ والوقت:</span><strong dir="ltr">${escapeHtml(nowStr)}</strong></div>
              <div class="pi-kv"><span>طريقة الدفع:</span><strong>${escapeHtml(payLabel)}</strong></div>
            </div>
          </div>
        </div>

        <table class="pi-table">
          <thead>
            <tr>
              <th style="width:36px">#</th>
              <th>الصنف والباركود / Item & Barcode</th>
              <th style="width:62px">الكمية</th>
              <th style="width:92px">السعر</th>
              <th style="width:104px">الإجمالي (ج.م)</th>
            </tr>
          </thead>
          <tbody>${rows}</tbody>
        </table>

        <div class="pi-summary">
          <div class="pi-note">
            <strong>ملاحظات وشروط الاستبدال:</strong><br/>
            • الاستبدال والاسترجاع خلال 14 يوماً من تاريخ الفاتورة.<br/>
            • يشترط وجود أصل الفاتورة وحالة المنتج الأصلية مع التاغ.<br/>
            • شكراً لتسوقكم معنا في NEXA Fashion Boutique!
          </div>
          <table class="pi-totals">
            <tr><td class="lbl">المجموع الفرعي / Subtotal</td><td class="val">${Number(o.amount_untaxed).toFixed(2)} EGP</td></tr>
            <tr><td class="lbl">ضريبة القيمة المضافة (14%)</td><td class="val">${Number(o.amount_tax).toFixed(2)} EGP</td></tr>
            <tr class="grand"><td class="lbl" style="background:#0f766e;color:#fff;">الإجمالي النهائي / Total</td><td class="val">${Number(o.amount_total).toFixed(2)} EGP</td></tr>
            ${o.payment_method==='cash' && o.amount_tendered ? `
              <tr><td class="lbl">المدفوع / Cash Paid</td><td class="val">${Number(o.amount_tendered).toFixed(2)} EGP</td></tr>
              <tr><td class="lbl">الباقي / Change</td><td class="val">${Number(o.amount_change || 0).toFixed(2)} EGP</td></tr>
            ` : ''}
          </table>
        </div>

        <div class="pi-sign">
          <div><span>الكاشير / Cashier</span><strong>____________________</strong></div>
          <div><span>استلام العميل / Customer</span><strong>____________________</strong></div>
          <div><span>ختم الفرع / Stamp</span><strong>____________________</strong></div>
        </div>

        <div class="pi-foot">
          <strong>NEXA Retail Group</strong> — القاهرة، مصر • الخط الساخن: 19999 • @nexa.pos.eg<br/>
          Thank you for shopping with NEXA! • شكراً لتسوقكم معنا!
        </div>
      `;
    }

    function printInvoice() {
      if (!currentOrder) return;
      buildPrintInvoice(currentOrder);
      window.print();
    }

    async function confirmPayment() {
      if (!currentOrder) return;
      const tendered = parseFloat(document.getElementById('tenderedInput')?.value || currentOrder.amount_total) || currentOrder.amount_total;
      const res = await rpc('/nexa/fashion/pay_order', {
        order_id: currentOrder.id,
        payment_method: selectedMethod,
        amount_tendered: tendered,
      });
      if (!res.ok) { alert(res.error || 'تعذر تأكيد الدفع'); return; }
      currentOrder = res.order;
      renderOrder();
      loadWaiting();
    }

    document.getElementById('lookupBtn').addEventListener('click', () => findOrder());
    document.getElementById('ticketInput').addEventListener('keydown', e => {
      if (e.key === 'Enter') { e.preventDefault(); findOrder(); }
    });

    loadWaiting();
    setInterval(loadWaiting, 3000);
  </script>
</body>
</html>
"""


class NexaFashionQueueController(http.Controller):

    @http.route('/nexa/fashion/order', type='http', auth='user', website=False)
    def fashion_order_screen(self, **kw):
        return request.make_response(ORDER_HTML, headers=[('Content-Type', 'text/html; charset=utf-8')])

    @http.route('/nexa/fashion/cashier', type='http', auth='user', website=False)
    def fashion_cashier_screen(self, **kw):
        return request.make_response(CASHIER_HTML, headers=[('Content-Type', 'text/html; charset=utf-8')])

    @http.route('/nexa/fashion/products', type='json', auth='user')
    def get_products(self, **kw):
        Product = request.env['product.product'].sudo()
        prods = Product.search([('available_in_pos', '=', True)], order='default_code asc')
        # Prioritize Fashion Boutique products (FSH-*) first
        fashion = [p for p in prods if (p.default_code or '').startswith('FSH')]
        if not fashion:
            fashion = list(prods)
        return {
            'products': [
                {
                    'id': p.id,
                    'name': p.name,
                    'default_code': p.default_code or '',
                    'barcode': p.barcode or '',
                    'price': float(p.list_price or 0.0),
                    'image_url': f'/web/image/product.product/{p.id}/image_256',
                }
                for p in fashion
            ]
        }

    @http.route('/nexa/fashion/create_order', type='json', auth='user')
    def create_order(self, customer_name='Walk-in Customer', customer_phone='', lines=None, **kw):
        lines = lines or []
        if not lines:
            return {'ok': False, 'error': 'Empty order'}
        Product = request.env['product.product'].sudo()
        Order = request.env['nexa.fashion.order'].sudo()
        order_lines = []
        for l in lines:
            p = Product.browse(int(l['product_id']))
            if not p.exists():
                continue
            qty = max(1, int(l.get('qty', 1)))
            order_lines.append((0, 0, {
                'product_id': p.id,
                'product_name': p.name,
                'barcode': p.barcode or '',
                'qty': qty,
                'price_unit': float(p.list_price or 0.0),
            }))
        if not order_lines:
            return {'ok': False, 'error': 'No valid products'}
        rec = Order.create({
            'customer_name': (customer_name or 'Walk-in Customer').strip(),
            'customer_phone': (customer_phone or '').strip(),
            'state': 'waiting',
            'line_ids': order_lines,
        })
        return {'ok': True, 'id': rec.id, 'ticket': rec.name, 'amount_total': rec.amount_total}

    def _serialize_order(self, o):
        local_dt = fields.Datetime.context_timestamp(request.env.user, o.create_date) if o.create_date else None
        return {
            'id': o.id,
            'ticket': o.name,
            'customer_name': o.customer_name or 'Walk-in Customer',
            'customer_phone': o.customer_phone or '',
            'state': o.state,
            'payment_method': o.payment_method or '',
            'amount_untaxed': float(o.amount_untaxed or 0.0),
            'amount_tax': float(o.amount_tax or 0.0),
            'amount_total': float(o.amount_total or 0.0),
            'amount_tendered': float(o.amount_tendered or 0.0),
            'amount_change': float(o.amount_change or 0.0),
            'item_count': sum(o.line_ids.mapped('qty')),
            'time_str': local_dt.strftime('%H:%M') if local_dt else '',
            'lines': [
                {
                    'product_name': l.product_name,
                    'barcode': l.barcode or '',
                    'qty': l.qty,
                    'price_unit': float(l.price_unit or 0.0),
                    'price_subtotal': float(l.price_subtotal or 0.0),
                }
                for l in o.line_ids
            ],
        }

    @http.route('/nexa/fashion/waiting_orders', type='json', auth='user')
    def waiting_orders(self, **kw):
        Order = request.env['nexa.fashion.order'].sudo()
        recs = Order.search([('state', '=', 'waiting')], order='id desc', limit=30)
        return {'orders': [self._serialize_order(o) for o in recs]}

    @http.route('/nexa/fashion/find_order', type='json', auth='user')
    def find_order(self, ticket, **kw):
        clean = str(ticket or '').replace('#', '').strip()
        Order = request.env['nexa.fashion.order'].sudo()
        rec = Order.search([('name', '=', clean)], limit=1)
        if not rec:
            return {'ok': False, 'error': 'Not found'}
        return {'ok': True, 'order': self._serialize_order(rec)}

    @http.route('/nexa/fashion/pay_order', type='json', auth='user')
    def pay_order(self, order_id, payment_method='cash', amount_tendered=0.0, **kw):
        if payment_method not in {'cash', 'card', 'instapay'}:
            return {'ok': False, 'error': 'Invalid payment method'}
        Order = request.env['nexa.fashion.order'].sudo()
        rec = Order.browse(int(order_id))
        if not rec.exists():
            return {'ok': False, 'error': 'Order not found'}
        tendered = float(amount_tendered or rec.amount_total)
        change = max(0.0, round(tendered - rec.amount_total, 2))
        rec.write({
            'state': 'paid',
            'payment_method': payment_method,
            'amount_tendered': tendered,
            'amount_change': change,
            'cashier_id': request.env.user.id,
            'paid_at': fields.Datetime.now(),
        })
        return {'ok': True, 'order': self._serialize_order(rec)}
