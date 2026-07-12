/**
 * Voyager AI — Chat Interface
 * Handles message sending, streaming display, conversation history,
 * trip context, and all chat UI interactions.
 */

"use strict";

// ── State ─────────────────────────────────────────────────────
let isSending = false;
let tripContext = {};

// ── DOM References ────────────────────────────────────────────
const chatMessages  = document.getElementById('chatMessages');
const chatInput     = document.getElementById('chatInput');
const sendBtn       = document.getElementById('sendBtn');
const charCount     = document.getElementById('charCount');
const quickPrompts  = document.getElementById('quickPrompts');

// ── Auto-Resize Textarea ─────────────────────────────────────
chatInput?.addEventListener('input', () => {
  chatInput.style.height = 'auto';
  chatInput.style.height = Math.min(chatInput.scrollHeight, 120) + 'px';
  const len = chatInput.value.length;
  if (charCount) {
    charCount.textContent = `${len}/4000`;
    charCount.style.color = len > 3500 ? 'var(--accent-danger)' : 'var(--text-muted)';
  }
});

// ── Enter Key Handler ─────────────────────────────────────────
chatInput?.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

// ── Send Message ─────────────────────────────────────────────
async function sendMessage(messageOverride) {
  if (isSending) return;
  const message = (messageOverride || chatInput?.value || '').trim();
  if (!message) return;

  // Hide quick prompts after first message
  if (quickPrompts) quickPrompts.style.display = 'none';

  // Clear input
  if (chatInput && !messageOverride) {
    chatInput.value = '';
    chatInput.style.height = 'auto';
    if (charCount) charCount.textContent = '0/4000';
  }

  isSending = true;
  if (sendBtn) sendBtn.disabled = true;

  // Add user message to UI
  appendMessage('user', message);
  scrollToBottom();

  // Show typing indicator
  const typingId = 'typing-' + Date.now();
  appendTypingIndicator(typingId);
  scrollToBottom();

  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, context: tripContext }),
    });

    removeTypingIndicator(typingId);

    if (!response.ok) {
      const err = await response.json();
      appendMessage('assistant', `❌ Error: ${err.error || 'Something went wrong. Please try again.'}`);
      return;
    }

    const data = await response.json();
    appendMessage('assistant', data.response, data.timestamp);
    scrollToBottom();

  } catch (err) {
    removeTypingIndicator(typingId);
    appendMessage('assistant', '❌ Network error. Please check your connection and try again.');
  } finally {
    isSending = false;
    if (sendBtn) sendBtn.disabled = false;
    if (chatInput) chatInput.focus();
  }
}
window.sendMessage = sendMessage;

// ── Quick Prompt ─────────────────────────────────────────────
function sendQuickPrompt(btn) {
  const prompt = btn.textContent.trim();
  if (chatInput) chatInput.value = prompt;
  sendMessage();
}
window.sendQuickPrompt = sendQuickPrompt;

// ── Append User / AI Message ─────────────────────────────────
function appendMessage(role, content, timestamp) {
  const isUser = role === 'user';
  const wrapper = document.createElement('div');
  wrapper.className = `message-wrapper ${isUser ? 'message-user' : 'message-ai'}`;

  const timeStr = timestamp ? new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : 'Just now';
  const avatarHtml = isUser
    ? `<div class="message-avatar" style="background:var(--bg-tertiary);color:var(--text-secondary)"><i class="bi bi-person-fill"></i></div>`
    : `<div class="message-avatar"><i class="bi bi-globe-americas"></i></div>`;

  const rendered = isUser ? escapeHtml(content) : renderMarkdown(content);

  wrapper.innerHTML = `
    ${avatarHtml}
    <div class="message-content">
      <div class="message-bubble">${rendered}</div>
      <div class="message-meta">${isUser ? 'You' : 'Voyager'} · ${timeStr}</div>
    </div>
  `;

  chatMessages?.appendChild(wrapper);
}

function escapeHtml(str) {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;')
    .replace(/\n/g, '<br>');
}

// ── Typing Indicator ─────────────────────────────────────────
function appendTypingIndicator(id) {
  const wrapper = document.createElement('div');
  wrapper.className = 'message-wrapper message-ai typing-indicator';
  wrapper.id = id;
  wrapper.innerHTML = `
    <div class="message-avatar"><i class="bi bi-globe-americas"></i></div>
    <div class="message-content">
      <div class="message-bubble" style="display:flex;gap:5px;padding:14px 18px;width:fit-content">
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
      </div>
    </div>
  `;
  chatMessages?.appendChild(wrapper);
}

function removeTypingIndicator(id) {
  document.getElementById(id)?.remove();
}

// ── Scroll to Bottom ─────────────────────────────────────────
function scrollToBottom() {
  if (chatMessages) {
    chatMessages.scrollTo({ top: chatMessages.scrollHeight, behavior: 'smooth' });
  }
}

// ── Clear Chat ───────────────────────────────────────────────
document.getElementById('clearChatBtn')?.addEventListener('click', async () => {
  if (!confirm('Clear conversation history?')) return;
  await fetch('/api/conversation', { method: 'DELETE' });
  if (chatMessages) {
    while (chatMessages.children.length > 1) {
      chatMessages.removeChild(chatMessages.lastChild);
    }
  }
  if (quickPrompts) quickPrompts.style.display = 'flex';
  showToast('Conversation cleared', 'success');
});

// ── Export Chat ──────────────────────────────────────────────
document.getElementById('exportChatBtn')?.addEventListener('click', async () => {
  const resp = await fetch('/api/conversation');
  const data = await resp.json();
  const text = data.history.map(m =>
    `[${m.role.toUpperCase()}]\n${m.content}\n`
  ).join('\n---\n');

  const blob = new Blob([text], { type: 'text/plain' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = 'voyager-chat.txt';
  a.click(); URL.revokeObjectURL(url);
  showToast('Chat exported!', 'success');
});

// ── Trip Context ─────────────────────────────────────────────
document.getElementById('saveContextBtn')?.addEventListener('click', async () => {
  tripContext = {
    destination: document.getElementById('ctxDestination')?.value.trim(),
    duration:    document.getElementById('ctxDuration')?.value,
    travelers:   document.getElementById('ctxTravelers')?.value,
    budget:      document.getElementById('ctxBudget')?.value.trim(),
    travel_type: document.getElementById('ctxTravelType')?.value,
    interests:   document.getElementById('ctxInterests')?.value.trim(),
    start_date:  document.getElementById('ctxStartDate')?.value,
  };
  await fetch('/api/trip-context', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(tripContext),
  });
  showToast('Trip context saved! I\'ll tailor my responses to your trip.', 'success');
});

document.getElementById('clearContextBtn')?.addEventListener('click', () => {
  ['ctxDestination','ctxDuration','ctxTravelers','ctxBudget','ctxStartDate','ctxInterests'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.value = '';
  });
  const sel = document.getElementById('ctxTravelType');
  if (sel) sel.selectedIndex = 0;
  tripContext = {};
  fetch('/api/trip-context', { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify({}) });
  showToast('Context cleared', 'info');
});

// ── Load Saved Context on Page Load ──────────────────────────
(async function loadContext() {
  try {
    const resp = await fetch('/api/trip-context');
    const data = await resp.json();
    if (data.destination) document.getElementById('ctxDestination').value = data.destination || '';
    if (data.duration)    document.getElementById('ctxDuration').value    = data.duration    || '';
    if (data.travelers)   document.getElementById('ctxTravelers').value   = data.travelers   || '';
    if (data.budget)      document.getElementById('ctxBudget').value      = data.budget      || '';
    if (data.interests)   document.getElementById('ctxInterests').value   = data.interests   || '';
    if (data.start_date)  document.getElementById('ctxStartDate').value   = data.start_date  || '';
    if (data.travel_type) {
      const sel = document.getElementById('ctxTravelType');
      if (sel) sel.value = data.travel_type;
    }
    tripContext = data;
  } catch(e) {}
})();

// ── Destination param pre-fill ────────────────────────────────
(function preloadDestParam() {
  const params = new URLSearchParams(window.location.search);
  const dest = params.get('dest');
  if (dest) {
    const el = document.getElementById('ctxDestination');
    if (el) el.value = dest;
    chatInput.value = `Tell me everything about travelling to ${dest}`;
    chatInput.focus();
  }
})();
