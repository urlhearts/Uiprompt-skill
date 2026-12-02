(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const meter = document.querySelector('.scroll-meter span');
  const updateMeter = () => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    if (meter) meter.style.width = `${ratio * 100}%`;
  };
  updateMeter();
  window.addEventListener('scroll', updateMeter, { passive: true });
  window.addEventListener('resize', updateMeter);

  const targets = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    targets.forEach(el => el.classList.add('in'));
  } else {
    const observer = new IntersectionObserver((entries, obs) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('in');
        obs.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -5% 0px' });
    targets.forEach(el => observer.observe(el));
  }

  const tabs = [...document.querySelectorAll('.anatomy-tabs [role="tab"]')];
  const panels = [...document.querySelectorAll('.code-panel')];
  const fileLabel = document.getElementById('screen-file');
  const labels = {
    content: 'prompt.md / content-model',
    routes: 'prompt.md / route-contract',
    layout: 'prompt.md / page-contract',
    motion: 'prompt.md / motion-system',
    accept: 'prompt.md / acceptance'
  };
  const activate = (tab) => {
    const id = tab.dataset.tab;
    tabs.forEach(t => t.setAttribute('aria-selected', String(t === tab)));
    panels.forEach(p => p.classList.toggle('active', p.dataset.panel === id));
    if (fileLabel) fileLabel.textContent = labels[id] || 'prompt.md';
  };
  tabs.forEach(tab => {
    tab.addEventListener('click', () => activate(tab));
    tab.addEventListener('keydown', event => {
      const index = tabs.indexOf(tab);
      let next = index;
      if (event.key === 'ArrowDown' || event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') next = (index - 1 + tabs.length) % tabs.length;
      if (event.key === 'Home') next = 0;
      if (event.key === 'End') next = tabs.length - 1;
      if (next !== index) {
        event.preventDefault();
        tabs[next].focus();
        activate(tabs[next]);
      }
    });
  });

  const copyText = async (text) => {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    const area = document.createElement('textarea');
    area.value = text;
    area.style.position = 'fixed';
    area.style.opacity = '0';
    document.body.appendChild(area);
    area.select();
    const ok = document.execCommand('copy');
    area.remove();
    if (!ok) throw new Error('copy failed');
  };

  document.querySelectorAll('[data-copy]').forEach(button => {
    button.addEventListener('click', async () => {
      try {
        await copyText(button.dataset.copy);
        const state = button.querySelector('.copy-state') || button.querySelector('span:last-child');
        if (button.classList.contains('copy-command')) {
          if (state) state.textContent = 'COPIED';
        } else {
          const original = button.innerHTML;
          button.innerHTML = '<span>Copied ✓</span><b>↗</b>';
          window.setTimeout(() => { button.innerHTML = original; }, 1800);
        }
        if (button.classList.contains('copy-command')) {
          const state = button.querySelector('.copy-state');
          if (state) window.setTimeout(() => { state.textContent = ''; }, 1800);
        }
      } catch {
        const state = button.querySelector('.copy-state');
        if (state) state.textContent = 'SELECT';
      }
    });
  });

  const cards = [...document.querySelectorAll('.specimen-card')];
  const stage = document.querySelector('.hero-stage');
  if (stage && cards.length && !reduce && window.matchMedia('(pointer:fine)').matches) {
    let raf = 0;
    stage.addEventListener('pointermove', event => {
      const rect = stage.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width - 0.5;
      const y = (event.clientY - rect.top) / rect.height - 0.5;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        cards.forEach(card => {
          const depth = Number(card.dataset.depth) || 0.05;
          card.style.translate = `${x * depth * 320}px ${y * depth * 230}px`;
        });
      });
    });
    stage.addEventListener('pointerleave', () => {
      cards.forEach(card => { card.style.translate = '0 0'; });
    });
  }

  const navLinks = [...document.querySelectorAll('.site-head nav a[href^="#"]')];
  const sections = navLinks.map(link => document.querySelector(link.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window) {
    const navObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        navLinks.forEach(link => {
          const active = link.getAttribute('href') === `#${entry.target.id}`;
          link.style.color = active ? 'var(--orange)' : '';
        });
      });
    }, { rootMargin: '-35% 0px -55% 0px' });
    sections.forEach(section => navObserver.observe(section));
  }
})();
