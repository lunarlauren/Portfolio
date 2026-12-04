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
let inquiryTimeout;
function resetInquiry(message = '') {
  window.clearTimeout(inquiryTimeout);
  submitRequest.disabled = false;
  submitRequest.textContent = 'Send request';
  inquiryStatus.textContent = message;
}
inquiry.addEventListener('submit', event => {
  if (submitRequest.disabled) {
    event.preventDefault();
    return;
  }
  submitRequest.disabled = true;
  submitRequest.textContent = 'Sending…';
  inquiryStatus.textContent = 'Keep this page open. You may be asked to confirm you’re human.';
  inquiryTimeout = window.setTimeout(() => {
    resetInquiry('No confirmation yet. If this page stays open, you can email me directly below.');
  }, 20000);
});
window.addEventListener('pageshow', () => resetInquiry());
