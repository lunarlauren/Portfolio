const cards = Array.from(document.querySelectorAll('[data-art]'));
const viewer = document.getElementById('viewer');
const image = document.getElementById('viewer-image');
const typeSelect = document.getElementById('inquiry-type');
let current = 0;
let opener;

function openDialog(dialog, trigger) {
  const previous = document.querySelector('dialog[open]');
  if (previous) previous.close();
  else opener = trigger;
  dialog.showModal();
  dialog.scrollTop = 0;
}

function showArt(position) {
  current = (position + cards.length) % cards.length;
  const card = cards[current];
  image.src = card.querySelector('img').src;
  image.alt = card.dataset.alt;
  document.getElementById('viewer-title').textContent = card.querySelector('.caption').textContent;
  const price = card.querySelector('.price');
  document.getElementById('viewer-description').textContent = card.dataset.description + (price ? ' ' + price.textContent.trim().replace(/\s+/g, ' ') + ' USD.' : '');
  document.getElementById('viewer-counter').textContent = (current + 1) + ' / ' + cards.length;
}

cards.forEach((card, index) => {
  card.addEventListener('click', () => {
    showArt(index);
    openDialog(viewer, card);
  });
});
document.getElementById('viewer-prev').addEventListener('click', () => showArt(current - 1));
document.getElementById('viewer-next').addEventListener('click', () => showArt(current + 1));
viewer.addEventListener('keydown', event => {
  if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
    event.preventDefault();
    showArt(current + (event.key === 'ArrowLeft' ? -1 : 1));
  }
});

const viewerArt = viewer.querySelector('.viewer-art');
let start;
viewerArt.addEventListener('touchstart', event => {
  start = event.touches.length === 1 ? event.touches[0] : null;
}, { passive: true });
viewerArt.addEventListener('touchcancel', () => { start = null; });
viewerArt.addEventListener('touchend', event => {
  if (!start) return;
  const end = event.changedTouches[0];
  const dx = end.clientX - start.clientX;
  const dy = end.clientY - start.clientY;
  if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.3) showArt(current + (dx < 0 ? 1 : -1));
  start = null;
}, { passive: true });

document.getElementById('viewer-request').addEventListener('click', () => {
  const style = cards[current].dataset.art;
  const option = Array.from(typeSelect.options).find(item => item.dataset.style === style);
  if (option) typeSelect.value = option.value;
  openDialog(document.getElementById('contact'));
  typeSelect.focus();
});

document.querySelectorAll('[data-dialog]').forEach(button => {
  button.addEventListener('click', () => {
    if (button.dataset.commissionStyle) {
      const option = Array.from(typeSelect.options).find(item => item.dataset.style === button.dataset.commissionStyle);
      if (option) typeSelect.value = option.value;
    }
    openDialog(document.getElementById(button.dataset.dialog), button);
  });
});

document.querySelectorAll('dialog').forEach(dialog => {
  dialog.querySelector('[data-close]').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const bounds = dialog.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right ||
        event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
  });
  dialog.addEventListener('close', () => {
    if (dialog === viewer && !viewer.open) image.removeAttribute('src');
    if (!document.querySelector('dialog[open]')) opener?.focus();
  });
});


const inquiry = document.querySelector('.commission-form');
const submitRequest = inquiry.querySelector('[type="submit"]');
const inquiryStatus = document.getElementById('inquiry-status');
const inquiryEmail = 'aphrosanimation@gmail.com';
const inquiryEndpoint = inquiry.action;
const inquiryThanks = '/characterart/thanks/';
let inquiryController;

function resetInquiry(message = '') {
  submitRequest.disabled = false;
  inquiryController?.abort();
  submitRequest.textContent = 'Send request';
  inquiryStatus.textContent = message;
}

// Offer the request as a prefilled email so a failed send is never lost.
function inquiryFallback(reason) {
  const data = new FormData(inquiry);
  const lines = [
    ['Name', data.get('name')], ['Email', data.get('email')],
    ['Interested in', data.get('commission_type')], ['Use', data.get('usage')],
    ['Idea', data.get('message')], ['References', data.get('reference_links')],
    ['Budget', data.get('budget')], ['Deadline', data.get('deadline')]
  ].filter(([, value]) => value).map(([label, value]) => label + ': ' + value);
  const body = lines.join('\n\n').slice(0, 1800);
  const link = document.createElement('a');
  link.href = 'mailto:' + inquiryEmail + '?subject=' + encodeURIComponent('Commission request') + '&body=' + encodeURIComponent(body);
  link.textContent = 'Send it by email instead';
  resetInquiry(reason + ' Your details are still here. ');
  inquiryStatus.append(link, ' (opens your email app with your request filled in).');
}

inquiry.addEventListener('submit', async event => {
  event.preventDefault();
  if (submitRequest.disabled) return;
  submitRequest.disabled = true;
  submitRequest.textContent = 'Sending…';
  inquiryStatus.textContent = 'Sending your request…';
  inquiryController = new AbortController();
  const timeout = window.setTimeout(() => inquiryController.abort(), 20000);
  try {
    // Web3Forms answers with JSON saying whether the email was actually sent,
    // so the thanks page only appears for a confirmed delivery.
    const response = await fetch(inquiryEndpoint, {
      method: 'POST',
      headers: { Accept: 'application/json' },
      body: new FormData(inquiry),
      signal: inquiryController.signal
    });
    const result = await response.json().catch(() => ({}));
    if (!response.ok || result.success !== true) throw new Error(result.message || 'Request not sent');
    window.location.assign(inquiryThanks);
  } catch (error) {
    if (error.name === 'AbortError' && !submitRequest.disabled) return;
    console.error('Commission request failed:', error);
    inquiryFallback('Sorry, your request didn’t go through.');
  } finally {
    window.clearTimeout(timeout);
  }
});
window.addEventListener('pageshow', () => resetInquiry());
