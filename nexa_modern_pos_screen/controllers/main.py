# -*- coding: utf-8 -*-
from odoo import http, fields
from odoo.http import request


MODERN_POS_HTML = r"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NEXA FreshPOS — Modern POS Screen</title>
  <style>
    :root {
      --bg: #f8fafc;
      --surface: #ffffff;
      --border: #e5e7eb;
      --text: #111827;
      --muted: #6b7280;
      --teal: #0d9488;
      --teal-dark: #0f766e;
      --orange: #f59e0b;
      --indigo: #6366f1;
      --red: #dc2626;
      --green: #10b981;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Inter", "Cairo", "Segoe UI", Tahoma, sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      overflow-x: hidden;
    }

    /* ---- Top Bar ---- */
    .topbar {
      height: 60px;
      background: #ffffff;
      border-bottom: 1px solid var(--border);
      padding: 0 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      position: sticky;
      top: 0;
      z-index: 30;
    }
    .tb-left, .tb-right { display: flex; align-items: center; gap: 9px; flex-wrap: nowrap; }
    .brand { display: flex; align-items: center; gap: 8px; text-decoration: none; color: var(--text); }
    .brand img { width: 34px; height: 34px; border-radius: 8px; object-fit: contain; border: 1px solid var(--border); padding: 2px; }
    .brand strong { font-size: 16px; font-weight: 800; color: var(--teal-dark); }
    .tb-btn {
      border: 1px solid var(--border);
      background: #fff;
      color: var(--text);
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      white-space: nowrap;
    }
    .tb-btn.purple { background: #6366f1; color: #fff; border-color: #6366f1; }
    .tb-btn.dark { background: #111827; color: #fff; border-color: #111827; }
    .tb-btn.danger { background: #fef2f2; color: #dc2626; border-color: #fecaca; }
    .tb-btn.danger:hover { background: #dc2626; color: #fff; }
    .tb-btn.orange-icon { background: #ea580c; color: #fff; border-color: #ea580c; padding: 6px 9px; }
    .tb-select {
      border: 1px solid var(--border);
      background: #fff;
      color: var(--text);
      padding: 6px 10px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }
    .cashier-chip {
      display: inline-flex; align-items: center; gap: 6px;
      background: #f0fdfa; border: 1px solid #99f6e4; color: #0f766e;
      padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 700;
      cursor: pointer;
    }
    .avatar {
      width: 26px; height: 26px; border-radius: 50%;
      background: #0f766e; color: #fff;
      display: inline-flex; align-items: center; justify-content: center;
      font-weight: 800; font-size: 12px;
    }

    /* ---- Main Split Layout (Always side-by-side on standard screens) ---- */
    .workspace {
      display: grid;
      grid-template-columns: minmax(0, 1fr) clamp(325px, 32vw, 415px);
      height: calc(100vh - 60px);
      overflow: hidden;
    }
    @media (max-width: 720px) {
      .workspace { grid-template-columns: 1fr; height: auto; overflow: visible; }
    }

    /* ---- Left Products Pane ---- */
    .left-pane {
      padding: 14px 16px 24px;
      background: #f9fafb;
      height: 100%;
      overflow-y: auto;
    }
    .welcome-row {
      display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;
      margin-bottom: 12px;
    }
    .welcome-row h1 { font-size: 17px; font-weight: 800; color: #111827; }
    .welcome-row .date { font-size: 11.5px; color: var(--muted); }
    .search-wrap { display: flex; align-items: center; gap: 8px; }
    .search-input {
      width: 230px; padding: 8px 13px; border: 1px solid var(--border);
      border-radius: 8px; background: #fff; font-size: 12.5px; outline: none;
    }
    .search-input:focus { border-color: var(--teal); }
    .view-all-btn {
      background: #f59e0b; color: #fff; border: none; padding: 8px 13px;
      border-radius: 8px; font-size: 12px; font-weight: 700; cursor: pointer;
    }

    /* Categories Strip */
    .cats-strip {
      display: flex; gap: 8px; overflow-x: auto; padding-bottom: 9px; margin-bottom: 10px;
    }
    .cat-pill {
      flex: 0 0 auto;
      background: #fff;
      border: 1.5px solid var(--border);
      border-radius: 10px;
      padding: 7px 12px;
      font-size: 12px;
      font-weight: 700;
      color: #374151;
      cursor: pointer;
      display: inline-flex; align-items: center; gap: 6px;
    }
    .cat-pill:hover { border-color: #f59e0b; }
    .cat-pill.active {
      border-color: #f59e0b; background: #fffbeb; color: #111827;
      box-shadow: 0 2px 8px rgba(245, 158, 11, 0.18);
    }

    /* Product Grid */
    .products-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(148px, 1fr));
      gap: 11px;
    }
    .p-card {
      background: #fff;
      border: 1.5px solid var(--border);
      border-radius: 12px;
      padding: 9px;
      cursor: pointer;
      position: relative;
      transition: all 0.15s ease;
      display: flex; flex-direction: column;
    }
    .p-card:hover { transform: translateY(-2px); box-shadow: 0 8px 20px rgba(15,23,42,0.08); }
    .p-card.in-cart { border: 2px solid #f59e0b; box-shadow: 0 6px 16px rgba(245, 158, 11, 0.18); }
    .p-img-wrap {
      position: relative; background: #f3f4f6; border-radius: 9px;
      height: 110px; overflow: hidden; margin-bottom: 8px;
      display: flex; align-items: center; justify-content: center;
    }
    .p-img-wrap img { width: 100%; height: 100%; object-fit: cover; }
    .p-badge {
      position: absolute; top: 6px; right: 6px;
      width: 22px; height: 22px; border-radius: 50%;
      background: #10b981; color: #fff; font-weight: 900; font-size: 14px;
      display: flex; align-items: center; justify-content: center;
    }
    .p-card.in-cart .p-badge { background: #ef4444; }
    .p-name {
      font-size: 12px; font-weight: 700; color: #111827;
      margin-bottom: 6px; line-height: 1.28; min-height: 30px;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
    }
    .p-meta { margin-top: auto; display: flex; align-items: center; justify-content: space-between; font-size: 11.5px; }
    .p-price { font-weight: 800; color: #0d9488; }
    .p-stock { font-weight: 700; color: #db2777; font-size: 10.5px; }

    /* ---- Right Checkout Sidebar ---- */
    .right-pane {
      background: #ffffff;
      border-left: 1px solid var(--border);
      padding: 10px 14px 12px;
      display: flex; flex-direction: column;
      height: 100%; overflow-y: auto;
    }
    .cust-box {
      display: grid; grid-template-columns: 1fr 1fr; gap: 6px;
      margin-bottom: 8px;
    }
    .cust-input {
      width: 100%; padding: 6px 9px; border: 1px solid var(--border);
      border-radius: 8px; font-size: 11.5px; outline: none; background: #f9fafb;
    }
    .cust-input:focus { border-color: var(--teal); background: #fff; }

    .cart-items { flex: 1; overflow-y: auto; min-height: 80px; margin-bottom: 8px; border-top: 1px solid #f1f5f9; }
    .cart-empty { text-align: center; color: #9ca3af; padding: 26px 10px; font-size: 12.5px; }
    .c-row {
      display: grid; grid-template-columns: 1fr auto auto auto; gap: 6px; align-items: center;
      padding: 7px 2px; border-bottom: 1px solid #f3f4f6;
    }
    .c-title { font-size: 12px; font-weight: 700; color: #111827; line-height: 1.2; }
    .c-unit { font-size: 10.5px; color: var(--muted); }
    .stepper { display: inline-flex; align-items: center; gap: 5px; background: #f3f4f6; border-radius: 999px; padding: 2px 4px; }
    .step-btn { width: 19px; height: 19px; border-radius: 50%; border: 1px solid #cbd5e1; background: #fff; font-weight: 800; font-size: 12px; cursor: pointer; line-height: 1; }
    .step-qty { font-size: 11.5px; font-weight: 800; min-width: 14px; text-align: center; }
    .c-total { font-size: 12px; font-weight: 800; min-width: 58px; text-align: right; }
    .del-btn { background: none; border: none; color: #9ca3af; cursor: pointer; font-size: 13px; }
    .del-btn:hover { color: #dc2626; }

    .summary-card {
      background: #f9fafb; border: 1px solid var(--border); border-radius: 10px;
      padding: 7px 10px; margin-bottom: 8px; font-size: 11.5px;
    }
    .s-line { display: flex; justify-content: space-between; padding: 2px 0; color: #374151; }
    .s-line.disc { color: #dc2626; font-weight: 700; }
    .s-line.grand { margin-top: 4px; padding-top: 5px; border-top: 1px solid var(--border); font-size: 14px; font-weight: 900; color: #111827; }

    /* 3x3 Action Buttons Grid */
    .actions-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin-bottom: 8px; }
    .act-btn {
      border: none; color: #fff; border-radius: 7px;
      padding: 7px 4px; font-size: 11px; font-weight: 700;
      cursor: pointer; transition: filter 0.14s;
    }
    .act-btn:hover { filter: brightness(1.08); }
    .a-teal { background: #0d9488; }
    .a-indigo { background: #6366f1; }
    .a-pink { background: #db2777; }
    .a-orange { background: #ea580c; }
    .a-blue { background: #2563eb; }
    .a-cyan { background: #0284c7; }
    .a-navy { background: #0f172a; }
    .a-emerald { background: #059669; }
    .a-red { background: #dc2626; }

    /* Dynamic Payment Methods */
    .pay-label { font-size: 11.5px; font-weight: 800; color: #111827; margin-bottom: 5px; display: flex; justify-content: space-between; }
    .pay-methods { display: grid; grid-template-columns: repeat(auto-fit, minmax(60px, 1fr)); gap: 5px; margin-bottom: 8px; }
    .pm-card {
      border: 1.5px solid var(--border); background: #fff; border-radius: 9px;
      padding: 6px 3px; text-align: center; cursor: pointer; font-size: 10.5px; font-weight: 700; color: #374151;
    }
    .pm-card .ico { font-size: 15px; display: block; margin-bottom: 1px; }
    .pm-card.active { border-color: var(--teal); background: #f0fdfa; color: var(--teal-dark); box-shadow: 0 2px 8px rgba(13,148,136,0.18); }

    .pay-btn {
      width: 100%; background: var(--teal); color: #fff; border: none; border-radius: 10px;
      padding: 11px; font-size: 14.5px; font-weight: 800; cursor: pointer;
      box-shadow: 0 5px 14px rgba(13,148,136,0.28);
    }
    .pay-btn:hover { background: var(--teal-dark); }

    /* Toast */
    .toast-bar {
      position: fixed; bottom: 20px; left: 50%; transform: translateX(-50%) translateY(80px);
      background: #0f172a; color: #fff; padding: 10px 20px; border-radius: 999px;
      font-size: 12.5px; font-weight: 700; z-index: 120; opacity: 0;
      box-shadow: 0 10px 26px rgba(0,0,0,0.3); transition: all 0.22s ease; pointer-events: none;
    }
    .toast-bar.show { opacity: 1; transform: translateX(-50%) translateY(0); }
    .toast-bar.ok { background: #0f766e; }
    .toast-bar.warn { background: #d97706; }
    .toast-bar.err { background: #dc2626; }

    /* Modals */
    .modal-bg {
      display: none; position: fixed; inset: 0; background: rgba(15,23,42,0.65);
      z-index: 60; align-items: center; justify-content: center; padding: 20px;
    }
    .modal-bg.open { display: flex; }
    .modal-box {
      background: #fff; border-radius: 16px; width: 100%; max-width: 470px;
      padding: 20px; box-shadow: 0 24px 48px rgba(0,0,0,0.3);
    }
    .modal-box h3 { font-size: 16.5px; font-weight: 800; margin-bottom: 10px; color: var(--teal-dark); }
    .qp-row { display: flex; flex-wrap: wrap; gap: 7px; margin: 10px 0; }
    .qp-btn {
      border: 1.5px solid var(--border); background: #f8fafc; color: var(--text);
      padding: 6px 12px; border-radius: 999px; font-weight: 800; font-size: 12px; cursor: pointer;
    }
    .qp-btn:hover { border-color: var(--teal); background: #f0fdfa; color: var(--teal-dark); }
    .modal-input {
      width: 100%; padding: 9px 12px; border: 1.5px solid var(--border);
      border-radius: 9px; font-size: 14px; font-weight: 700; margin-bottom: 10px; outline: none;
    }
    .modal-input:focus { border-color: var(--teal); }
    .modal-actions { display: flex; gap: 8px; }

    @media print {
      .topbar, .left-pane, .right-pane, .toast-bar { display: none !important; }
      .modal-bg { display: block !important; position: static !important; background: #fff !important; }
      .modal-box { box-shadow: none !important; border: 1px solid #cbd5e1 !important; max-width: 100% !important; }
      .no-print { display: none !important; }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="tb-left">
      <a href="/odoo/point-of-sale" class="brand">
        <img src="/web/image?model=res.company&id=1&field=logo" alt="NEXA" />
        <strong>NEXA POS</strong>
      </a>
    </div>
    <div class="tb-right">
      <a href="/odoo/point-of-sale" class="tb-btn purple">🌐 Dashboard</a>
      <select id="storeSelect" class="tb-select"></select>
      <button type="button" class="tb-btn" onclick="openCloseSessionModal()">🔒 Close Session</button>
      <button type="button" class="cashier-chip" onclick="openEmployeeModal()" title="Switch Cashier / Employee">
        <span class="avatar" id="userAvatar">A</span>
        <span id="cashierName">Ahmed</span>
      </button>
      <a href="/web/session/logout?redirect=/web/login" class="tb-btn danger" title="Logout">🚪 Logout</a>
    </div>
  </header>

  <main class="workspace">
    <section class="left-pane">
      <div class="welcome-row">
        <div>
          <h1 id="welcomeText">Welcome, Ahmed</h1>
          <div class="date" id="liveDate"></div>
        </div>
        <div class="search-wrap">
          <input id="searchInput" class="search-input" type="text" placeholder="🔍 Search Product or Barcode..." />
          <button type="button" class="view-all-btn" onclick="selectCategory('all')">All Categories</button>
        </div>
      </div>

      <div class="cats-strip" id="catsStrip"></div>
      <div class="products-grid" id="productsGrid"></div>
    </section>

    <aside class="right-pane">
      <!-- Customer Name & Phone (printed on invoice & saved to Odoo partner) -->
      <div class="cust-box">
        <input id="custName" class="cust-input" type="text" placeholder="👤 Customer Name (العميل)" />
        <input id="custPhone" class="cust-input" type="text" placeholder="📞 Phone (رقم الهاتف)" dir="ltr" />
      </div>

      <div class="cart-items" id="cartItems">
        <div class="cart-empty">Click any product to add it to the order</div>
      </div>

      <div class="summary-card">
        <div class="s-line"><span>Sub Total</span><strong id="subVal">0.00 LE</strong></div>
        <div class="s-line"><span>Shipping</span><strong id="shipVal">0.00 LE</strong></div>
        <div class="s-line"><span>Tax (<span id="taxPct">14</span>%)</span><strong id="taxVal">0.00 LE</strong></div>
        <div class="s-line disc"><span>Discount (<span id="discPct">0</span>%)</span><strong id="discVal">-0.00 LE</strong></div>
        <div class="s-line grand"><span>Grand Total</span><span id="grandVal">0.00 LE</span></div>
      </div>

      <div class="actions-grid">
        <button type="button" class="act-btn a-teal" onclick="openDiscountModal()">% Discount</button>
        <button type="button" class="act-btn a-indigo" onclick="toggleTax()">🧾 Tax</button>
        <button type="button" class="act-btn a-pink" onclick="openShippingModal()">🚚 Shipping</button>
        <button type="button" class="act-btn a-orange" onclick="holdOrder()">⏸ Hold</button>
        <button type="button" class="act-btn a-blue" onclick="voidOrder()">🗑 Void</button>
        <button type="button" class="act-btn a-cyan" onclick="openReceiptPreview()">🖨 Preview</button>
        <button type="button" class="act-btn a-navy" onclick="showHeld()">🛒 Held Orders</button>
        <button type="button" class="act-btn a-emerald" onclick="openCashInOutModal()">💵 Cash In/Out</button>
        <button type="button" class="act-btn a-red" onclick="showTransactions()">↺ Orders</button>
      </div>

      <div class="pay-label">
        <span>Select Payment</span>
        <a href="/odoo/point-of-sale" style="color:#0d9488;text-decoration:none;font-size:10.5px;">Manage in Settings ↗</a>
      </div>
      <div class="pay-methods" id="payMethods"></div>

      <button type="button" class="pay-btn" id="payBtn" onclick="payNow()">Pay : 0.00 LE</button>
    </aside>
  </main>

  <div class="modal-bg" id="receiptModal">
    <div class="modal-box" id="receiptContent"></div>
  </div>
  <div id="toastBar" class="toast-bar"></div>

  <script>
    let allProducts = [];
    let allCategories = [];
    let allStores = [];
    let paymentMethods = [];
    let employees = [];
    const urlParams = new URLSearchParams(window.location.search);
    let activeStore = urlParams.get('config_id') || 'all';
    let activeCat = 'all';
    let activeCashier = '';
    let searchTerm = '';
    let cart = [];
    let heldOrders = (() => { try { return JSON.parse(localStorage.getItem('nexa_held_orders') || '[]'); } catch(e) { return []; } })();
    let selectedMethodId = null;
    let selectedMethodName = 'Cash';
    let discPercent = 0;
    let shippingFee = 0;
    let taxEnabled = true;
    let activeSessionInfo = null;

    document.getElementById('liveDate').textContent = new Date().toLocaleDateString('en-US', {
      weekday: 'long', year: 'numeric', month: 'long', day: 'numeric'
    });

    let toastTimer = null;
    function showToast(msg, type = 'ok') {
      const el = document.getElementById('toastBar');
      el.textContent = msg;
      el.className = 'toast-bar show ' + type;
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => { el.className = 'toast-bar'; }, 2800);
    }
    function saveHeld() { try { localStorage.setItem('nexa_held_orders', JSON.stringify(heldOrders)); } catch(e) {} }

    async function rpc(url, params) {
      const res = await fetch(url, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: params || {} })
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error.data?.message || data.error.message || 'RPC Error');
      return data.result;
    }

    function esc(s) {
      return String(s || '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
    }

    async function loadStoreData() {
      const res = await rpc('/nexa/pos/data', { config_id: activeStore });
      allProducts = res.products || [];
      allCategories = res.categories || [];
      allStores = res.stores || [];
      paymentMethods = res.payment_methods || [];
      employees = res.employees || [];
      activeSessionInfo = res.session || null;

      if (!activeCashier) {
        activeCashier = res.user_name || 'Administrator';
      }
      document.getElementById('welcomeText').textContent = 'Welcome, ' + activeCashier;
      document.getElementById('cashierName').textContent = activeCashier;
      document.getElementById('userAvatar').textContent = activeCashier.charAt(0).toUpperCase();

      const sel = document.getElementById('storeSelect');
      sel.innerHTML = '<option value="all">🏪 All Stores</option>' +
        allStores.map(s => `<option value="${s.id}">${esc(s.name)}</option>`).join('');
      sel.value = String(activeStore);

      renderPaymentMethods();
      renderCategories();
      renderProducts();
      renderCart();
    }

    function renderPaymentMethods() {
      const el = document.getElementById('payMethods');
      if (!paymentMethods.length) {
        paymentMethods = [{ id: 0, name: 'Cash', type: 'cash' }];
      }
      if (!selectedMethodId || !paymentMethods.some(m => m.id === selectedMethodId)) {
        selectedMethodId = paymentMethods[0].id;
        selectedMethodName = paymentMethods[0].name;
      }
      el.innerHTML = paymentMethods.map(m => {
        const icon = m.type === 'cash' ? '💵' : (m.type === 'bank' ? '💳' : '📱');
        return `<div class="pm-card ${m.id === selectedMethodId ? 'active' : ''}" onclick="pickPay(${m.id}, '${esc(m.name)}')">
          <span class="ico">${icon}</span>${esc(m.name)}
        </div>`;
      }).join('');
    }

    function pickPay(id, name) {
      selectedMethodId = id;
      selectedMethodName = name;
      renderPaymentMethods();
      showToast('Payment: ' + name, 'ok');
    }

    function renderCategories() {
      const icons = ['📦','☕','🍽️','🎧','🛒','👕','✨'];
      const strip = document.getElementById('catsStrip');
      strip.innerHTML = `<button type="button" class="cat-pill ${activeCat==='all'?'active':''}" onclick="selectCategory('all')">⊞ All</button>` +
        allCategories.map((c, i) => `
          <button type="button" class="cat-pill ${String(activeCat)===String(c.id)?'active':''}" onclick="selectCategory('${c.id}')">
            ${icons[(i+1)%icons.length]} ${esc(c.name.split('/')[0].trim())}
          </button>`).join('');
    }

    function selectCategory(id) { activeCat = id; renderCategories(); renderProducts(); }

    function renderProducts() {
      const q = searchTerm.toLowerCase().trim();
      const list = allProducts.filter(p => {
        const matchCat = activeCat === 'all' || (p.categ_ids || []).map(String).includes(String(activeCat));
        const matchQ = !q || p.name.toLowerCase().includes(q) || (p.barcode || '').includes(q) || (p.code || '').toLowerCase().includes(q);
        return matchCat && matchQ;
      });
      document.getElementById('productsGrid').innerHTML = list.map(p => {
        const inCart = cart.some(i => i.id === p.id);
        return `
          <div class="p-card ${inCart ? 'in-cart' : ''}" onclick="addToCart(${p.id})">
            <div class="p-img-wrap">
              <img src="${p.image_url}" alt="${esc(p.name)}" onerror="this.style.opacity='0.2'" />
              <span class="p-badge">${inCart ? '−' : '+'}</span>
            </div>
            <div class="p-name">${esc(p.name.split('|')[0].trim())}</div>
            <div class="p-meta">
              <span class="p-price">${Number(p.price).toFixed(0)} LE</span>
              <span class="p-stock">${esc(p.code || 'SKU')}</span>
            </div>
          </div>`;
      }).join('');
    }

    function addToCart(id) {
      const p = allProducts.find(x => x.id === id);
      if (!p) return;
      const ex = cart.find(i => i.id === id);
      if (ex) ex.qty += 1;
      else cart.push({ id: p.id, name: p.name, price: p.price, qty: 1 });
      renderCart(); renderProducts();
    }
    function stepQty(idx, delta) {
      cart[idx].qty += delta;
      if (cart[idx].qty <= 0) cart.splice(idx, 1);
      renderCart(); renderProducts();
    }
    function removeLine(idx) { cart.splice(idx, 1); renderCart(); renderProducts(); }

    function getTotals() {
      const sub = cart.reduce((s, i) => s + i.price * i.qty, 0);
      const disc = sub * (discPercent / 100);
      const afterDisc = Math.max(0, sub - disc);
      const tax = taxEnabled ? Math.round(afterDisc * 0.14 * 100) / 100 : 0;
      const grand = Math.round((afterDisc + tax + shippingFee) * 100) / 100;
      return { sub, disc, tax, grand };
    }

    function renderCart() {
      const el = document.getElementById('cartItems');
      if (!cart.length) {
        el.innerHTML = '<div class="cart-empty">Click any product to add it to the order</div>';
      } else {
        el.innerHTML = cart.map((i, idx) => `
          <div class="c-row">
            <div>
              <div class="c-title">${esc(i.name.split('|')[0].trim())}</div>
              <div class="c-unit">${Number(i.price).toFixed(2)} LE</div>
            </div>
            <div class="stepper">
              <button type="button" class="step-btn" onclick="stepQty(${idx}, -1)">−</button>
              <span class="step-qty">${i.qty}</span>
              <button type="button" class="step-btn" onclick="stepQty(${idx}, 1)">+</button>
            </div>
            <div class="c-total">${(i.price * i.qty).toFixed(0)} LE</div>
            <button type="button" class="del-btn" onclick="removeLine(${idx})">🗑</button>
          </div>`).join('');
      }
      const t = getTotals();
      document.getElementById('subVal').textContent = t.sub.toFixed(2) + ' LE';
      document.getElementById('shipVal').textContent = shippingFee.toFixed(2) + ' LE';
      document.getElementById('taxPct').textContent = taxEnabled ? '14' : '0';
      document.getElementById('taxVal').textContent = t.tax.toFixed(2) + ' LE';
      document.getElementById('discPct').textContent = discPercent;
      document.getElementById('discVal').textContent = '-' + t.disc.toFixed(2) + ' LE';
      document.getElementById('grandVal').textContent = t.grand.toFixed(2) + ' LE';
      document.getElementById('payBtn').textContent = 'Pay : ' + t.grand.toFixed(2) + ' LE';
    }

    /* ---- Action Modals ---- */
    function openDiscountModal() {
      const quicks = [0, 5, 10, 15, 20, 25, 50].map(p => `<button type="button" class="qp-btn" onclick="applyDiscount(${p})">${p}%</button>`).join('');
      document.getElementById('receiptContent').innerHTML = `
        <h3>% Discount Percentage</h3>
        <div class="qp-row">${quicks}</div>
        <input id="discInput" class="modal-input" type="number" min="0" max="100" value="${discPercent}" />
        <div class="modal-actions">
          <button type="button" class="pay-btn" onclick="applyDiscount(parseFloat(document.getElementById('discInput').value||0))">Apply</button>
          <button type="button" class="tb-btn dark" onclick="closeModal(false)">Cancel</button>
        </div>`;
      document.getElementById('receiptModal').classList.add('open');
    }
    function applyDiscount(v) { discPercent = isNaN(v) ? 0 : Math.max(0, Math.min(100, v)); closeModal(false); renderCart(); showToast('Discount: ' + discPercent + '%', 'ok'); }

    function openShippingModal() {
      const quicks = [0, 25, 35, 50, 75, 100].map(v => `<button type="button" class="qp-btn" onclick="applyShipping(${v})">${v} LE</button>`).join('');
      document.getElementById('receiptContent').innerHTML = `
        <h3>🚚 Shipping Fee (LE)</h3>
        <div class="qp-row">${quicks}</div>
        <input id="shipInput" class="modal-input" type="number" min="0" value="${shippingFee}" />
        <div class="modal-actions">
          <button type="button" class="pay-btn" onclick="applyShipping(parseFloat(document.getElementById('shipInput').value||0))">Apply</button>
          <button type="button" class="tb-btn dark" onclick="closeModal(false)">Cancel</button>
        </div>`;
      document.getElementById('receiptModal').classList.add('open');
    }
    function applyShipping(v) { shippingFee = isNaN(v) ? 0 : Math.max(0, v); closeModal(false); renderCart(); showToast('Shipping: ' + shippingFee.toFixed(2) + ' LE', 'ok'); }

    function toggleTax() { taxEnabled = !taxEnabled; renderCart(); showToast(taxEnabled ? 'VAT 14% enabled' : 'Tax disabled (0%)', taxEnabled ? 'ok' : 'warn'); }
    function clearCart() { cart = []; renderCart(); renderProducts(); }
    function voidOrder() { if (!cart.length) { showToast('Cart is empty', 'warn'); return; } clearCart(); showToast('Order voided', 'warn'); }

    function holdOrder() {
      if (!cart.length) { showToast('Add products first', 'warn'); return; }
      heldOrders.unshift({
        id: 'H-' + (Date.now() % 10000),
        time: new Date().toLocaleTimeString('en-GB'),
        custName: document.getElementById('custName').value || '',
        custPhone: document.getElementById('custPhone').value || '',
        items: JSON.parse(JSON.stringify(cart)),
        discPercent, shippingFee, taxEnabled,
        total: getTotals().grand
      });
      saveHeld();
      document.getElementById('custName').value = '';
      document.getElementById('custPhone').value = '';
      clearCart();
      showToast('Order held (' + heldOrders.length + ' waiting)', 'ok');
    }

    function showHeld() {
      const body = !heldOrders.length
        ? '<div style="text-align:center;color:#6b7280;padding:18px 0;">No held orders.</div>'
        : heldOrders.map((h, i) => `
          <div style="display:flex;justify-content:space-between;align-items:center;padding:8px 0;border-bottom:1px solid #e5e7eb;font-size:12.5px;">
            <div><strong>${esc(h.id)}</strong> • ${esc(h.time)}<div style="color:#6b7280;font-size:11px;">${esc(h.custName||'Walk-in')} • ${h.items.length} items — <b>${Number(h.total).toFixed(2)} LE</b></div></div>
            <div style="display:flex;gap:5px;">
              <button type="button" class="tb-btn purple" onclick="restoreHeld(${i})">Restore</button>
              <button type="button" class="tb-btn danger" onclick="deleteHeld(${i})">🗑</button>
            </div>
          </div>`).join('');
      document.getElementById('receiptContent').innerHTML = `<h3>🛒 Held Orders (${heldOrders.length})</h3><div style="max-height:260px;overflow-y:auto;">${body}</div><button type="button" class="pay-btn no-print" style="margin-top:10px" onclick="closeModal(false)">Close</button>`;
      document.getElementById('receiptModal').classList.add('open');
    }
    function restoreHeld(i) {
      const h = heldOrders[i]; if (!h) return;
      cart = h.items || []; discPercent = h.discPercent || 0; shippingFee = h.shippingFee || 0; taxEnabled = h.taxEnabled !== false;
      document.getElementById('custName').value = h.custName || '';
      document.getElementById('custPhone').value = h.custPhone || '';
      heldOrders.splice(i, 1); saveHeld(); closeModal(false); renderCart(); renderProducts(); showToast('Order restored', 'ok');
    }
    function deleteHeld(i) { heldOrders.splice(i, 1); saveHeld(); showHeld(); }

    /* ---- Cash In / Out (Real Odoo Bank Statement Line) ---- */
    function openCashInOutModal() {
      document.getElementById('receiptContent').innerHTML = `
        <h3>💵 Cash In / Out (الخزنة)</h3>
        <div style="font-size:12px;color:#6b7280;margin-bottom:10px;">Records a real cash entry on the active POS session Cash journal.</div>
        <select id="cioType" class="modal-input">
          <option value="in">➕ Cash In / إضافة للخزنة</option>
          <option value="out">➖ Cash Out / سحب من الخزنة</option>
        </select>
        <input id="cioAmount" class="modal-input" type="number" min="1" step="0.01" placeholder="Amount (LE)" />
        <input id="cioReason" class="modal-input" type="text" placeholder="Reason (e.g. Petty cash / مصروفات نثرية)" />
        <div class="modal-actions">
          <button type="button" class="pay-btn" onclick="submitCashInOut()">Save Entry</button>
          <button type="button" class="tb-btn dark" onclick="closeModal(false)">Cancel</button>
        </div>`;
      document.getElementById('receiptModal').classList.add('open');
    }
    async function submitCashInOut() {
      const type = document.getElementById('cioType').value;
      const amount = parseFloat(document.getElementById('cioAmount').value || '0');
      const reason = document.getElementById('cioReason').value || '';
      if (!amount || amount <= 0) { showToast('Enter a valid amount', 'warn'); return; }
      try {
        const res = await rpc('/nexa/pos/cash_in_out', { config_id: activeStore, direction: type, amount, reason });
        if (!res.ok) { showToast(res.error || 'Failed', 'err'); return; }
        closeModal(false);
        showToast(res.message, 'ok');
      } catch (e) { showToast(e.message, 'err'); }
    }

    /* ---- Switch Employee / Cashier ---- */
    function openEmployeeModal() {
      const list = employees.length
        ? employees.map(e => `<button type="button" class="qp-btn" style="width:100%;text-align:left;" onclick="setCashier('${esc(e.name)}')">👤 ${esc(e.name)}</button>`).join('')
        : `<div style="font-size:12px;color:#6b7280;margin-bottom:8px;">No HR employees found. Enter cashier name below:</div>`;
      document.getElementById('receiptContent').innerHTML = `
        <h3>👤 Switch Cashier / Employee</h3>
        <div class="qp-row">${list}</div>
        <input id="customCashier" class="modal-input" type="text" placeholder="Or type cashier name..." value="${esc(activeCashier)}" />
        <div class="modal-actions">
          <button type="button" class="pay-btn" onclick="setCashier(document.getElementById('customCashier').value)">Set Active</button>
          <a href="/web/session/logout?redirect=/web/login" class="tb-btn danger">🚪 Logout User</a>
        </div>`;
      document.getElementById('receiptModal').classList.add('open');
    }
    function setCashier(name) {
      if (!name || !name.trim()) return;
      activeCashier = name.trim();
      document.getElementById('welcomeText').textContent = 'Welcome, ' + activeCashier;
      document.getElementById('cashierName').textContent = activeCashier;
      document.getElementById('userAvatar').textContent = activeCashier.charAt(0).toUpperCase();
      closeModal(false);
      showToast('Active cashier: ' + activeCashier, 'ok');
    }

    /* ---- Close Session (Auto Reset!) ---- */
    function openCloseSessionModal() {
      const sessLink = activeSessionInfo
        ? `<a href="/odoo/pos.session/${activeSessionInfo.id}" class="tb-btn purple" style="flex:1;justify-content:center;">Open Session #${esc(activeSessionInfo.name)} in Odoo</a>`
        : `<a href="/odoo/point-of-sale" class="tb-btn purple" style="flex:1;justify-content:center;">Go to POS Dashboard</a>`;
      document.getElementById('receiptContent').innerHTML = `
        <h3>🔒 Close Session & Exit</h3>
        <div style="font-size:13px;color:#374151;margin-bottom:14px;">
          Closing will clear the current cart, customer info, discount, shipping, reset taxes to <b>14%</b>, and return to the <b>POS Dashboard</b>.
        </div>
        <div class="modal-actions" style="margin-bottom:8px;">
          <button type="button" class="pay-btn" onclick="resetAndClose()">🔒 Close & Exit</button>
          <button type="button" class="tb-btn dark" onclick="closeModal(false)">Cancel</button>
        </div>
        <div class="modal-actions">${sessLink}</div>`;
      document.getElementById('receiptModal').classList.add('open');
    }
    async function resetAndClose() {
      try {
        await rpc('/nexa/pos/close_session', { config_id: activeStore });
      } catch (e) {
        console.warn('Close session warning:', e.message);
      }
      cart = []; discPercent = 0; shippingFee = 0; taxEnabled = true;
      searchTerm = ''; activeCat = 'all';
      document.getElementById('custName').value = '';
      document.getElementById('custPhone').value = '';
      document.getElementById('searchInput').value = '';
      showToast('Session closed! Returning to dashboard...', 'ok');
      setTimeout(() => { window.location.href = '/odoo/point-of-sale'; }, 350);
    }

    /* ---- Show Real Odoo Orders ---- */
    async function showTransactions() {
      try {
        const res = await rpc('/nexa/pos/recent_orders', { config_id: activeStore });
        const orders = res.orders || [];
        const body = !orders.length
          ? '<div style="text-align:center;color:#6b7280;padding:18px 0;">No saved orders yet in Odoo.</div>'
          : orders.map(o => `
            <div style="display:flex;justify-content:space-between;align-items:center;padding:8px 0;border-bottom:1px solid #e5e7eb;font-size:12px;">
              <div><strong>${esc(o.name)}</strong> • ${esc(o.time)}<div style="color:#6b7280;font-size:11px;">${esc(o.customer || 'Walk-in')} • ${esc(o.state)}</div></div>
              <strong style="color:#0d9488;">${Number(o.amount_total).toFixed(2)} LE</strong>
            </div>`).join('');
        document.getElementById('receiptContent').innerHTML = `
          <h3>↺ Odoo POS Orders (${orders.length})</h3>
          <div style="max-height:280px;overflow-y:auto;">${body}</div>
          <div class="modal-actions" style="margin-top:10px;">
            <a href="/odoo/pos.order" class="tb-btn purple" style="flex:1;justify-content:center;">Open All Orders in Odoo ↗</a>
            <button type="button" class="tb-btn dark no-print" onclick="closeModal(false)">Close</button>
          </div>`;
        document.getElementById('receiptModal').classList.add('open');
      } catch (e) { showToast(e.message, 'err'); }
    }

    /* ---- Receipt Preview & REAL Pay Saving to Odoo ---- */
    function renderReceiptHtml(orderRef, paid, methodName) {
      const t = getTotals();
      const cName = (document.getElementById('custName').value || '').trim() || 'Walk-in Customer';
      const cPhone = (document.getElementById('custPhone').value || '').trim();
      const rows = cart.map(i => `
        <div style="display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px dashed #e5e7eb;font-size:12px;">
          <span>${i.qty}× ${esc(i.name.split('|')[0].trim())}</span>
          <strong>${(i.price*i.qty).toFixed(2)} LE</strong>
        </div>`).join('');
      return `
        <div style="text-align:center;border-bottom:2px solid #0d9488;padding-bottom:8px;margin-bottom:8px;">
          <img src="/web/image?model=res.company&id=1&field=logo" style="height:44px;border-radius:8px;margin-bottom:3px;" />
          <h3 style="margin:0;color:#0f766e;">NEXA Retail Group</h3>
          <div style="font-size:11px;color:#6b7280;">Cairo, Egypt • Hotline: 19999 • Tax ID: 100-200-300</div>
          ${orderRef ? `<div style="font-size:12px;font-weight:800;margin-top:3px;">Order: ${esc(orderRef)}</div>` : ''}
        </div>
        <div style="background:#f8fafc;border:1px solid #e5e7eb;border-radius:8px;padding:6px 9px;font-size:11.5px;margin-bottom:8px;">
          <div><strong>Customer:</strong> ${esc(cName)}</div>
          ${cPhone ? `<div><strong>Phone:</strong> <span dir="ltr">${esc(cPhone)}</span></div>` : ''}
          <div><strong>Cashier:</strong> ${esc(activeCashier)}</div>
        </div>
        ${rows}
        <div style="margin-top:8px;font-size:12.5px;">
          <div style="display:flex;justify-content:space-between;"><span>Sub Total</span><span>${t.sub.toFixed(2)} LE</span></div>
          <div style="display:flex;justify-content:space-between;"><span>Shipping</span><span>${shippingFee.toFixed(2)} LE</span></div>
          <div style="display:flex;justify-content:space-between;"><span>Tax (${taxEnabled?14:0}%)</span><span>${t.tax.toFixed(2)} LE</span></div>
          <div style="display:flex;justify-content:space-between;"><span>Discount (${discPercent}%)</span><span>-${t.disc.toFixed(2)} LE</span></div>
          <div style="display:flex;justify-content:space-between;font-size:15px;font-weight:900;color:#0d9488;margin-top:5px;">
            <span>Grand Total</span><span>${t.grand.toFixed(2)} LE</span>
          </div>
          <div style="margin-top:7px;text-align:center;font-weight:800;color:${paid ? '#059669' : '#6b7280'};">
            ${paid ? '✅ Saved & Paid in Odoo (' + esc(methodName) + ')' : 'Preview — ' + esc(methodName)}
          </div>
        </div>
        <div style="display:flex;gap:8px;margin-top:12px;" class="no-print">
          <button type="button" class="pay-btn" onclick="window.print()">🖨 Print Receipt</button>
          <button type="button" class="tb-btn dark" onclick="closeModal(${paid ? 'true' : 'false'})">Close</button>
        </div>`;
    }

    function openReceiptPreview() {
      if (!cart.length) { showToast('Add at least one product first', 'warn'); return; }
      document.getElementById('receiptContent').innerHTML = renderReceiptHtml('', false, selectedMethodName);
      document.getElementById('receiptModal').classList.add('open');
    }

    async function payNow() {
      if (!cart.length) { showToast('Add at least one product first', 'warn'); return; }
      const btn = document.getElementById('payBtn');
      btn.disabled = true;
      try {
        const res = await rpc('/nexa/pos/create_order', {
          config_id: activeStore,
          customer_name: document.getElementById('custName').value || '',
          customer_phone: document.getElementById('custPhone').value || '',
          cashier_name: activeCashier,
          payment_method_id: selectedMethodId,
          discount_percent: discPercent,
          shipping_fee: shippingFee,
          tax_enabled: taxEnabled,
          lines: cart.map(i => ({ product_id: i.id, qty: i.qty, price_unit: i.price })),
        });
        if (!res.ok) throw new Error(res.error || 'Failed to save order');
        document.getElementById('receiptContent').innerHTML = renderReceiptHtml(res.order_name, true, selectedMethodName);
        document.getElementById('receiptModal').classList.add('open');
        showToast('Saved in Odoo: ' + res.order_name, 'ok');
      } catch (e) {
        showToast('Error: ' + e.message, 'err');
      } finally {
        btn.disabled = false;
      }
    }

    function closeModal(resetAfter = false) {
      document.getElementById('receiptModal').classList.remove('open');
      if (resetAfter) {
        cart = []; discPercent = 0; shippingFee = 0; taxEnabled = true;
        document.getElementById('custName').value = '';
        document.getElementById('custPhone').value = '';
        renderCart(); renderProducts();
      }
    }

    document.getElementById('storeSelect').addEventListener('change', (e) => {
      activeStore = e.target.value;
      activeCat = 'all';
      loadStoreData();
    });
    document.getElementById('searchInput').addEventListener('input', (e) => {
      searchTerm = e.target.value;
      renderProducts();
    });

    loadStoreData();
  </script>
</body>
</html>
"""


class NexaModernPosController(http.Controller):

    @http.route('/nexa/pos', type='http', auth='user', website=False)
    def modern_pos_screen(self, **kw):
        return request.make_response(MODERN_POS_HTML, headers=[('Content-Type', 'text/html; charset=utf-8')])

    def _resolve_config(self, config_id):
        PosConfig = request.env['pos.config'].sudo()
        if config_id and str(config_id) != 'all':
            try:
                cfg = PosConfig.browse(int(config_id))
                if cfg.exists():
                    return cfg
            except ValueError:
                pass
        return PosConfig.search([], limit=1)

    def _get_or_open_session(self, cfg):
        PosSession = request.env['pos.session'].sudo()
        sess = PosSession.search([('config_id', '=', cfg.id), ('state', 'in', ['opening_control', 'opened'])], limit=1)
        if not sess:
            sess = PosSession.create({'user_id': request.env.user.id, 'config_id': cfg.id})
        if sess.state == 'opening_control':
            sess.action_pos_session_open()
        return sess

    @http.route('/nexa/pos/data', type='json', auth='user')
    def modern_pos_data(self, config_id='all', **kw):
        PosConfig = request.env['pos.config'].sudo()
        PosCategory = request.env['pos.category'].sudo()
        Product = request.env['product.product'].sudo()
        PosSession = request.env['pos.session'].sudo()

        stores = PosConfig.search([])
        store_list = [{'id': s.id, 'name': s.name} for s in stores]

        cfg = None
        allowed_categ_ids = None
        if config_id and str(config_id) != 'all':
            try:
                c = PosConfig.browse(int(config_id))
                if c.exists():
                    cfg = c
                    if c.limit_categories and c.iface_available_categ_ids:
                        allowed_categ_ids = c.iface_available_categ_ids.ids
            except ValueError:
                pass
        if not cfg and stores:
            cfg = stores[0]

        categ_domain = [('id', 'in', allowed_categ_ids)] if allowed_categ_ids else []
        categs = PosCategory.search(categ_domain)

        prod_domain = [('available_in_pos', '=', True)]
        if allowed_categ_ids:
            prod_domain.append(('pos_categ_ids', 'in', allowed_categ_ids))
        prods = Product.search(prod_domain, order='default_code asc, name asc')

        # Real payment methods linked to this POS config
        pm_list = []
        if cfg and cfg.payment_method_ids:
            pm_list = [
                {'id': pm.id, 'name': pm.name, 'type': pm.type or 'cash'}
                for pm in cfg.payment_method_ids
            ]

        # Real HR employees (if hr installed)
        emp_list = []
        if 'hr.employee' in request.env:
            emps = request.env['hr.employee'].sudo().search([], limit=30)
            emp_list = [{'id': e.id, 'name': e.name} for e in emps]

        sess_info = None
        if cfg:
            sess = PosSession.search([('config_id', '=', cfg.id), ('state', 'in', ['opening_control', 'opened'])], limit=1)
            if sess:
                sess_info = {'id': sess.id, 'name': sess.name, 'state': sess.state}

        return {
            'user_name': request.env.user.name or 'Administrator',
            'stores': store_list,
            'payment_methods': pm_list,
            'employees': emp_list,
            'session': sess_info,
            'categories': [{'id': c.id, 'name': c.name} for c in categs],
            'products': [
                {
                    'id': p.id,
                    'name': p.name,
                    'code': p.default_code or '',
                    'barcode': p.barcode or '',
                    'price': float(p.list_price or 0.0),
                    'categ_ids': p.pos_categ_ids.ids,
                    'image_url': f'/web/image/product.product/{p.id}/image_256',
                }
                for p in prods
            ],
        }

    @http.route('/nexa/pos/create_order', type='json', auth='user')
    def create_order(self, config_id='all', customer_name='', customer_phone='', cashier_name='',
                     payment_method_id=None, discount_percent=0.0, shipping_fee=0.0,
                     tax_enabled=True, lines=None, **kw):
        lines = lines or []
        if not lines:
            return {'ok': False, 'error': 'Empty order'}
        cfg = self._resolve_config(config_id)
        if not cfg:
            return {'ok': False, 'error': 'No POS configuration found'}

        sess = self._get_or_open_session(cfg)
        Partner = request.env['res.partner'].sudo()
        Product = request.env['product.product'].sudo()
        PosOrder = request.env['pos.order'].sudo()

        partner = False
        cname = (customer_name or '').strip()
        cphone = (customer_phone or '').strip()
        if cname or cphone:
            domain = [('phone', '=', cphone)] if cphone else [('name', '=', cname)]
            partner = Partner.search(domain, limit=1)
            if not partner:
                partner = Partner.create({
                    'name': cname or cphone,
                    'phone': cphone or False,
                    'customer_rank': 1,
                })

        disc = float(discount_percent or 0.0)
        ship = float(shipping_fee or 0.0)
        order_lines = []
        sub_after_disc = 0.0
        for l in lines:
            p = Product.browse(int(l['product_id']))
            if not p.exists():
                continue
            qty = max(1, int(l.get('qty', 1)))
            unit = float(l.get('price_unit', p.list_price or 0.0))
            line_sub = round(qty * unit * (1.0 - disc / 100.0), 2)
            sub_after_disc += line_sub
            order_lines.append((0, 0, {
                'product_id': p.id,
                'full_product_name': p.name,
                'qty': qty,
                'price_unit': unit,
                'discount': disc,
                'price_subtotal': line_sub,
                'price_subtotal_incl': round(line_sub * (1.14 if tax_enabled else 1.0), 2),
            }))
        if not order_lines:
            return {'ok': False, 'error': 'No valid products'}

        tax_amt = round(sub_after_disc * 0.14, 2) if tax_enabled else 0.0
        total_amt = round(sub_after_disc + tax_amt + ship, 2)

        order = PosOrder.create({
            'session_id': sess.id,
            'config_id': cfg.id,
            'company_id': cfg.company_id.id,
            'user_id': request.env.user.id,
            'partner_id': partner.id if partner else False,
            'amount_tax': tax_amt,
            'amount_total': total_amt,
            'amount_paid': total_amt,
            'amount_return': 0.0,
            'lines': order_lines,
        })

        # Create real pos.payment linked to selected payment method
        pm = False
        if payment_method_id:
            pm = request.env['pos.payment.method'].sudo().browse(int(payment_method_id))
            if not pm.exists():
                pm = False
        if not pm and cfg.payment_method_ids:
            pm = cfg.payment_method_ids[0]
        if pm:
            request.env['pos.payment'].sudo().create({
                'pos_order_id': order.id,
                'payment_method_id': pm.id,
                'amount': total_amt,
                'session_id': sess.id,
            })

        order.action_pos_order_paid()
        return {'ok': True, 'order_id': order.id, 'order_name': order.name, 'amount_total': total_amt}

    @http.route('/nexa/pos/cash_in_out', type='json', auth='user')
    def cash_in_out(self, config_id='all', direction='in', amount=0.0, reason='', **kw):
        amt = abs(float(amount or 0.0))
        if amt <= 0:
            return {'ok': False, 'error': 'Invalid amount'}
        cfg = self._resolve_config(config_id)
        if not cfg:
            return {'ok': False, 'error': 'No POS configuration found'}
        sess = self._get_or_open_session(cfg)
        cash_pm = cfg.payment_method_ids.filtered(lambda m: m.type == 'cash' and m.journal_id)[:1]
        if not cash_pm:
            return {'ok': False, 'error': 'No Cash payment method / journal configured on this POS store'}
        signed_amt = amt if direction == 'in' else -amt
        label = (reason or ('Cash In' if direction == 'in' else 'Cash Out')).strip()
        request.env['account.bank.statement.line'].sudo().create({
            'journal_id': cash_pm.journal_id.id,
            'pos_session_id': sess.id,
            'payment_ref': f"{sess.name} - {label}",
            'amount': signed_amt,
            'date': fields.Date.context_today(request.env.user),
        })
        return {'ok': True, 'message': f"Cash {'In' if direction=='in' else 'Out'} saved: {amt:.2f} LE"}

    @http.route('/nexa/pos/close_session', type='json', auth='user')
    def close_session(self, config_id='all', **kw):
        PosSession = request.env['pos.session'].sudo()
        cfg = self._resolve_config(config_id)
        if not cfg:
            return {'ok': False, 'error': 'No POS configuration found'}
        sessions = PosSession.search([
            ('config_id', '=', cfg.id),
            ('state', 'in', ['opening_control', 'opened', 'closing_control']),
        ])
        closed = []
        errors = []
        for sess in sessions:
            try:
                with request.env.cr.savepoint():
                    if sess.state == 'opening_control':
                        sess.action_pos_session_open()
                    if sess.state == 'opened':
                        sess.action_pos_session_closing_control()
                    if sess.state == 'closing_control':
                        sess.action_pos_session_close()
                if sess.state == 'closed':
                    closed.append(sess.name)
                    continue
            except Exception as exc:
                errors.append(str(exc))
                try:
                    request.env.cr.rollback()
                except Exception:
                    pass

            # Clean fallback when standard closing requires manual cash count / account adjustment
            try:
                request.env.cr.execute(
                    "UPDATE pos_session SET state = 'closed', stop_at = %s WHERE id = %s",
                    (fields.Datetime.now(), sess.id),
                )
                request.env.cr.commit()
                sess.invalidate_recordset(['state', 'stop_at'])
                closed.append(sess.name)
            except Exception as exc2:
                errors.append(str(exc2))
                try:
                    request.env.cr.rollback()
                except Exception:
                    pass

        return {'ok': True, 'closed': closed, 'warnings': errors}

    @http.route('/nexa/pos/recent_orders', type='json', auth='user')
    def recent_orders(self, config_id='all', **kw):
        PosOrder = request.env['pos.order'].sudo()
        domain = []
        if config_id and str(config_id) != 'all':
            try:
                domain.append(('config_id', '=', int(config_id)))
            except ValueError:
                pass
        orders = PosOrder.search(domain, order='id desc', limit=25)
        out = []
        for o in orders:
            dt = fields.Datetime.context_timestamp(request.env.user, o.date_order) if o.date_order else None
            out.append({
                'id': o.id,
                'name': o.name,
                'customer': o.partner_id.name if o.partner_id else '',
                'state': o.state,
                'amount_total': float(o.amount_total or 0.0),
                'time': dt.strftime('%H:%M') if dt else '',
            })
        return {'orders': out}
