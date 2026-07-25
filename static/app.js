const form = document.getElementById('scan-form');
const targetInput = document.getElementById('target');
const scanBtn = document.getElementById('scan-btn');
const btnLabel = scanBtn.querySelector('.btn-label');
const btnSpinner = scanBtn.querySelector('.btn-spinner');
const errorMsg = document.getElementById('error-msg');
const results = document.getElementById('results');
const emptyState = document.getElementById('empty-state');
const targetDisplay = document.getElementById('target-display');
const openCount = document.getElementById('open-count');
const closedCount = document.getElementById('closed-count');
const portGrid = document.getElementById('port-grid');

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const target = targetInput.value.trim();

  if (!target) {
    showError('Please enter an IP address or domain.');
    return;
  }

  setLoading(true);
  hideError();
  results.hidden = true;
  emptyState.hidden = true;

  try {
    const res = await fetch('/scan', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target }),
    });

    const data = await res.json();

    if (!res.ok) {
      showError(data.error || 'Scan failed. Please try again.');
      emptyState.hidden = false;
      return;
    }

    renderResults(data);
  } catch (err) {
    showError('Network error. Please check your connection and try again.');
    emptyState.hidden = false;
  } finally {
    setLoading(false);
  }
});

function setLoading(loading) {
  scanBtn.disabled = loading;
  btnLabel.textContent = loading ? 'Scanning...' : 'Scan';
  btnSpinner.hidden = !loading;
}

function showError(msg) {
  errorMsg.textContent = msg;
  errorMsg.hidden = false;
}

function hideError() {
  errorMsg.hidden = true;
}

function renderResults(data) {
  targetDisplay.textContent = data.target;
  openCount.textContent = data.open_count;
  closedCount.textContent = data.closed_count;

  portGrid.innerHTML = '';
  data.results.forEach((port, i) => {
    const card = document.createElement('div');
    card.className = `port-card ${port.status}`;
    card.style.animationDelay = `${i * 0.08}s`;
    card.innerHTML = `
      <div class="port-top">
        <span class="port-number">${port.port}</span>
        <span class="port-name">${port.name}</span>
      </div>
      <p class="port-desc">${port.description}</p>
      <span class="status-badge ${port.status}">
        <span class="status-dot"></span>
        ${port.status === 'open' ? 'Open' : 'Closed'}
      </span>
    `;
    portGrid.appendChild(card);
  });

  results.hidden = false;
  emptyState.hidden = true;
}
