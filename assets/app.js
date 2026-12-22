(function () {
  'use strict';
  var KEY = 'betlemske-sirky', mem = {};
  var byId = {}; window.PRODUCTS.forEach(function (p) { byId[p.id] = p; });
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var kc = function (n) { return n.toLocaleString('cs-CZ') + ' Kč'; };

  // Cart lives only in this browser. Unknown or broken values are dropped.
  function read() {
    var raw; try { raw = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { raw = mem; }
    var c = {}; Object.keys(raw).forEach(function (k) { var n = Math.floor(raw[k]); if (byId[k] && n > 0) c[k] = Math.min(n, 99); });
    return c;
  }
  function write(c) { mem = c; try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} count(); }
  function total(c) { return Object.keys(c).reduce(function (s, k) { return s + c[k] * byId[k].price; }, 0); }
  function count() {
    var c = read(), n = Object.keys(c).reduce(function (s, k) { return s + c[k]; }, 0), el = $('[data-count]');
    el.textContent = n; el.hidden = !n;
  }

  // The match in the headline: blow it out and it lights itself again.
  var strike = $('.strike');
  if (strike) strike.addEventListener('click', function () {
    if (strike.classList.contains('out')) return;
    strike.classList.add('out');
    setTimeout(function () { strike.classList.remove('out'); }, 1100);
  });

  // Phone only: strike a match by swiping along the side of the box. It burns for 15 seconds.
  var box2 = $('.striker');
  if (box2) (function () {
    var say = $('#trytext'), left = 40, busy = false, start = null;
    var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function at(x) { box2.style.setProperty('--x', Math.max(0, Math.min(box2.clientWidth - 30, x - 15)) + 'px'); }
    function sparks(x, n) {
      if (calm || !box2.animate) return;
      while (n--) {
        var s = document.createElement('i'); s.className = 'spark'; s.style.left = x + 'px'; s.style.top = (box2.clientHeight - 48) + 'px'; box2.appendChild(s);
        s.animate([{ transform: 'none', opacity: 1 }, { transform: 'translate(' + (Math.random() * 90 - 45) + 'px,' + (-Math.random() * 80 - 10) + 'px) scale(.2)', opacity: 0 }], { duration: 300 + Math.random() * 350, easing: 'ease-out' }).onfinish = s.remove.bind(s);
      }
    }
    function light(x) {
      busy = true; start = null; left = left > 1 ? left - 1 : 40;
      box2.classList.remove('drag'); box2.classList.add('lit'); sparks(x, 16);
      say.innerHTML = 'Hoří. Na svíčku máte zhruba patnáct vteřin.';
      setTimeout(function () {
        box2.classList.replace('lit', 'gone');
        say.innerHTML = 'Dohořela. V krabičce jich zbývá ' + left + '.<br><a href="basic.html">Vzít celou krabičku</a>';
        setTimeout(function () { box2.classList.remove('gone'); box2.style.removeProperty('--x'); busy = false; }, 1800);
      }, 15000);
    }
    box2.addEventListener('pointerdown', function (e) {
      if (busy) return;
      start = { x: e.clientX, t: e.timeStamp, last: e.clientX }; box2.setPointerCapture(e.pointerId); box2.classList.add('drag'); at(e.clientX);
    });
    box2.addEventListener('pointermove', function (e) {
      if (!start) return;
      at(e.clientX); if (Math.abs(e.clientX - start.last) > 22) { start.last = e.clientX; sparks(e.clientX, 2); }
      if (e.timeStamp - start.t > 700) { start.x = e.clientX; start.t = e.timeStamp; }  // too slow, no fire
      else if (Math.abs(e.clientX - start.x) > box2.clientWidth * .4) light(e.clientX);
    });
    function end() {
      if (!start) return;
      start = null; box2.classList.remove('drag'); say.textContent = 'Skoro. Zkuste to rychleji a přes celé škrtátko.';
    }
    box2.addEventListener('pointerup', end); box2.addEventListener('pointercancel', function () { start = null; box2.classList.remove('drag'); });
    box2.addEventListener('click', function (e) { if (e.detail === 0 && !busy) light(box2.clientWidth / 2); });  // keyboard and screen readers
  })();

  // Product detail
  var add = $('[data-add]');
  if (add) {
    var q = 1, out = $('#qty');
    document.querySelectorAll('.buy [data-step]').forEach(function (b) {
      b.addEventListener('click', function () { q = Math.max(1, Math.min(99, q + Number(b.dataset.step))); out.textContent = q; });
    });
    add.addEventListener('click', function () {
      var c = read(), id = add.dataset.add; c[id] = Math.min(99, (c[id] || 0) + q); write(c);
      $('#added').innerHTML = 'Přidáno. <a href="kosik.html">Přejít do košíku</a>';
    });
    document.querySelectorAll('[data-img]').forEach(function (b) {
      b.addEventListener('click', function () {
        $('#main').src = 'assets/img/' + b.dataset.img; $('#main').alt = b.getAttribute('aria-label');
        $('#picnote').textContent = b.dataset.note; $('#picnote').hidden = !b.dataset.note;
        document.querySelectorAll('[data-img]').forEach(function (x) { x.removeAttribute('aria-current'); });
        b.setAttribute('aria-current', 'true');
      });
    });
  }

  // Cart
  var box = $('#cart');
  // Offer the jar until it is in the cart.
  function extra(c) {
    return window.PRODUCTS.filter(function (p) { return p.addon && !c[p.id]; }).map(function (p) {
      return '<div class="extra"><a href="' + p.id + '.html"><img src="assets/img/' + p.images[0][0] + '" alt="" width="120" height="120"></a>' +
        '<div><a href="' + p.id + '.html"><b>' + p.name + '</b></a><p>' + p.claim + '</p></div>' +
        '<div class="offer"><b>' + kc(p.price) + '</b><button class="btn small" type="button" data-act="add" data-id="' + p.id + '" aria-label="Přidat ' + p.name + '">Přidat</button></div></div>';
    }).join('');
  }
  function render() {
    var c = read(), ids = window.PRODUCTS.map(function (p) { return p.id; }).filter(function (id) { return c[id]; });
    if (!ids.length) {
      box.innerHTML = '<div class="empty"><p class="lead">Zatím tu nic není. Světlo si připravte předem, průvan se neohlašuje.</p><a class="btn" href="index.html#sirky">Vybrat sirky</a></div>';
      return;
    }
    box.innerHTML = ids.map(function (id) {
      var p = byId[id];
      return '<div class="line"><a href="' + id + '.html"><img src="assets/img/' + p.images[0][0] + '" alt="" width="120" height="120"></a>' +
        '<div><a href="' + id + '.html"><b>' + p.name + '</b></a><br><button class="link" type="button" data-act="del" data-id="' + id + '" aria-label="Odebrat ' + p.name + '">Odebrat</button></div>' +
        '<div class="qty"><button type="button" data-act="-1" data-id="' + id + '" aria-label="Ubrat">−</button><output>' + c[id] + '</output><button type="button" data-act="1" data-id="' + id + '" aria-label="Přidat">+</button></div>' +
        '<div class="sum">' + kc(p.price * c[id]) + '</div></div>';
    }).join('') +
      (c.basic >= 3 ? '<p class="tip">Tři krabičky basic vyjdou levněji jako balení 3 za cenu 2. <button class="link" type="button" data-act="swap">Vyměnit a ušetřit ' + kc(Math.floor(c.basic / 3) * (3 * byId.basic.price - byId.trojbaleni.price)) + '</button></p>' : '') +
      extra(c) +
      '<dl class="total"><dt>Doprava</dt><dd>Zdarma</dd><dt class="big">Celkem</dt><dd class="big">' + kc(total(c)) + '</dd></dl>' +
      '<div class="pay"><a href="index.html#sirky">Vybrat další sirky</a><a class="btn" href="misto-sirek.html">K pokladně</a></div>';
  }
  // Counts what was in the cart, with nothing about the visitor. The same cart counts once per visit.
  function countCart() {
    var d = box.dataset, c = read(); if (!d.countId || !navigator.sendBeacon) return;
    var text = window.PRODUCTS.filter(function (p) { return c[p.id]; }).map(function (p) { return c[p.id] + 'x ' + p.id; }).join(', ') + ' | ' + total(c) + ' Kč';
    try { if (sessionStorage.getItem(KEY) === text) return; sessionStorage.setItem(KEY, text); } catch (e) {}
    var f = new URLSearchParams(); f.set(d.countEntry, text);
    navigator.sendBeacon('https://docs.google.com/forms/d/e/' + d.countId + '/formResponse', f);
  }
  if (box) {
    render();
    box.addEventListener('click', function (e) { if (e.target.closest('.pay .btn')) countCart(); });
    box.addEventListener('click', function (e) {
      var b = e.target.closest('[data-act]'); if (!b) return;
      var c = read(), a = b.dataset.act, id = b.dataset.id;
      if (a === 'del') delete c[id];
      else if (a === 'add') c[id] = 1;
      else if (a === 'swap') { var n = Math.floor(c.basic / 3); c.trojbaleni = (c.trojbaleni || 0) + n; c.basic -= 3 * n; }
      else c[id] = Math.max(1, Math.min(99, c[id] + Number(a)));
      write(c); render();
      var again = id && box.querySelector('[data-act="' + a + '"][data-id="' + id + '"]'); if (again) again.focus();
    });
  }

  // Waiting list. Google Forms gives no readable answer, so only a network failure can be detected.
  var wait = $('#wait');
  if (wait && window.fetch) wait.addEventListener('submit', function (e) {
    e.preventDefault();
    var b = $('button', wait), msg = $('#waitmsg'); b.disabled = true; msg.textContent = 'Odesíláme…';
    fetch(wait.action, { method: 'POST', mode: 'no-cors', body: new URLSearchParams(new FormData(wait)) }).then(function () {
      $('.field', wait).hidden = true; $('label', wait).hidden = true; msg.textContent = 'Máme vás. Ozveme se, jakmile budou sirky.';
    }).catch(function () { b.disabled = false; msg.textContent = 'E-mail se nepodařilo odeslat. Zkontrolujte připojení a zkuste to znovu.'; });
  });

  // Reveal page
  var rt = $('#revealtext'), sum = total(read());
  if (rt && sum) rt.textContent = kc(sum) + ', které jste za ně chtěli dát, ale můžou zahřát jinde. Vyberte si kde.';
  count();
})();
