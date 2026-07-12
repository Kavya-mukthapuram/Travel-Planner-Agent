/**
 * Voyager AI Travel Planner — Main JavaScript
 * Handles theme toggle, scroll animations, toasts, utilities
 */

"use strict";

// ── Theme Toggle ──────────────────────────────────────────────
const themeToggle = document.getElementById('themeToggle');
const themeIcon   = document.getElementById('themeIcon');

function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  localStorage.setItem('voyager-theme', theme);
  if (themeIcon) {
    themeIcon.className = theme === 'dark' ? 'bi bi-sun-fill' : 'bi bi-moon-stars';
  }
}

// Init theme from localStorage
(function initTheme() {
  const saved = localStorage.getItem('voyager-theme') ||
    (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  applyTheme(saved);
})();

if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    const current = document.documentElement.getAttribute('data-theme');
    applyTheme(current === 'dark' ? 'light' : 'dark');
  });
}

// ── Scroll Animations ─────────────────────────────────────────
function initScrollAnimations() {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        setTimeout(() => entry.target.classList.add('visible'), i * 80);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -30px 0px' });

  document.querySelectorAll('.animate-on-scroll').forEach(el => observer.observe(el));
}

document.addEventListener('DOMContentLoaded', initScrollAnimations);

// ── Toast Notifications ──────────────────────────────────────
function showToast(message, type = 'info', duration = 3500) {
  const container = document.getElementById('toastContainer');
  if (!container) return;

  const icons = { success: 'bi-check-circle-fill', error: 'bi-x-circle-fill', info: 'bi-info-circle-fill' };
  const colors = { success: '#22c55e', error: '#ef4444', info: '#3b82d4' };

  const toast = document.createElement('div');
  toast.className = `toast-notification toast-${type}`;
  toast.innerHTML = `
    <i class="bi ${icons[type] || icons.info}" style="color:${colors[type]};font-size:1.1rem;flex-shrink:0"></i>
    <span style="flex:1">${message}</span>
    <button onclick="this.parentElement.remove()" style="background:none;border:none;cursor:pointer;color:var(--text-muted);font-size:1rem">&times;</button>
  `;
  container.appendChild(toast);
  setTimeout(() => { toast.style.opacity = '0'; toast.style.transition = 'opacity 0.3s'; setTimeout(() => toast.remove(), 300); }, duration);
}
window.showToast = showToast;

// ── Travel Tips Rotator ──────────────────────────────────────
const TIPS = [
  '💡 Book flights on Tuesdays and Wednesdays for the best deals!',
  '🎒 Roll clothes instead of folding to save 30% more space.',
  '💳 Notify your bank before international travel to avoid card blocks.',
  '🗺️ Download offline maps before leaving WiFi zones.',
  '🌍 Learn 5 phrases in the local language — it opens every door.',
  '🏨 Stay in neighborhoods outside the tourist center for 40% savings.',
  '✈️ Book 6–8 weeks ahead for domestic flights, 3–4 months for international.',
  '🍜 Eat at local markets — same quality, half the price.',
  '📱 A local SIM card is almost always cheaper than roaming.',
  '🛡️ Travel insurance is non-negotiable — one emergency pays for years of premiums.',
];

let tipIndex = 0;
function rotateTip() {
  const el = document.getElementById('currentTip');
  if (!el) return;
  tipIndex = (tipIndex + 1) % TIPS.length;
  el.style.opacity = '0';
  el.style.transition = 'opacity 0.4s';
  setTimeout(() => { el.textContent = TIPS[tipIndex]; el.style.opacity = '1'; }, 400);
}
setInterval(rotateTip, 5000);

// ── Navbar Active State on Scroll ────────────────────────────
let lastScroll = 0;
const navbar = document.querySelector('.navbar-glass');
window.addEventListener('scroll', () => {
  const current = window.scrollY;
  if (navbar) {
    if (current > 50) {
      navbar.style.boxShadow = '0 4px 20px rgba(0,0,0,0.15)';
    } else {
      navbar.style.boxShadow = '';
    }
  }
  lastScroll = current;
}, { passive: true });

// ── Copy Text Utility ────────────────────────────────────────
function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => {
    showToast('Copied to clipboard!', 'success');
  }).catch(() => {
    showToast('Could not copy text', 'error');
  });
}
window.copyToClipboard = copyToClipboard;

// ── Markdown Renderer ────────────────────────────────────────
function renderMarkdown(text) {
  if (typeof marked === 'undefined') return text;
  marked.setOptions({ breaks: true, gfm: true });
  return marked.parse(text);
}
window.renderMarkdown = renderMarkdown;
