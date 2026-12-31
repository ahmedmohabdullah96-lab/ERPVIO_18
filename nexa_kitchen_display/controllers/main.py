# -*- coding: utf-8 -*-
from datetime import datetime, timedelta
from odoo import http, fields
from odoo.http import request


KDS_HTML = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NEXA Kitchen Display (KDS) — شاشة المطبخ</title>
  <style>
    :root {
      --bg: #0b1120;
      --surface: #111827;
      --card: #1e293b;
      --border: #334155;
      --text: #f8fafc;
      --muted: #94a3b8;
      --teal: #0d9488;
      --teal-dark: #0f766e;
      --amber: #f59e0b;
      --green: #10b981;
      --red: #ef4444;
      --blue: #3b82f6;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Cairo", "Segoe UI", Tahoma, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }

    /* Top Bar */
    .topbar {
      background: linear-gradient(90deg, #0f172a 0%, #0f766e 100%);
      border-bottom: 2px solid #14b8a6;
      padding: 12px 22px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      position: sticky;
      top: 0;
      z-index: 20;
    }
    .brand { display: flex; align-items: center; gap: 12px; }
    .brand-icon {
      width: 44px; height: 44px; border-radius: 12px;
      background: rgba(255,255,255,0.14);
      border: 1px solid rgba(255,255,255,0.28);
      display: flex; align-items: center; justify-content: center;
      font-size: 24px;
    }
    .brand h1 { font-size: 19px; font-weight: 800; }
    .brand p { font-size: 11.5px; color: #ccfbf1; }

    .controls { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
    .clock {
      background: rgba(0,0,0,0.28);
      border: 1px solid rgba(255,255,255,0.2);
      padding: 6px 14px;
      border-radius: 999px;
      font-weight: 800;
      font-size: 14px;
      direction: ltr;
      font-variant-numeric: tabular-nums;
    }
    select, .ctrl-btn {
      background: #0f172a;
      color: #fff;
      border: 1px solid #475569;
      padding: 7px 12px;
      border-radius: 10px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }
    .ctrl-btn:hover, select:hover { border-color: #14b8a6; }
    .ctrl-btn.on { background: #0f766e; border-color: #2dd4bf; }

    /* Stats & Filters */
    .subbar {
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 12px 22px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
    }
    .tabs { display: flex; gap: 8px; flex-wrap: wrap; }
    .tab {
      background: var(--card);
      color: #cbd5e1;
      border: 1px solid var(--border);
      padding: 7px 15px;
      border-radius: 999px;
      cursor: pointer;
      font-weight: 700;
      font-size: 12.5px;
      display: flex;
      align-items: center;
      gap: 7px;
      transition: all 0.15s;
    }
    .tab .cnt {
      background: rgba(255,255,255,0.12);
      padding: 1px 8px;
      border-radius: 999px;
      font-size: 11.5px;
    }
    .tab.active { background: var(--teal); color: #fff; border-color: #2dd4bf; }
    .live-dot {
      display: inline-flex; align-items: center; gap: 6px;
      font-size: 12px; color: #34d399; font-weight: 700;
    }
    .dot {
      width: 9px; height: 9px; border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 0 4px rgba(16,185,129,0.22);
      animation: pulse 1.6s infinite;
    }
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.45; }
    }

    /* Tickets Grid */
    main { padding: 20px 22px 40px; flex: 1; }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 16px;
    }
    .empty {
      grid-column: 1 / -1;
      text-align: center;
      padding: 70px 20px;
      color: var(--muted);
      border: 2px dashed var(--border);
      border-radius: 16px;
      background: rgba(30,41,59,0.45);
    }
    .empty .emoji { font-size: 54px; margin-bottom: 10px; }
    .empty h2 { color: #e2e8f0; margin-bottom: 6px; }

    .ticket {
      background: var(--card);
      border: 1px solid var(--border);
      border-top: 6px solid var(--blue);
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      box-shadow: 0 12px 24px rgba(0,0,0,0.3);
      transition: transform 0.15s;
    }
    .ticket.state-new { border-top-color: var(--blue); }
    .ticket.state-preparing { border-top-color: var(--amber); }
    .ticket.state-ready { border-top-color: var(--green); }
    .ticket.state-done { border-top-color: #64748b; opacity: 0.78; }

    .t-head {
      padding: 12px 14px;
      background: rgba(15,23,42,0.55);
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
    }
    .t-num { font-size: 20px; font-weight: 800; color: #fff; direction: ltr; }
    .t-table {
      font-size: 12px; font-weight: 800;
      background: #0f766e; color: #ccfbf1;
      padding: 3px 10px; border-radius: 999px;
    }
    .t-meta {
      padding: 6px 14px;
      font-size: 11.5px;
      color: var(--muted);
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px dashed var(--border);
    }
    .timer {
      padding: 2px 9px;
      border-radius: 999px;
      font-weight: 800;
      font-size: 11.5px;
      direction: ltr;
    }
    .timer.ok { background: rgba(16,185,129,0.18); color: #6ee7b7; }
    .timer.warn { background: rgba(245,158,11,0.2); color: #fcd34d; }
    .timer.late { background: rgba(239,68,68,0.25); color: #fca5a5; }

    .t-items {
      padding: 12px 14px;
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .item {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding-bottom: 7px;
      border-bottom: 1px dashed rgba(148,163,184,0.2);
    }
    .item:last-child { border-bottom: none; padding-bottom: 0; }
    .qty {
      min-width: 34px;
      height: 30px;
      border-radius: 8px;
      background: #0f172a;
      border: 1px solid #475569;
      color: #fbbf24;
      font-weight: 800;
      font-size: 14px;
      display: flex; align-items: center; justify-content: center;
      direction: ltr;
    }
    .item-name { font-size: 14px; font-weight: 700; color: #f8fafc; line-height: 1.35; }
    .item-note {
      font-size: 11.5px; color: #fcd34d;
      background: rgba(245,158,11,0.12);
      border-right: 3px solid #f59e0b;
      padding: 2px 7px; margin-top: 3px; border-radius: 4px;
    }

    .t-actions {
      padding: 10px 12px;
      background: rgba(15,23,42,0.5);
      border-top: 1px solid var(--border);
      display: flex;
      gap: 8px;
    }
    .btn {
      flex: 1;
      border: none;
      padding: 9px 10px;
      border-radius: 9px;
      font-weight: 800;
      font-size: 13px;
      cursor: pointer;
      color: #fff;
      transition: filter 0.15s;
    }
    .btn:hover { filter: brightness(1.1); }
    .btn-prep { background: var(--amber); color: #0f172a; }
    .btn-ready { background: var(--green); color: #052e16; }
    .btn-done { background: #475569; color: #fff; }
    .btn-back { flex: 0 0 auto; background: #0f172a; border: 1px solid #475569; padding: 9px 12px; }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="brand">
      <div class="brand-icon">🍳</div>
      <div>
        <h1>NEXA Kitchen Display (KDS) — شاشة المطبخ المباشرة</h1>
        <p>متصلة لحظياً مع طلبات نقاط البيع في Odoo 18</p>
      </div>
    </div>
    <div class="controls">
      <select id="shopFilter">
        <option value="all">كل نقاط البيع</option>
      </select>
      <button id="soundBtn" class="ctrl-btn on">🔔 التنبيه: مفعل</button>
      <button id="refreshBtn" class="ctrl-btn">↻ تحديث</button>
      <a href="/odoo/point-of-sale" class="ctrl-btn" style="text-decoration:none;display:inline-flex;align-items:center;">← شاشة الطلبات POS</a>
      <div class="clock" id="clock">--:--:--</div>
    </div>
  </header>

  <section class="subbar">
    <div class="tabs" id="stateTabs">
      <button class="tab active" data-state="active">الطلبات النشطة <span class="cnt" id="cntActive">0</span></button>
      <button class="tab" data-state="new">جديد <span class="cnt" id="cntNew">0</span></button>
      <button class="tab" data-state="preparing">جاري التحضير <span class="cnt" id="cntPrep">0</span></button>
      <button class="tab" data-state="ready">جاهز للتقديم <span class="cnt" id="cntReady">0</span></button>
      <button class="tab" data-state="done">تم التسليم <span class="cnt" id="cntDone">0</span></button>
    </div>
    <div class="live-dot"><span class="dot"></span> مزامنة حيّة كل 3 ثوانٍ</div>
  </section>

  <main>
    <div class="grid" id="ordersGrid">
      <div class="empty">
        <div class="emoji">⏳</div>
        <h2>جاري تحميل الطلبات...</h2>
      </div>
    </div>
  </main>

  <script>
    let allOrders = [];
    let knownOrderIds = new Set();
    let firstLoad = true;
    let currentFilter = 'active';
    let selectedConfig = 'all';
    let soundEnabled = true;

    function updateClock() {
      const now = new Date();
      document.getElementById('clock').textContent = now.toLocaleTimeString('en-GB');
    }
    setInterval(updateClock, 1000);
    updateClock();

    function playChime() {
      if (!soundEnabled) return;
      try {
        const ctx = new (window.AudioContext || window.webkitAudioContext)();
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(880, ctx.currentTime);
        osc.frequency.setValueAtTime(1175, ctx.currentTime + 0.14);
        gain.gain.setValueAtTime(0.18, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.45);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.45);
      } catch (e) {}
    }

    async function rpc(url, params) {
      const res = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: params || {} })
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error.message || 'RPC Error');
      return data.result;
    }

    async function fetchOrders() {
      try {
        const result = await rpc('/nexa/kitchen/orders', { config_id: selectedConfig });
        allOrders = result.orders || [];

        // Populate shop selector once / keep selection
        const sel = document.getElementById('shopFilter');
        const currentVal = sel.value;
        const configs = result.configs || [];
        if (sel.options.length !== configs.length + 1) {
          sel.innerHTML = '<option value="all">كل نقاط البيع</option>' +
            configs.map(c => `<option value="${c.id}">${c.name}</option>`).join('');
          sel.value = currentVal || 'all';
        }

        // Detect new orders for chime
        let hasNew = false;
        for (const o of allOrders) {
          if (!knownOrderIds.has(o.id)) {
            if (!firstLoad && o.kitchen_state === 'new') hasNew = true;
            knownOrderIds.add(o.id);
          }
        }
        firstLoad = false;
        if (hasNew) playChime();

        render();
      } catch (err) {
        console.error(err);
      }
    }

    async function setState(orderId, state) {
      try {
        await rpc('/nexa/kitchen/update_state', { order_id: orderId, kitchen_state: state });
        const o = allOrders.find(x => x.id === orderId);
        if (o) o.kitchen_state = state;
        render();
      } catch (err) {
        alert('تعذر تحديث حالة الطلب');
      }
    }

    function escapeHtml(s) {
      return String(s || '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
    }

    function render() {
      const counts = { new: 0, preparing: 0, ready: 0, done: 0 };
      allOrders.forEach(o => { if (counts[o.kitchen_state] !== undefined) counts[o.kitchen_state]++; });
      document.getElementById('cntNew').textContent = counts.new;
      document.getElementById('cntPrep').textContent = counts.preparing;
      document.getElementById('cntReady').textContent = counts.ready;
      document.getElementById('cntDone').textContent = counts.done;
      document.getElementById('cntActive').textContent = counts.new + counts.preparing + counts.ready;

      const list = allOrders.filter(o => {
        if (currentFilter === 'active') return o.kitchen_state !== 'done';
        return o.kitchen_state === currentFilter;
      });

      const grid = document.getElementById('ordersGrid');
      if (!list.length) {
        grid.innerHTML = `
          <div class="empty">
            <div class="emoji">🍽️</div>
            <h2>لا توجد طلبات في هذا القسم حالياً</h2>
            <p>أي طلب يتم تسجيله من شاشة المطعم (POS) سيظهر هنا تلقائياً خلال ثوانٍ.</p>
          </div>`;
        return;
      }

      grid.innerHTML = list.map(o => {
        const mins = o.elapsed_minutes || 0;
        const tClass = mins >= 10 ? 'late' : (mins >= 5 ? 'warn' : 'ok');
        const stateLabel = {
          new: 'جديد', preparing: 'جاري التحضير', ready: 'جاهز', done: 'تم التسليم'
        }[o.kitchen_state] || o.kitchen_state;

        const itemsHtml = (o.lines || []).map(l => `
          <div class="item">
            <div class="qty">${l.qty}×</div>
            <div>
              <div class="item-name">${escapeHtml(l.product)}</div>
              ${l.note ? `<div class="item-note">ملاحظة: ${escapeHtml(l.note)}</div>` : ''}
            </div>
          </div>
        `).join('');

        let actions = '';
        if (o.kitchen_state === 'new') {
          actions = `<button class="btn btn-prep" onclick="setState(${o.id}, 'preparing')">🔥 بدء التحضير</button>`;
        } else if (o.kitchen_state === 'preparing') {
          actions = `
            <button class="btn btn-back" onclick="setState(${o.id}, 'new')">↩</button>
            <button class="btn btn-ready" onclick="setState(${o.id}, 'ready')">✅ جاهز للتقديم</button>`;
        } else if (o.kitchen_state === 'ready') {
          actions = `
            <button class="btn btn-back" onclick="setState(${o.id}, 'preparing')">↩</button>
            <button class="btn btn-done" onclick="setState(${o.id}, 'done')">🍽️ تم التسليم</button>`;
        } else {
          actions = `<button class="btn btn-back" style="flex:1" onclick="setState(${o.id}, 'new')">↺ إعادة فتح الطلب</button>`;
        }

        return `
          <article class="ticket state-${o.kitchen_state}">
            <div class="t-head">
              <div>
                <div class="t-num">#${escapeHtml(o.tracking_number || o.id)}</div>
                <div style="font-size:11px;color:#94a3b8;">${escapeHtml(o.pos_name)} • ${escapeHtml(stateLabel)}</div>
              </div>
              <div class="t-table">${escapeHtml(o.table || 'سفري / Takeaway')}</div>
            </div>
            <div class="t-meta">
              <span>${escapeHtml(o.time_str)} • ${escapeHtml(o.cashier || 'Cashier')}</span>
              <span class="timer ${tClass}">⏱ ${mins} min</span>
            </div>
            <div class="t-items">${itemsHtml || '<div style="color:#64748b">بدون أصناف</div>'}</div>
            <div class="t-actions">${actions}</div>
          </article>
        `;
      }).join('');
    }

    document.querySelectorAll('#stateTabs .tab').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('#stateTabs .tab').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.dataset.state;
        render();
      });
    });
    document.getElementById('shopFilter').addEventListener('change', (e) => {
      selectedConfig = e.target.value;
      fetchOrders();
    });
    document.getElementById('refreshBtn').addEventListener('click', fetchOrders);
    document.getElementById('soundBtn').addEventListener('click', (e) => {
      soundEnabled = !soundEnabled;
      e.target.classList.toggle('on', soundEnabled);
      e.target.textContent = soundEnabled ? '🔔 التنبيه: مفعل' : '🔕 التنبيه: صامت';
    });

    fetchOrders();
    setInterval(fetchOrders, 3000);
  </script>
</body>
</html>
"""


class NexaKitchenController(http.Controller):

    @http.route('/nexa/kitchen', type='http', auth='user', website=False)
    def kitchen_display(self, **kw):
        return request.make_response(KDS_HTML, headers=[('Content-Type', 'text/html; charset=utf-8')])

    @http.route('/nexa/kitchen/orders', type='json', auth='user')
    def kitchen_orders(self, config_id='all', **kw):
        PosConfig = request.env['pos.config'].sudo()
        PosOrder = request.env['pos.order'].sudo()

        configs = PosConfig.search([])
        config_list = [{'id': c.id, 'name': c.name, 'is_restaurant': bool(getattr(c, 'module_pos_restaurant', False))} for c in configs]

        since = fields.Datetime.now() - timedelta(hours=24)
        domain = [('date_order', '>=', since), ('state', '!=', 'cancel')]
        if config_id and str(config_id) != 'all':
            try:
                domain.append(('config_id', '=', int(config_id)))
            except ValueError:
                pass

        orders = PosOrder.search(domain, order='date_order desc', limit=60)
        now = fields.Datetime.now()
        payload = []
        for o in orders:
            elapsed = 0
            if o.date_order:
                elapsed = max(0, int((now - o.date_order).total_seconds() // 60))
            table_label = ''
            if hasattr(o, 'table_id') and o.table_id:
                tname = o.table_id.table_number if hasattr(o.table_id, 'table_number') else o.table_id.name
                fname = o.table_id.floor_id.name if hasattr(o.table_id, 'floor_id') and o.table_id.floor_id else ''
                table_label = f"{fname} - T{tname}".strip(' -') if fname else f"Table {tname}"
            elif o.partner_id:
                table_label = o.partner_id.name

            lines = []
            for l in o.lines:
                qty = l.qty
                if float(qty).is_integer():
                    qty = int(qty)
                note = getattr(l, 'customer_note', '') or getattr(l, 'note', '') or ''
                lines.append({
                    'product': l.full_product_name or (l.product_id.display_name if l.product_id else ''),
                    'qty': qty,
                    'note': note,
                })

            time_str = ''
            if o.date_order:
                local_dt = fields.Datetime.context_timestamp(request.env.user, o.date_order)
                time_str = local_dt.strftime('%H:%M')

            payload.append({
                'id': o.id,
                'name': o.name,
                'tracking_number': getattr(o, 'tracking_number', '') or o.pos_reference or o.name,
                'pos_name': o.config_id.name if o.config_id else '',
                'table': table_label,
                'cashier': o.user_id.name if o.user_id else '',
                'kitchen_state': o.kitchen_state or 'new',
                'elapsed_minutes': elapsed,
                'time_str': time_str,
                'lines': lines,
            })

        return {'orders': payload, 'configs': config_list}

    @http.route('/nexa/kitchen/update_state', type='json', auth='user')
    def update_state(self, order_id, kitchen_state, **kw):
        allowed = {'new', 'preparing', 'ready', 'done'}
        if kitchen_state not in allowed:
            return {'ok': False, 'error': 'Invalid state'}
        order = request.env['pos.order'].sudo().browse(int(order_id))
        if not order.exists():
            return {'ok': False, 'error': 'Order not found'}
        order.write({'kitchen_state': kitchen_state})
        return {'ok': True, 'id': order.id, 'kitchen_state': kitchen_state}
