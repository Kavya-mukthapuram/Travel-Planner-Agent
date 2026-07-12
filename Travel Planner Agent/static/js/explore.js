/**
 * Voyager AI — Explore Destinations JS
 * Handles filtering, search, AI guide modal
 */

"use strict";

let activeTag = 'all';

// ── Filter Destinations ───────────────────────────────────────
function filterDestinations() {
  const query  = (document.getElementById('destSearch')?.value || '').toLowerCase();
  const region = (document.getElementById('regionFilter')?.value || '').toLowerCase();
  const items  = document.querySelectorAll('.dest-grid-item');
  let visible  = 0;

  items.forEach(item => {
    const name = item.dataset.name  || '';
    const reg  = item.dataset.region?.toLowerCase() || '';
    const tags = item.dataset.tags  || '';

    const matchQuery  = !query  || name.includes(query)  || reg.includes(query) || tags.includes(query);
    const matchRegion = !region || reg === region;
    const matchTag    = activeTag === 'all' || tags.split(',').includes(activeTag);

    const show = matchQuery && matchRegion && matchTag;
    item.style.display = show ? '' : 'none';
    if (show) visible++;
  });

  const noResults = document.getElementById('noResults');
  if (noResults) noResults.style.display = visible === 0 ? 'block' : 'none';
}
window.filterDestinations = filterDestinations;

// ── Tag Toggle ────────────────────────────────────────────────
function toggleTag(tag, el) {
  activeTag = tag;
  document.querySelectorAll('.filter-tag').forEach(t => t.classList.remove('active'));
  el.classList.add('active');
  filterDestinations();
}
window.toggleTag = toggleTag;

// ── Plan Trip Redirect ────────────────────────────────────────
function planTrip(destination) {
  window.location.href = `/itinerary?dest=${encodeURIComponent(destination)}`;
}
window.planTrip = planTrip;

// ── AI Guide Modal ────────────────────────────────────────────
async function getAIGuide(destination, btn) {
  const modal = new bootstrap.Modal(document.getElementById('guideModal'));
  const body  = document.getElementById('guideModalBody');
  const planBtn = document.getElementById('guidePlanBtn');

  if (planBtn) planBtn.href = `/itinerary?dest=${encodeURIComponent(destination)}`;

  // Show modal with loading state
  body.innerHTML = `
    <div class="text-center py-4">
      <div class="dot-pulse mx-auto"></div>
      <p class="mt-4 text-muted">IBM Granite is generating your guide for <strong>${destination}</strong>...</p>
    </div>`;
  modal.show();

  // Update modal title
  document.querySelector('#guideModal .modal-title').innerHTML =
    `<i class="bi bi-stars me-2 text-primary"></i>AI Guide — ${destination}`;

  try {
    const resp = await fetch(`/api/destination-guide/${encodeURIComponent(destination)}`);
    if (!resp.ok) throw new Error();
    const data = await resp.json();
    body.innerHTML = `<div class="ai-response-content">${renderMarkdown(data.guide)}</div>`;
  } catch (err) {
    body.innerHTML = `<p class="text-danger">Failed to generate guide. Please try again.</p>`;
  }
}
window.getAIGuide = getAIGuide;
