from pathlib import Path

index_html = '''<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>My Special Date Question</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700&family=Quicksand:wght@400;600&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="style.css" />
  </head>
  <body>
    <button id="musicToggle" class="music-toggle" type="button">🎵 Music: On</button>
    <div class="background-glow"></div>

    <main class="container">
      <section class="card active" data-step="1">
        <p class="eyebrow">A little surprise</p>
        <h1>Hey, beth☺️</h1>
        <p class="message">
          I have something special to ask you...<br />
          Are you ready? ❤️
        </p>
        <button class="primary-btn" data-next="2">Start</button>
      </section>

      <section class="card" data-step="2">
        <h2>Will you be my girlfriend? ❤️🌹</h2>
        <div class="answer-row">
          <button class="primary-btn yes-btn" data-next="3">Yes 💖</button>
          <button class="secondary-btn no-btn" id="noButton">No</button>
        </div>
      </section>

      <section class="card" data-step="3">
        <h2>I knew you'd say yes! Beth ❤️</h2>
        <p class="message">You just made me the happiest guy alive.</p>
        <button class="primary-btn" data-next="4">Let's plan our first date 💕</button>
      </section>

      <section class="card" data-step="4">
        <p class="eyebrow">Choose the day</p>
        <h2>When are you free?</h2>
        <input type="date" id="dateInput" required />
        <button class="primary-btn" data-next="5">Next →</button>
      </section>

      <section class="card" data-step="5">
        <p class="eyebrow">Choose the time</p>
        <h2>What time feels best?</h2>
        <div class="options-grid" id="timeOptions">
          <button class="option-card" data-value="Morning 🌞">Morning 🌞</button>
          <button class="option-card" data-value="Afternoon ☀️">Afternoon ☀️</button>
          <button class="option-card" data-value="Evening 🌇">Evening 🌇</button>
          <button class="option-card" data-value="Night 🌙">Night 🌙</button>
        </div>
        <button class="primary-btn" data-next="6">Next →</button>
      </section>

      <section class="card" data-step="6">
        <p class="eyebrow">Pick the date idea</p>
        <h2>What sounds perfect?</h2>
        <div class="options-grid" id="placeOptions">
          <button class="option-card" data-value="🎬 Cinema Date">🎬 Cinema Date</button>
          <button class="option-card" data-value="🍽️ Dinner Date">🍽️ Dinner Date</button>
          <button class="option-card" data-value="☕ Coffee Date">☕ Coffee Date</button>
          <button class="option-card" data-value="🌳 Park Walk">🌳 Park Walk</button>
          <button class="option-card" data-value="🎳 Bowling / Game Zone">🎳 Bowling / Game Zone</button>
          <button class="option-card" data-value="🍦 Ice Cream Date">🍦 Ice Cream Date</button>
          <button class="option-card" data-value="🌅 Sunset Date">🌅 Sunset Date</button>
          <button class="option-card" data-value="🎨 Art Museum">🎨 Art Museum</button>
          <button class="option-card" data-value="🏡 Stay-in Movie Night">🏡 Stay-in Movie Night</button>
          <button class="option-card custom-card" data-value="custom">✨ Other</button>
        </div>
        <input type="text" id="customPlace" placeholder="Tell me your dreamy idea..." />
        <button class="primary-btn" data-next="7">Next →</button>
      </section>

      <section class="card" data-step="7">
        <p class="eyebrow">A note for me</p>
        <h2>Is there anything you'd like me to know?</h2>
        <textarea id="noteInput" rows="5" placeholder=" i'm scared &#10;I'm nervous "></textarea>
        <button class="primary-btn" data-next="8">Finish</button>
      </section>

      <section class="card final-card" data-step="8">
        <p class="eyebrow">It's a date!!</p>
        <h2>Thank you for saying yes. ❤️</h2>
        <p class="message">Can't wait to make beautiful memories with you, beth.</p>
        <div class="summary-box">
          <p><strong>Date:</strong> <span id="summaryDate">—</span></p>
          <p><strong>Time:</strong> <span id="summaryTime">—</span></p>
          <p><strong>Place:</strong> <span id="summaryPlace">—</span></p>
          <p><strong>Her note:</strong> <span id="summaryNote">—</span></p>
        </div>
        <div class="final-actions">
          <button id="printBtn" class="secondary-btn">Print</button>
          <button id="copyLinkBtn" class="secondary-btn">Copy Link</button>
        </div>
      </section>
    </main>

    <audio id="bgMusic" loop>
      <source src="my-song.mp3" type="audio/mpeg" />
    </audio>
    <script src="script.js"></script>
  </body>
</html>'''

style_css = '''html,
body {
  margin: 0;
  min-height: 100%;
  font-family: 'Quicksand', sans-serif;
  background: radial-gradient(circle at top, #ffebf2 0%, #ffd7e6 35%, #fff5f8 100%);
  color: #2c1031;
}

body {
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 24px;
}

.background-glow {
  position: fixed;
  inset: 0;
  background: radial-gradient(circle at top, rgba(255, 182, 193, 0.4), transparent 40%),
    radial-gradient(circle at bottom right, rgba(255, 192, 203, 0.25), transparent 25%);
  pointer-events: none;
}

.container {
  position: relative;
  width: 100%;
  max-width: 560px;
  z-index: 1;
}

.card {
  display: none;
  background: rgba(255, 255, 255, 0.94);
  border: 1px solid rgba(255, 182, 193, 0.35);
  border-radius: 30px;
  padding: 32px;
  box-shadow: 0 25px 60px rgba(116, 17, 69, 0.12);
}

.card.active {
  display: block;
}

.eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: #ba3c6b;
  font-size: 0.82rem;
  margin-bottom: 14px;
}

h1,
h2 {
  font-family: 'Playfair Display', serif;
  margin: 0 0 16px;
}

h1 {
  font-size: 2.45rem;
  color: #c73c79;
}

h2 {
  font-size: 1.7rem;
  color: #6f1746;
}

.message,
p {
  color: #4c2b3a;
  line-height: 1.75;
  margin: 0 0 24px;
}

.primary-btn,
.secondary-btn {
  border: none;
  border-radius: 999px;
  padding: 14px 24px;
  font-size: 1rem;
  cursor: pointer;
  transition: transform 0.2s ease, box-shadow 0.2s ease, background 0.2s ease;
}

.primary-btn {
  background: linear-gradient(135deg, #ff6da9 0%, #ff9ccf 100%);
  color: white;
  box-shadow: 0 12px 28px rgba(255, 117, 160, 0.25);
}

.secondary-btn {
  background: #fff;
  color: #c73c79;
  border: 1px solid #ffc5dc;
}

.primary-btn:hover,
.secondary-btn:hover {
  transform: translateY(-1px);
}

.answer-row,
.options-grid {
  display: grid;
  gap: 14px;
  margin-bottom: 20px;
}

.answer-row {
  grid-template-columns: 1fr 1fr;
}

.options-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.option-card {
  background: #fff5f8;
  border: 1px solid rgba(199, 60, 121, 0.25);
  border-radius: 20px;
  padding: 18px 16px;
  color: #6f1746;
  font-size: 1rem;
  cursor: pointer;
  transition: transform 0.2s ease, box-shadow 0.2s ease, background 0.2s ease;
}

.option-card:hover,
.option-card.active {
  background: #ffd7e6;
  box-shadow: 0 10px 22px rgba(255, 160, 193, 0.25);
}

.custom-card {
  background: linear-gradient(135deg, #ffe3ef 0%, #ffd6eb 100%);
}

input,
textarea {
  width: 100%;
  border-radius: 18px;
  border: 1px solid rgba(199, 60, 121, 0.18);
  padding: 16px 18px;
  font-family: 'Quicksand', sans-serif;
  font-size: 1rem;
  color: #4c2b3a;
  margin-bottom: 20px;
  background: #fff;
}

#customPlace {
  display: none;
}

textarea {
  resize: vertical;
  min-height: 120px;
}

.summary-box {
  text-align: left;
  background: #fff5f8;
  border: 1px solid rgba(255, 182, 193, 0.35);
  border-radius: 22px;
  padding: 22px 24px;
  margin: 24px 0 16px;
}

.summary-box p {
  margin: 10px 0;
  font-size: 1rem;
}

.final-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
  flex-wrap: wrap;
}

.music-toggle {
  position: fixed;
  top: 18px;
  right: 18px;
  z-index: 2;
  background: rgba(255, 255, 255, 0.95);
  border: 1px solid rgba(199, 60, 121, 0.15);
  color: #c73c79;
  padding: 12px 16px;
  border-radius: 999px;
  box-shadow: 0 10px 30px rgba(199, 60, 121, 0.12);
}

@media (max-width: 640px) {
  body {
    padding: 14px;
  }

  .options-grid,
  .answer-row {
    grid-template-columns: 1fr;
  }

  .container {
    max-width: 100%;
  }
}

@media print {
  body,
  html {
    background: #fff;
  }

  body * {
    visibility: hidden !important;
  }

  .summary-box,
  .summary-box * {
    visibility: visible !important;
  }

  .summary-box {
    position: static !important;
    width: 100% !important;
    border: none !important;
    box-shadow: none !important;
    margin: 0 !important;
    background: #fff !important;
  }

  .summary-box p {
    color: #000;
  }

  .music-toggle,
  .final-actions,
  button,
  input,
  textarea,
  .option-card {
    display: none !important;
  }

  @page {
    margin: 18mm;
  }
}
'''

script_js = '''const steps = Array.from(document.querySelectorAll('.card'));
const state = { date: '', time: '', place: '', note: '' };

let currentStep = 0;
const music = document.getElementById('bgMusic');
let musicEnabled = true;

function toggleMusic() {
  const button = document.getElementById('musicToggle');
  musicEnabled = !musicEnabled;
  if (music) {
    if (musicEnabled) {
      music.play().catch(() => {});
    } else {
      music.pause();
      music.currentTime = 0;
    }
  }
  if (button) button.textContent = musicEnabled ? '🎵 Music: On' : '🔈 Music: Off';
}

function showStep(stepIndex) {
  const targetIndex = Math.max(0, stepIndex - 1);
  steps.forEach((step, index) => step.classList.toggle('active', index === targetIndex));
  currentStep = targetIndex;

  if (stepIndex === 3) launchHearts();
  if (stepIndex === 7) {
    const customPlaceEl = document.getElementById('customPlace');
    if (customPlaceEl && !customPlaceEl.value) {
      customPlaceEl.style.display = 'none';
    }
  }
}

function goNext(nextStep) {
  if (nextStep === 5) {
    const selectedDate = document.getElementById('dateInput')?.value;
    if (!selectedDate) {
      alert('Please pick a date first 💕');
      return;
    }
    state.date = selectedDate;
  }

  if (nextStep === 6) {
    const selectedTime = document.querySelector('#timeOptions .option-card.active');
    if (!selectedTime) {
      alert('Please choose a time 💖');
      return;
    }
    state.time = selectedTime.dataset.value;
  }

  if (nextStep === 7) {
    const selectedPlace = document.querySelector('#placeOptions .option-card.active');
    if (!selectedPlace) {
      alert('Please choose a date idea 🌹');
      return;
    }
    state.place = selectedPlace.dataset.value === 'custom'
      ? (document.getElementById('customPlace')?.value.trim() || 'A surprise idea')
      : selectedPlace.dataset.value;
  }

  if (nextStep === 8) {
    state.note = document.getElementById('noteInput')?.value.trim() || 'No extra notes';
    updateSummary();
    launchConfetti();
  }

  saveState();
  showStep(nextStep);
}

function updateSummary() {
  document.getElementById('summaryDate').textContent = state.date ? new Date(state.date).toLocaleDateString() : '—';
  document.getElementById('summaryTime').textContent = state.time || '—';
  document.getElementById('summaryPlace').textContent = state.place || '—';
  document.getElementById('summaryNote').textContent = state.note || '—';
}

function saveState() {
  try {
    localStorage.setItem('dateQuestionState', JSON.stringify(state));
  } catch (error) {
    console.warn('Could not save state', error);
  }
}

function getQueryState() {
  const params = new URLSearchParams(window.location.search);
  const date = params.get('date');
  if (!date) return null;

  return {
    date,
    time: params.get('time') || '',
    place: params.get('place') || '',
    note: params.get('note') || ''
  };
}

function loadState() {
  try {
    const queryState = getQueryState();
    if (queryState) {
      Object.assign(state, queryState);
      applyStateToUI();
      updateSummary();
      saveState();
      if (state.date && state.time && state.place) {
        showStep(8);
      } else {
        showStep(1);
      }
      return;
    }

    const raw = localStorage.getItem('dateQuestionState');
    if (!raw) {
      showStep(1);
      return;
    }

    const parsed = JSON.parse(raw);
    Object.assign(state, parsed);
    applyStateToUI();
    if (state.date && state.time && state.place) {
      updateSummary();
      showStep(8);
    } else {
      showStep(1);
    }
  } catch (error) {
    console.warn('Could not load state', error);
    showStep(1);
  }
}

function applyStateToUI() {
  if (state.date) {
    const dateInput = document.getElementById('dateInput');
    if (dateInput) dateInput.value = state.date;
  }

  if (state.time) {
    const btn = Array.from(document.querySelectorAll('#timeOptions .option-card')).find(
      (button) => button.dataset.value === state.time
    );
    if (btn) btn.classList.add('active');
  }

  if (state.place) {
    const placeButtons = Array.from(document.querySelectorAll('#placeOptions .option-card'));
    const matchingButton = placeButtons.find((button) => button.dataset.value === state.place);
    const customPlaceField = document.getElementById('customPlace');

    if (matchingButton) {
      matchingButton.classList.add('active');
      if (matchingButton.dataset.value !== 'custom' && customPlaceField) {
        customPlaceField.style.display = 'none';
      }
    } else {
      const customButton = placeButtons.find((button) => button.dataset.value === 'custom');
      if (customButton) customButton.classList.add('active');
      if (customPlaceField) {
        customPlaceField.value = state.place;
        customPlaceField.style.display = 'block';
      }
    }
  }

  if (state.note) {
    const noteInput = document.getElementById('noteInput');
    if (noteInput) noteInput.value = state.note;
  }
}

function buildShareLink() {
  const url = new URL(window.location.href);
  url.searchParams.set('date', state.date || '');
  url.searchParams.set('time', state.time || '');
  url.searchParams.set('place', state.place || '');
  url.searchParams.set('note', state.note || '');
  return url.toString();
}

function copyLinkToClipboard() {
  const link = buildShareLink();
  const copyButton = document.getElementById('copyLinkBtn');
  const originalText = copyButton?.textContent || 'Copy Link';

  const showTempText = (text) => {
    if (copyButton) copyButton.textContent = text;
    setTimeout(() => {
      if (copyButton) copyButton.textContent = originalText;
    }, 2500);
  };

  if (navigator.clipboard?.writeText) {
    navigator.clipboard.writeText(link).then(() => {
      showTempText('Link copied!');
      prompt('Generated URL', link);
    }).catch(() => {
      showTempText('Copy link below');
      prompt('Copy this link', link);
    });
  } else {
    showTempText('Copy link below');
    prompt('Copy this link', link);
  }
}

function printSummary() {
  window.print();
}

function launchHearts() {
  for (let i = 0; i < 18; i += 1) {
    const heart = document.createElement('div');
    heart.className = 'heart';
    heart.textContent = '💗';
    heart.style.left = `${Math.random() * 100}vw`;
    heart.style.top = '110vh';
    heart.style.animationDelay = `${Math.random() * 0.4}s`;
    document.body.appendChild(heart);
    setTimeout(() => heart.remove(), 3200);
  }
}

function launchConfetti() {
  const colors = ['#ff5ca8', '#ffd166', '#f4a261', '#8ecae6', '#9b5de5'];
  for (let i = 0; i < 70; i += 1) {
    const confetti = document.createElement('div');
    confetti.className = 'confetti';
    confetti.style.left = `${Math.random() * 100}vw`;
    confetti.style.top = '-20px';
    confetti.style.background = colors[Math.floor(Math.random() * colors.length)];
    confetti.style.animationDelay = `${Math.random() * 0.2}s`;
    document.body.appendChild(confetti);
    setTimeout(() => confetti.remove(), 3200);
  }
}

document.querySelectorAll('[data-next]').forEach((button) => {
  button.addEventListener('click', () => {
    if (musicEnabled && music) music.play().catch(() => {});
    const nextStep = Number(button.getAttribute('data-next'));
    goNext(nextStep);
  });
});

const timeButtons = document.querySelectorAll('#timeOptions .option-card');
timeButtons.forEach((button) => {
  button.addEventListener('click', () => {
    timeButtons.forEach((btn) => btn.classList.remove('active'));
    button.classList.add('active');
  });
});

const placeButtons = document.querySelectorAll('#placeOptions .option-card');
const customInput = document.getElementById('customPlace');
placeButtons.forEach((button) => {
  button.addEventListener('click', () => {
    placeButtons.forEach((btn) => btn.classList.remove('active'));
    button.classList.add('active');
    if (button.dataset.value === 'custom') {
      if (customInput) customInput.style.display = 'block';
    } else if (customInput) {
      customInput.style.display = 'none';
    }
  });
});

const noButton = document.getElementById('noButton');
if (noButton) {
  noButton.addEventListener('mouseenter', () => {
    const bounds = noButton.parentElement?.getBoundingClientRect();
    if (!bounds) return;
    const x = Math.random() * Math.max(0, bounds.width - 110);
    const y = Math.random() * Math.max(0, bounds.height - 42);
    noButton.style.position = 'absolute';
    noButton.style.left = `${x}px`;
    noButton.style.top = `${y}px`;
  });
}

document.getElementById('musicToggle')?.addEventListener('click', toggleMusic);
document.getElementById('printBtn')?.addEventListener('click', printSummary);
document.getElementById('copyLinkBtn')?.addEventListener('click', copyLinkToClipboard);

loadState();'''

Path('index.html').write_text(index_html, encoding='utf-8')
Path('style.css').write_text(style_css, encoding='utf-8')
Path('script.js').write_text(script_js, encoding='utf-8')
