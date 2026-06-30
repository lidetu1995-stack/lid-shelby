const steps = Array.from(document.querySelectorAll('.card'));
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

loadState();
