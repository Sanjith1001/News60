// News in 60 Seconds - Frontend Controller

// Resolve API base URL based on how the frontend is loaded
const API_BASE = window.location.origin.startsWith('file:') || window.location.origin.includes('null') 
  ? 'http://127.0.0.1:8000' 
  : window.location.origin;

// Indian Geographic Hierarchy Data (All Major States & Districts)
const GEO_DATA = {
  "Andhra Pradesh": ["Visakhapatnam", "Vijayawada", "Guntur", "Nellore"],
  "Arunachal Pradesh": ["Itanagar", "Tawang", "Pasighat"],
  "Assam": ["Guwahati", "Dibrugarh", "Silchar", "Jorhat"],
  "Bihar": ["Patna", "Gaya", "Bhagalpur", "Muzaffarpur"],
  "Chhattisgarh": ["Raipur", "Bilaspur", "Bhilai"],
  "Delhi": ["New Delhi", "Dwarka", "Rohini", "Saket"],
  "Goa": ["Panaji", "Margao", "Vasco da Gama"],
  "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot"],
  "Haryana": ["Gurgaon", "Faridabad", "Panipat", "Ambala"],
  "Himachal Pradesh": ["Shimla", "Dharamshala", "Solan"],
  "Jammu & Kashmir": ["Srinagar", "Jammu", "Anantnag"],
  "Jharkhand": ["Ranchi", "Jamshedpur", "Dhanbad", "Bokaro"],
  "Karnataka": ["Bangalore", "Mysore", "Hubli", "Mangalore"],
  "Kerala": ["Thiruvananthapuram", "Kochi", "Kozhikode", "Thrissur"],
  "Madhya Pradesh": ["Bhopal", "Indore", "Jabalpur", "Gwalior"],
  "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Thane"],
  "Manipur": ["Imphal"],
  "Meghalaya": ["Shillong"],
  "Mizoram": ["Aizawl"],
  "Nagaland": ["Kohima", "Dimapur"],
  "Odisha": ["Bhubaneswar", "Cuttack", "Rourkela"],
  "Punjab": ["Ludhiana", "Amritsar", "Jalandhar", "Patiala"],
  "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Kota"],
  "Sikkim": ["Gangtok"],
  "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Salem", "Trichy"],
  "Telangana": ["Hyderabad", "Warangal", "Nizamabad"],
  "Tripura": ["Agartala"],
  "Uttar Pradesh": ["Lucknow", "Kanpur", "Noida", "Ghaziabad", "Varanasi"],
  "Uttarakhand": ["Dehradun", "Haridwar", "Nainital"],
  "West Bengal": ["Kolkata", "Howrah", "Darjeeling", "Durgapur"]
};


// DOM Elements
const themeToggle = document.getElementById('theme-toggle');
const connectionBadge = document.getElementById('connection-badge');
const scopeSelector = document.getElementById('scope-selector');
const geoFiltersContainer = document.getElementById('geo-filters-container');
const stateFilterBox = document.getElementById('state-filter-box');
const districtFilterBox = document.getElementById('district-filter-box');
const stateSelect = document.getElementById('state-select');
const districtSelect = document.getElementById('district-select');
const languageSelect = document.getElementById('language-select');
const settingsToggle = document.getElementById('settings-toggle');
const credentialsPanel = document.getElementById('credentials-panel');
const newsApiKeyInput = document.getElementById('news-api-key');
const geminiApiKeyInput = document.getElementById('gemini-api-key');
const saveCredentialsBtn = document.getElementById('save-credentials-btn');
const generateBtn = document.getElementById('generate-btn');

const loadingState = document.getElementById('loading-state');
const briefingCard = document.getElementById('briefing-card');
const briefingTitle = document.getElementById('briefing-title');
const briefingText = document.getElementById('briefing-text');
const timerBar = document.getElementById('timer-bar');
const wordCountBadge = document.getElementById('word-count-badge');
const readTimeBadge = document.getElementById('read-time-badge');

const ttsBtn = document.getElementById('tts-btn');
const playIcon = ttsBtn.querySelector('.play-icon');
const stopIcon = ttsBtn.querySelector('.stop-icon');

const sourcesContainer = document.getElementById('sources-container');
const sourcesGrid = document.getElementById('sources-grid');

// Modal Elements
const detailModal = document.getElementById('detail-modal');
const modalCloseBtn = document.getElementById('modal-close-btn');
const modalTitle = document.getElementById('modal-title');
const modalLoading = document.getElementById('modal-loading');
const modalData = document.getElementById('modal-data');
const modalBullets = document.getElementById('modal-bullets');
const modalLink = document.getElementById('modal-link');

// State Variables
let currentPrefs = {
  language: 'en',
  topics: [],
  sources: [],
  newsapiKey: '',
  geminiKey: '',
  scope: 'world',
  state: 'Tamil Nadu',
  district: 'Chennai'
};
let loadedArticles = [];
let isSpeaking = false;
let currentUtterance = null;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  populateStates();
  loadPrefsFromServer();
  setupEventListeners();
});

// Theme Management
function initTheme() {
  const savedTheme = localStorage.getItem('theme') || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);
}

function toggleTheme() {
  const currentTheme = document.documentElement.getAttribute('data-theme');
  const newTheme = currentTheme === 'light' ? 'dark' : 'light';
  document.documentElement.setAttribute('data-theme', newTheme);
  localStorage.setItem('theme', newTheme);
}

// Populate States Select Dropdown
function populateStates() {
  stateSelect.innerHTML = '';
  
  // Add select state placeholder
  const placeholder = document.createElement('option');
  placeholder.value = '';
  placeholder.textContent = '-- Select State --';
  placeholder.disabled = true;
  placeholder.selected = true;
  stateSelect.appendChild(placeholder);
  
  Object.keys(GEO_DATA).forEach(st => {
    const opt = document.createElement('option');
    opt.value = st;
    opt.textContent = st;
    stateSelect.appendChild(opt);
  });
  
  populateDistricts('');
}

// Populate Districts Select Dropdown based on chosen State
function populateDistricts(stateName, defaultDistrict = null) {
  districtSelect.innerHTML = '';
  
  if (!stateName) {
    districtSelect.disabled = true;
    const opt = document.createElement('option');
    opt.value = '';
    opt.textContent = '-- Select State First --';
    opt.selected = true;
    districtSelect.appendChild(opt);
    return;
  }
  
  districtSelect.disabled = false;
  
  // Add select district placeholder
  const placeholder = document.createElement('option');
  placeholder.value = '';
  placeholder.textContent = '-- Select District --';
  placeholder.disabled = true;
  placeholder.selected = true;
  districtSelect.appendChild(placeholder);
  
  const districts = GEO_DATA[stateName] || [];
  districts.forEach(dist => {
    const opt = document.createElement('option');
    opt.value = dist;
    opt.textContent = dist;
    districtSelect.appendChild(opt);
  });
  
  if (defaultDistrict && districts.includes(defaultDistrict)) {
    districtSelect.value = defaultDistrict;
  }
}

// Event Listeners
function setupEventListeners() {
  themeToggle.addEventListener('click', toggleTheme);
  
  // Settings Panel Collapse
  settingsToggle.addEventListener('click', () => {
    credentialsPanel.classList.toggle('hidden');
  });

  // Scope Tabs Clicks
  scopeSelector.addEventListener('click', (e) => {
    const tab = e.target.closest('.scope-tab');
    if (!tab) return;
    
    scopeSelector.querySelectorAll('.scope-tab').forEach(t => t.classList.remove('active'));
    tab.classList.add('active');
    
    currentPrefs.scope = tab.dataset.scope;
    updateGeoUI(currentPrefs.scope);
    updateLocalPrefsFromDOM();
    syncPrefsToBackend();
  });

  // Cascade Selectors
  stateSelect.addEventListener('change', () => {
    populateDistricts(stateSelect.value);
    updateLocalPrefsFromDOM();
    syncPrefsToBackend();
  });

  districtSelect.addEventListener('change', () => {
    updateLocalPrefsFromDOM();
    syncPrefsToBackend();
  });

  // Language Change Auto-Sync
  languageSelect.addEventListener('change', () => {
    updateLocalPrefsFromDOM();
    syncPrefsToBackend();
  });

  // Save Credentials Button
  saveCredentialsBtn.addEventListener('click', () => {
    updateLocalPrefsFromDOM();
    syncPrefsToBackend(true);
  });

  // Generate Briefing Button
  generateBtn.addEventListener('click', generateBriefing);

  // Text-To-Speech Play/Stop Toggle
  ttsBtn.addEventListener('click', toggleTTS);

  // Modal Close Listeners
  modalCloseBtn.addEventListener('click', closeModal);
  window.addEventListener('click', (e) => {
    if (e.target === detailModal) closeModal();
  });
}

// Adjust visibility of state/district boxes based on active scope
function updateGeoUI(scope) {
  if (scope === 'world' || scope === 'india') {
    geoFiltersContainer.classList.add('hidden');
  } else if (scope === 'state') {
    geoFiltersContainer.classList.remove('hidden');
    stateFilterBox.classList.remove('hidden');
    districtFilterBox.classList.add('hidden');
  } else if (scope === 'district') {
    geoFiltersContainer.classList.remove('hidden');
    stateFilterBox.classList.remove('hidden');
    districtFilterBox.classList.remove('hidden');
  }
}

// Sync DOM state to Local Preferences Variable
function updateLocalPrefsFromDOM() {
  currentPrefs.language = languageSelect.value;
  currentPrefs.state = stateSelect.value;
  currentPrefs.district = districtSelect.value;
  currentPrefs.newsapiKey = newsApiKeyInput.value.trim();
  currentPrefs.geminiKey = geminiApiKeyInput.value.trim();
}

// Load User Preferences from Server
async function loadPrefsFromServer() {
  try {
    const res = await fetch(`${API_BASE}/api/preferences`);
    if (!res.ok) throw new Error('Failed to load preferences');
    
    const prefs = await res.json();
    currentPrefs = prefs;
    
    // Update DOM inputs
    languageSelect.value = prefs.language || 'en';
    newsApiKeyInput.value = prefs.newsapiKey || '';
    geminiApiKeyInput.value = prefs.geminiKey || '';
    
    if (prefs.state) {
      stateSelect.value = prefs.state;
      populateDistricts(prefs.state, prefs.district);
    }
    
    // Set Active Scope Tab
    const scopeVal = prefs.scope || 'world';
    scopeSelector.querySelectorAll('.scope-tab').forEach(t => {
      if (t.dataset.scope === scopeVal) {
        t.classList.add('active');
      } else {
        t.classList.remove('active');
      }
    });
    
    updateGeoUI(scopeVal);
    updateConnectionBadge(prefs.newsapiKey && prefs.geminiKey);
  } catch (err) {
    console.error('Error loading preferences from server:', err);
  }
}

// Sync current state to Backend Server
async function syncPrefsToBackend(showFeedback = false) {
  try {
    const res = await fetch(`${API_BASE}/api/preferences`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(currentPrefs)
    });
    
    if (!res.ok) throw new Error('Failed to sync preferences');
    
    // Update connection badge based on entered credentials
    const hasKeys = currentPrefs.newsapiKey && currentPrefs.geminiKey;
    updateConnectionBadge(hasKeys);
    
    if (showFeedback) {
      const originalText = saveCredentialsBtn.textContent;
      saveCredentialsBtn.textContent = 'Keys Saved! ✓';
      saveCredentialsBtn.style.backgroundColor = 'var(--success)';
      
      setTimeout(() => {
        saveCredentialsBtn.textContent = originalText;
        saveCredentialsBtn.style.backgroundColor = '';
        credentialsPanel.classList.add('hidden');
      }, 1500);
    }
  } catch (err) {
    console.error('Error saving preferences to server:', err);
    if (showFeedback) {
      alert('Failed to save preferences to server.');
    }
  }
}

// Update Connection Badge (Simulated vs Live)
function updateConnectionBadge(isLive) {
  if (isLive) {
    connectionBadge.textContent = 'Live AI Mode';
    connectionBadge.className = 'badge badge-live';
  } else {
    connectionBadge.textContent = 'Simulated Mode';
    connectionBadge.className = 'badge badge-simulated';
  }
}

// Generate Briefing API Trigger
async function generateBriefing() {
  updateLocalPrefsFromDOM();

  // Validate geographic choices before hitting API
  if (currentPrefs.scope === 'state' && !currentPrefs.state) {
    alert("Please select a State first.");
    return;
  }
  if (currentPrefs.scope === 'district') {
    if (!currentPrefs.state) {
      alert("Please select a State first.");
      return;
    }
    if (!currentPrefs.district) {
      alert("Please select a District first.");
      return;
    }
  }

  stopSpeaking();

  loadingState.classList.remove('hidden');
  briefingCard.classList.add('hidden');
  sourcesContainer.classList.add('hidden');

  try {
    updateLocalPrefsFromDOM();
    const res = await fetch(`${API_BASE}/api/generate-brief`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(currentPrefs)
    });

    if (!res.ok) throw new Error('API server failed to generate brief');

    const data = await res.json();
    
    // Cache articles locally for modal lookups
    loadedArticles = data.articles || [];
    
    // Adjust Header Title dynamically
    let titleStr = "World Briefing";
    if (currentPrefs.scope === 'india') titleStr = "India Briefing";
    else if (currentPrefs.scope === 'state') titleStr = `${currentPrefs.state} State Briefing`;
    else if (currentPrefs.scope === 'district') titleStr = `${currentPrefs.district} Local Briefing`;
    briefingTitle.textContent = titleStr;

    // Render Summary Text
    briefingText.textContent = data.summary;
    
    // Calculate details
    const words = data.summary.trim().split(/\s+/).length;
    wordCountBadge.textContent = `${words} words`;
    
    updateConnectionBadge(data.mode === 'Live AI Mode');
    renderSources(loadedArticles);

    loadingState.classList.add('hidden');
    briefingCard.classList.remove('hidden');
    if (loadedArticles.length > 0) {
      sourcesContainer.classList.remove('hidden');
    }
  } catch (err) {
    console.error('Error generating daily brief:', err);
    loadingState.classList.add('hidden');
    alert('Could not synthesize briefing. Verify your backend server is running.');
  }
}

// Render Article Sources Cards
function renderSources(articles) {
  sourcesGrid.innerHTML = '';
  
  if (!articles || articles.length === 0) return;

  articles.forEach((art, index) => {
    const card = document.createElement('div');
    card.className = 'source-card glass';
    card.dataset.index = index;

    const titleEl = document.createElement('h4');
    titleEl.textContent = art.title;

    const metaDiv = document.createElement('div');
    metaDiv.className = 'source-meta';

    const sourceName = document.createElement('span');
    sourceName.textContent = art.source?.name || 'Verified Source';

    const categoryBadge = document.createElement('span');
    categoryBadge.className = 'source-badge';
    categoryBadge.textContent = art.category || 'General';

    metaDiv.appendChild(sourceName);
    metaDiv.appendChild(categoryBadge);
    
    card.appendChild(titleEl);
    card.appendChild(metaDiv);
    
    // Click action triggers the deep-dive modal
    card.addEventListener('click', () => openDeepDiveModal(index));
    
    sourcesGrid.appendChild(card);
  });
}

// Open Expandable Deep-Dive Modal
async function openDeepDiveModal(articleIndex) {
  const article = loadedArticles[articleIndex];
  if (!article) return;

  detailModal.classList.remove('hidden');
  modalTitle.textContent = article.title;
  
  modalLoading.classList.remove('hidden');
  modalData.classList.add('hidden');
  modalBullets.innerHTML = '';

  try {
    const res = await fetch(`${API_BASE}/api/article-detail`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        title: article.title,
        description: article.description,
        language: currentPrefs.language
      })
    });

    if (!res.ok) throw new Error('Failed to generate key takeaways');

    const data = await res.json();
    
    // Populate bullet points list
    data.bullets.forEach(bullet => {
      const li = document.createElement('li');
      li.textContent = bullet;
      modalBullets.appendChild(li);
    });

    modalLink.href = article.url || '#';
    if (!article.url || article.url === '#') {
      modalLink.classList.add('hidden');
    } else {
      modalLink.classList.remove('hidden');
    }

    modalLoading.classList.add('hidden');
    modalData.classList.remove('hidden');
  } catch (err) {
    console.error('Error generating details:', err);
    modalLoading.classList.add('hidden');
    
    // Fallback bullet point rendering on error
    const li = document.createElement('li');
    li.textContent = "Could not fetch details. Please read the full article by clicking the link below.";
    modalBullets.appendChild(li);
    modalLink.href = article.url || '#';
    modalData.classList.remove('hidden');
  }
}

// Close Modal
function closeModal() {
  detailModal.classList.add('hidden');
}

// Text-to-Speech Engine Functions
function toggleTTS() {
  if (isSpeaking) {
    stopSpeaking();
  } else {
    startSpeaking();
  }
}

function startSpeaking() {
  const text = briefingText.textContent;
  if (!text) return;

  window.speechSynthesis.cancel();
  
  currentUtterance = new SpeechSynthesisUtterance(text);
  
  const langMap = {
    'en': 'en-US',
    'te': 'te-IN',
    'es': 'es-ES',
    'fr': 'fr-FR',
    'de': 'de-DE'
  };
  currentUtterance.lang = langMap[currentPrefs.language] || 'en-US';
  
  const wordCount = text.trim().split(/\s+/).length;
  const idealRate = wordCount / 140; 
  currentUtterance.rate = Math.max(0.8, Math.min(1.3, idealRate));

  currentUtterance.onstart = () => {
    isSpeaking = true;
    playIcon.classList.add('hidden');
    stopIcon.classList.remove('hidden');
    
    timerBar.classList.remove('running');
    void timerBar.offsetWidth;
    timerBar.classList.add('running');
  };

  currentUtterance.onend = () => {
    resetSpeechControls();
  };

  currentUtterance.onerror = () => {
    resetSpeechControls();
  };

  window.speechSynthesis.speak(currentUtterance);
}

function stopSpeaking() {
  if (window.speechSynthesis) {
    window.speechSynthesis.cancel();
  }
  resetSpeechControls();
}

function resetSpeechControls() {
  isSpeaking = false;
  playIcon.classList.remove('hidden');
  stopIcon.classList.add('hidden');
  timerBar.classList.remove('running');
}
