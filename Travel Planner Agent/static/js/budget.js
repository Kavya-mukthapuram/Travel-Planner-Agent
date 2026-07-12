/**
 * Voyager AI — Budget Calculator JS
 */

"use strict";

const budgetForm = document.getElementById('budgetForm');
const aiBudgetCard = document.getElementById('aiBudgetCard');
const aiBudgetContent = document.getElementById('aiBudgetContent');
const budgetGeneratingState = document.getElementById('budgetGeneratingState');
const sampleBudgetSection = document.getElementById('sampleBudgetSection');

let lastBudgetText = null;

// ── Budget Tier Selection ─────────────────────────────────────
function selectTier(tierId, cardEl) {
  document.querySelectorAll('.budget-tier-card').forEach(c => c.classList.remove('selected'));
  cardEl.classList.add('selected');
  const tierSelect = document.getElementById('budgTier');
  if (tierSelect) tierSelect.value = tierId;
}
window.selectTier = selectTier;

// ── Form Submit ───────────────────────────────────────────────
budgetForm?.addEventListener('submit', async (e) => {
  e.preventDefault();
  const params = {
    destination: document.getElementById('budgDestination')?.value.trim(),
    duration:    document.getElementById('budgDuration')?.value,
    travelers:   document.getElementById('budgTravelers')?.value || '1',
    budget_tier: document.getElementById('budgTier')?.value,
    currency:    document.getElementById('budgCurrency')?.value,
  };

  if (!params.destination || !params.duration) {
    showToast('Please enter destination and duration.', 'error');
    return;
  }

  if (sampleBudgetSection) sampleBudgetSection.style.display = 'none';
  if (aiBudgetCard) aiBudgetCard.style.display = 'none';
  if (budgetGeneratingState) budgetGeneratingState.style.display = 'block';

  const btn = document.getElementById('estimateBudgetBtn');
  if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Calculating...'; }

  try {
    const resp = await fetch('/api/generate-budget', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(params),
    });
    if (!resp.ok) throw new Error('Error');
    const data = await resp.json();
    lastBudgetText = data.budget;
    if (budgetGeneratingState) budgetGeneratingState.style.display = 'none';
    if (aiBudgetCard) aiBudgetCard.style.display = 'block';
    if (aiBudgetContent) aiBudgetContent.innerHTML = renderMarkdown(data.budget);
    showToast('Budget calculated by IBM Granite!', 'success');
    aiBudgetCard?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (err) {
    if (budgetGeneratingState) budgetGeneratingState.style.display = 'none';
    if (sampleBudgetSection) sampleBudgetSection.style.display = 'block';
    showToast('Failed to calculate budget. Please try again.', 'error');
  } finally {
    if (btn) { btn.disabled = false; btn.innerHTML = '<i class="bi bi-stars me-2"></i>Estimate with AI'; }
  }
});

function copyBudget() {
  if (lastBudgetText) copyToClipboard(lastBudgetText);
}
window.copyBudget = copyBudget;
