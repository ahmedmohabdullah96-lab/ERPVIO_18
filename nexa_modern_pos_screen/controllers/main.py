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
      --orange-deep: #ea580c;
      --indigo: #6366f1;
      --pink: #db2777;
      --blue: #2563eb;
      --cyan: #0284c7;
      --navy: #0f172a;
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

    /* ---- Top Bar (Exact Freshmart Style) ---- */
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
    .tb-left, .tb-right { display: flex; align-items: center; gap: 10px; }
    .brand { display: flex; align-items: center; gap: 8px; text-decoration: none; color: var(--text); }
    .brand img { width: 34px; height: 34px; border-radius: 8px; object-fit: contain; border: 1px solid var(--border); padding: 2px; }
    .brand strong { font-size: 16px; font-weight: 800; color: var(--teal-dark); }
    .clock-pill {
      background: var(--teal);
      color: #fff;
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 700;
      font-variant-numeric: tabular-nums;
      letter-spacing: 0.4px;
    }
    .tb-btn {
      border: 1px solid var(--border);
      background: #fff;
      color: var(--text);
      padding: 7px 13px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .tb-btn.purple { background: #6366f1; color: #fff; border-color: #6366f1; }
    .tb-btn.dark { background: #111827; color: #fff; border-color: #111827; }
    .tb-btn.orange-icon { background: #ea580c; color: #fff; border-color: #ea580c; padding: 7px 10px; }
    .tb-select {
      border: 1px solid var(--border);
      background: #fff;
      color: var(--text);
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }
    .avatar {
      width: 34px; height: 34px; border-radius: 8px;
      background: #0f766e; color: #fff;
      display: flex; align-items: center; justify-content: center;
      font-weight: 800; font-size: 13px;
    }

    /* ---- Main Split Layout (Always side-by-side on standard screens) ---- */
    .workspace {
      display: grid;
      grid-template-columns: minmax(0, 1fr) clamp(320px, 32vw, 410px);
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
      display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px;
      margin-bottom: 14px;
    }
    .welcome-row h1 { font-size: 18px; font-weight: 800; color: #111827; }
    .welcome-row .date { font-size: 12px; color: var(--muted); }
    .search-wrap { display: flex; align-items: center; gap: 8px; }
    .search-input {
      width: 240px; padding: 8px 14px; border: 1px solid var(--border);
      border-radius: 8px; background: #fff; font-size: 12.5px; outline: none;
    }
    .search-input:focus { border-color: var(--teal); }
    .view-all-btn {
      background: #f59e0b; color: #fff; border: none; padding: 8px 14px;
      border-radius: 8px; font-size: 12px; font-weight: 700; cursor: pointer;
    }

    /* Categories Strip */
    .cats-strip {
      display: flex; gap: 8px; overflow-x: auto; padding-bottom: 10px; margin-bottom: 12px;
    }
    .cat-pill {
      flex: 0 0 auto;
      background: #fff;
      border: 1.5px solid var(--border);
      border-radius: 10px;
      padding: 8px 13px;
      font-size: 12px;
      font-weight: 700;
      color: #374151;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.14s ease;
    }
    .cat-pill:hover { border-color: #f59e0b; }
    .cat-pill.active {
      border-color: #f59e0b;
      background: #fffbeb;
      color: #111827;
      box-shadow: 0 2px 8px rgba(245, 158, 11, 0.18);
    }

    /* 5-Column Responsive Product Grid */
    .products-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(148px, 1fr));
      gap: 11px;
    }
    .p-card {
      background: #fff;
      border: 1.5px solid var(--border);
      border-radius: 12px;
      padding: 10px;
      cursor: pointer;
      position: relative;
      transition: all 0.15s ease;
      display: flex;
      flex-direction: column;
    }
    .p-card:hover { transform: translateY(-2px); box-shadow: 0 8px 20px rgba(15,23,42,0.08); }
    .p-card.in-cart {
      border: 2px solid #f59e0b;
      box-shadow: 0 6px 16px rgba(245, 158, 11, 0.18);
    }
    .p-img-wrap {
      position: relative;
      background: #f3f4f6;
      border-radius: 9px;
      height: 118px;
      overflow: hidden;
      margin-bottom: 9px;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .p-img-wrap img { width: 100%; height: 100%; object-fit: cover; }
    .p-badge {
      position: absolute;
      top: 7px; right: 7px;
      width: 22px; height: 22px;
      border-radius: 50%;
      background: #10b981;
      color: #fff;
      font-weight: 900;
      font-size: 14px;
      display: flex; align-items: center; justify-content: center;
      box-shadow: 0 2px 6px rgba(0,0,0,0.18);
    }
    .p-card.in-cart .p-badge { background: #ef4444; }
    .p-name {
      font-size: 12.5px; font-weight: 700; color: #111827;
      margin-bottom: 8px; line-height: 1.3;
      min-height: 32px;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
    }
    .p-meta {
      margin-top: auto;
      display: flex; align-items: center; justify-content: space-between;
      font-size: 12px;
    }
    .p-price { font-weight: 800; color: #0d9488; }
    .p-stock { font-weight: 700; color: #db2777; font-size: 11px; }

    /* ---- Right Checkout Sidebar ---- */
    .right-pane {
      background: #ffffff;
      border-left: 1px solid var(--border);
      padding: 12px 14px 14px;
      display: flex;
      flex-direction: column;
      height: 100%;
      overflow-y: auto;
    }
    .cart-items { flex: 1; overflow-y: auto; min-height: 90px; margin-bottom: 8px; }
    .cart-empty { text-align: center; color: #9ca3af; padding: 36px 10px; font-size: 13px; }
    .c-row {
      display: grid;
      grid-template-columns: 1fr auto auto auto;
      gap: 8px;
      align-items: center;
      padding: 9px 2px;
      border-bottom: 1px solid #f3f4f6;
    }
    .c-title { font-size: 12.5px; font-weight: 700; color: #111827; line-height: 1.25; }
    .c-unit { font-size: 11px; color: var(--muted); }
    .stepper {
      display: inline-flex; align-items: center; gap: 6px;
      background: #f3f4f6; border-radius: 999px; padding: 2px 5px;
    }
    .step-btn {
      width: 20px; height: 20px; border-radius: 50%;
      border: 1px solid #cbd5e1; background: #fff; color: #111827;
      font-weight: 800; font-size: 12px; cursor: pointer; line-height: 1;
    }
    .step-qty { font-size: 12px; font-weight: 800; min-width: 14px; text-align: center; }
    .c-total { font-size: 13px; font-weight: 800; color: #111827; min-width: 62px; text-align: right; }
    .del-btn { background: none; border: none; color: #9ca3af; cursor: pointer; font-size: 14px; }
    .del-btn:hover { color: #dc2626; }

    /* Summary Card */
    .summary-card {
      background: #f9fafb;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 7px 10px;
      margin-bottom: 8px;
      font-size: 12px;
    }
    .s-line { display: flex; justify-content: space-between; padding: 2px 0; color: #374151; }
    .s-line.disc { color: #dc2626; font-weight: 700; }
    .s-line.grand {
      margin-top: 4px; padding-top: 6px;
      border-top: 1px solid var(--border);
      font-size: 14px; font-weight: 900; color: #111827;
    }

    /* 3x3 Vibrant Color-Coded Action Buttons */
    .actions-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 6px;
      margin-bottom: 10px;
    }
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
    .a-royal { background: #4f46e5; }
    .a-red { background: #dc2626; }

    /* Payment Methods Row */
    .pay-label { font-size: 12px; font-weight: 800; color: #111827; margin-bottom: 6px; }
    .pay-methods {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 5px;
      margin-bottom: 9px;
    }
    .pm-card {
      border: 1.5px solid var(--border);
      background: #fff;
      border-radius: 9px;
      padding: 6px 2px;
      text-align: center;
      cursor: pointer;
      font-size: 10.5px;
      font-weight: 700;
      color: #374151;
      transition: all 0.14s;
    }
    .pm-card .ico { font-size: 16px; display: block; margin-bottom: 1px; }
    .pm-card.active {
      border-color: var(--teal);
      background: #f0fdfa;
      color: var(--teal-dark);
      box-shadow: 0 3px 10px rgba(13, 148, 136, 0.18);
    }

    /* Giant Pay Button */
    .pay-btn {
      width: 100%;
      background: var(--teal);
      color: #fff;
      border: none;
      border-radius: 10px;
      padding: 13px;
      font-size: 15px;
      font-weight: 800;
      cursor: pointer;
      box-shadow: 0 6px 16px rgba(13, 148, 136, 0.3);
    }
    .pay-btn:hover { background: var(--teal-dark); }

    /* Modals & Print */
    .modal-bg {
      display: none; position: fixed; inset: 0; background: rgba(15,23,42,0.65);
      z-index: 60; align-items: center; justify-content: center; padding: 20px;
    }
    .modal-bg.open { display: flex; }
    .modal-box {
      background: #fff; border-radius: 16px; width: 100%; max-width: 460px;
      padding: 22px; box-shadow: 0 24px 48px rgba(0,0,0,0.3);
    }
    .modal-box h3 { font-size: 17px; font-weight: 800; margin-bottom: 10px; color: var(--teal-dark); }

    @media print {
      .topbar, .left-pane, .right-pane { display: none !important; }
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
      <div class="clock-pill" id="liveClock">00:00:00</div>
    </div>
    <div class="tb-right">
      <a href="/odoo/point-of-sale" class="tb-btn purple">🌐 Dashboard</a>
      <select id="storeSelect" class="tb-select"></select>
      <button class="tb-btn orange-icon" title="Calculator / Barcode" onclick="document.getElementById('searchInput').focus()">🧮</button>
      <button class="tb-btn dark" onclick="toggleFull()">Maximize</button>
      <button class="tb-btn" onclick="loadStoreData()" title="Refresh">↻</button>
      <div class="avatar" id="userAvatar">A</div>
    </div>
  </header>

  <main class="workspace">
    <section class="left-pane">
      <div class="welcome-row">
        <div>
          <h1 id="welcomeText">Welcome, Administrator</h1>
          <div class="date" id="liveDate">Thursday, December 31, 2026</div>
        </div>
        <div class="search-wrap">
          <input id="searchInput" class="search-input" type="text" placeholder="🔍 Search Product or Barcode..." />
          <button class="view-all-btn" onclick="selectCategory('all')">View All Categories</button>
        </div>
      </div>

      <div class="cats-strip" id="catsStrip"></div>
      <div class="products-grid" id="productsGrid"></div>
    </section>

    <aside class="right-pane">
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
        <button class="act-btn a-teal" onclick="setDiscount()">% Discount</button>
        <button class="act-btn a-indigo" onclick="toggleTax()">🧾 Tax</button>
        <button class="act-btn a-pink" onclick="setShipping()">🚚 Shipping</button>
        <button class="act-btn a-orange" onclick="holdOrder()">⏸ Hold</button>
        <button class="act-btn a-blue" onclick="clearCart()">🗑 Void</button>
        <button class="act-btn a-cyan" onclick="openReceipt()">🖨 Payment</button>
        <button class="act-btn a-navy" onclick="showHeld()">🛒 View Orders</button>
        <button class="act-btn a-royal" onclick="resetAll()">↻ Reset</button>
        <button class="act-btn a-red" onclick="clearCart()">↺ Transaction</button>
      </div>

      <div class="pay-label">Select Payment</div>
      <div class="pay-methods" id="payMethods">
        <div class="pm-card active" data-pm="Cash" onclick="pickPay('Cash')"><span class="ico">💵</span>Cash</div>
        <div class="pm-card" data-pm="Card" onclick="pickPay('Card')"><span class="ico">💳</span>Card</div>
        <div class="pm-card" data-pm="Instapay" onclick="pickPay('Instapay')"><span class="ico">📱</span>Instapay</div>
        <div class="pm-card" data-pm="Points" onclick="pickPay('Points')"><span class="ico">⭐</span>Points</div>
        <div class="pm-card" data-pm="Cheque" onclick="pickPay('Cheque')"><span class="ico">🧾</span>Cheque</div>
      </div>

      <button class="pay-btn" id="payBtn" onclick="payNow()">Pay : 0.00 LE</button>
    </aside>
  </main>

  <div class="modal-bg" id="receiptModal">
    <div class="modal-box" id="receiptContent"></div>
  </div>

  <script>
    let allProducts = [];
    let allCategories = [];
    let allStores = [];
    const urlParams = new URLSearchParams(window.location.search);
    let activeStore = urlParams.get('config_id') || 'all';
    let activeCat = 'all';
    let searchTerm = '';
    let cart = [];
    let heldOrders = [];
    let payMethod = 'Cash';
    let discPercent = 0;
    let shippingFee = 0;
    let taxEnabled = true;

    function tickClock() {
      const now = new Date();
      document.getElementById('liveClock').textContent = now.toLocaleTimeString('en-GB');
      document.getElementById('liveDate').textContent = now.toLocaleDateString('en-US', {
        weekday: 'long', year: 'numeric', month: 'long', day: 'numeric'
      });
    }
    setInterval(tickClock, 1000);
    tickClock();

    function toggleFull() {
      if (!document.fullscreenElement) document.documentElement.requestFullscreen?.();
      else document.exitFullscreen?.();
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

    function esc(s) {
      return String(s || '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
    }

    async function loadStoreData() {
      const res = await rpc('/nexa/pos/data', { config_id: activeStore });
      allProducts = res.products || [];
      allCategories = res.categories || [];
      allStores = res.stores || [];
      if (res.user_name) {
        document.getElementById('welcomeText').textContent = 'Welcome, ' + res.user_name;
        document.getElementById('userAvatar').textContent = res.user_name.charAt(0).toUpperCase();
      }
      const sel = document.getElementById('storeSelect');
      if (sel.options.length !== allStores.length + 1) {
        sel.innerHTML = '<option value="all">🏪 All Stores</option>' +
          allStores.map(s => `<option value="${s.id}">${esc(s.name)}</option>`).join('');
      }
      sel.value = String(activeStore);
      renderCategories();
      renderProducts();
    }

    function renderCategories() {
      const icons = ['📦','☕','🍽️','🎧','🛒','👕','✨'];
      const strip = document.getElementById('catsStrip');
      strip.innerHTML = `<button class="cat-pill ${activeCat==='all'?'active':''}" onclick="selectCategory('all')">⊞ All Categories</button>` +
        allCategories.map((c, i) => `
          <button class="cat-pill ${String(activeCat)===String(c.id)?'active':''}" onclick="selectCategory('${c.id}')">
            ${icons[(i+1)%icons.length]} ${esc(c.name.split('/')[0].trim())}
          </button>
        `).join('');
    }

    function selectCategory(id) {
      activeCat = id;
      renderCategories();
      renderProducts();
    }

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
          </div>
        `;
      }).join('');
    }

    function addToCart(id) {
      const p = allProducts.find(x => x.id === id);
      if (!p) return;
      const ex = cart.find(i => i.id === id);
      if (ex) ex.qty += 1;
      else cart.push({ id: p.id, name: p.name, price: p.price, qty: 1 });
      renderCart();
      renderProducts();
    }

    function stepQty(idx, delta) {
      cart[idx].qty += delta;
      if (cart[idx].qty <= 0) cart.splice(idx, 1);
      renderCart();
      renderProducts();
    }

    function removeLine(idx) {
      cart.splice(idx, 1);
      renderCart();
      renderProducts();
    }

    function getTotals() {
      const sub = cart.reduce((s, i) => s + i.price * i.qty, 0);
      const disc = sub * (discPercent / 100);
      const afterDisc = Math.max(0, sub - disc);
      const tax = taxEnabled ? afterDisc * 0.14 : 0;
      const grand = afterDisc + tax + shippingFee;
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
              <div class="c-unit">Price: ${Number(i.price).toFixed(2)} LE</div>
            </div>
            <div class="stepper">
              <button class="step-btn" onclick="stepQty(${idx}, -1)">−</button>
              <span class="step-qty">${i.qty}</span>
              <button class="step-btn" onclick="stepQty(${idx}, 1)">+</button>
            </div>
            <div class="c-total">${(i.price * i.qty).toFixed(0)} LE</div>
            <button class="del-btn" onclick="removeLine(${idx})">🗑</button>
          </div>
        `).join('');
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

    function pickPay(m) {
      payMethod = m;
      document.querySelectorAll('.pm-card').forEach(c => c.classList.toggle('active', c.dataset.pm === m));
    }
    function setDiscount() {
      const v = prompt('Discount percentage (%):', discPercent);
      if (v !== null && !isNaN(parseFloat(v))) { discPercent = Math.max(0, Math.min(100, parseFloat(v))); renderCart(); }
    }
    function setShipping() {
      const v = prompt('Shipping fee (LE):', shippingFee);
      if (v !== null && !isNaN(parseFloat(v))) { shippingFee = Math.max(0, parseFloat(v)); renderCart(); }
    }
    function toggleTax() { taxEnabled = !taxEnabled; renderCart(); }
    function clearCart() { cart = []; renderCart(); renderProducts(); }
    function resetAll() { cart = []; discPercent = 0; shippingFee = 0; taxEnabled = true; renderCart(); renderProducts(); }

    function holdOrder() {
      if (!cart.length) return;
      heldOrders.push({ time: new Date().toLocaleTimeString('en-GB'), items: JSON.parse(JSON.stringify(cart)), total: getTotals().grand });
      clearCart();
      alert('Order held! Total held orders: ' + heldOrders.length);
    }

    function showHeld() {
      if (!heldOrders.length) { alert('No held orders.'); return; }
      const html = heldOrders.map((h, i) => `
        <div style="display:flex;justify-content:space-between;align-items:center;padding:8px;border-bottom:1px solid #e5e7eb;">
          <span>#${i+1} • ${h.time} (${h.items.length} items) — <strong>${h.total.toFixed(2)} LE</strong></span>
          <button class="tb-btn purple" onclick="restoreHeld(${i})">Restore</button>
        </div>
      `).join('');
      document.getElementById('receiptContent').innerHTML = `
        <h3>Held Orders</h3>${html}
        <button class="pay-btn no-print" style="margin-top:12px" onclick="closeModal()">Close</button>`;
      document.getElementById('receiptModal').classList.add('open');
    }

    function restoreHeld(i) {
      cart = heldOrders[i].items;
      heldOrders.splice(i, 1);
      closeModal();
      renderCart();
      renderProducts();
    }

    function openReceipt(paid = false) {
      if (!cart.length && !paid) { alert('Cart is empty!'); return; }
      const t = getTotals();
      const rows = cart.map(i => `
        <div style="display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px dashed #e5e7eb;font-size:12.5px;">
          <span>${i.qty}× ${esc(i.name.split('|')[0].trim())}</span>
          <strong>${(i.price*i.qty).toFixed(2)} LE</strong>
        </div>`).join('');
      document.getElementById('receiptContent').innerHTML = `
        <div style="text-align:center;border-bottom:2px solid #0d9488;padding-bottom:10px;margin-bottom:10px;">
          <img src="/web/image?model=res.company&id=1&field=logo" style="height:46px;border-radius:8px;margin-bottom:4px;" />
          <h3 style="margin:0;color:#0f766e;">NEXA Retail Group</h3>
          <div style="font-size:11.5px;color:#6b7280;">Cairo, Egypt • Hotline: 19999</div>
        </div>
        ${rows}
        <div style="margin-top:10px;font-size:13px;">
          <div style="display:flex;justify-content:space-between;"><span>Sub Total</span><span>${t.sub.toFixed(2)} LE</span></div>
          <div style="display:flex;justify-content:space-between;"><span>Tax (14%)</span><span>${t.tax.toFixed(2)} LE</span></div>
          <div style="display:flex;justify-content:space-between;"><span>Discount</span><span>-${t.disc.toFixed(2)} LE</span></div>
          <div style="display:flex;justify-content:space-between;font-size:16px;font-weight:900;color:#0d9488;margin-top:6px;">
            <span>Grand Total</span><span>${t.grand.toFixed(2)} LE</span>
          </div>
          <div style="margin-top:8px;text-align:center;font-weight:700;color:#059669;">
            ${paid ? '✅ Paid via ' + payMethod : 'Preview — ' + payMethod}
          </div>
        </div>
        <div style="display:flex;gap:8px;margin-top:14px;" class="no-print">
          <button class="pay-btn" onclick="window.print()">🖨 Print Receipt</button>
          <button class="tb-btn dark" onclick="closeModal(${paid ? 'true' : 'false'})">Close</button>
        </div>`;
      document.getElementById('receiptModal').classList.add('open');
    }

    function payNow() {
      if (!cart.length) { alert('Please add at least one product first.'); return; }
      openReceipt(true);
    }

    function closeModal(reset = false) {
      document.getElementById('receiptModal').classList.remove('open');
      if (reset) clearCart();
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

    @http.route('/nexa/pos/data', type='json', auth='user')
    def modern_pos_data(self, config_id='all', **kw):
        PosConfig = request.env['pos.config'].sudo()
        PosCategory = request.env['pos.category'].sudo()
        Product = request.env['product.product'].sudo()

        stores = PosConfig.search([])
        store_list = [{'id': s.id, 'name': s.name} for s in stores]

        allowed_categ_ids = None
        if config_id and str(config_id) != 'all':
            try:
                cfg = PosConfig.browse(int(config_id))
                if cfg.exists() and cfg.limit_categories and cfg.iface_available_categ_ids:
                    allowed_categ_ids = cfg.iface_available_categ_ids.ids
            except ValueError:
                pass

        categ_domain = [('id', 'in', allowed_categ_ids)] if allowed_categ_ids else []
        categs = PosCategory.search(categ_domain)

        prod_domain = [('available_in_pos', '=', True)]
        if allowed_categ_ids:
            prod_domain.append(('pos_categ_ids', 'in', allowed_categ_ids))
        prods = Product.search(prod_domain, order='default_code asc, name asc')

        return {
            'user_name': request.env.user.name or 'Administrator',
            'stores': store_list,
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
