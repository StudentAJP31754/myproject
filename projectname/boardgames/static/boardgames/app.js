const API_URL = '/api/gry/';

const loadButton = document.getElementById('load-btn');
const filterSelect = document.getElementById('availability-filter');
const list = document.getElementById('game-list');
const loadingInfo = document.getElementById('loading');
const errorInfo = document.getElementById('error');
const emptyInfo = document.getElementById('empty');
const featuredBox = document.getElementById('featured');

function showLoading() {
  loadingInfo.hidden = false;
  errorInfo.hidden = true;
  emptyInfo.hidden = true;
}

function showError(text) {
  loadingInfo.hidden = true;
  errorInfo.hidden = false;
  errorInfo.textContent = text;
}

function hideStatusMessages() {
  loadingInfo.hidden = true;
  errorInfo.hidden = true;
}

function createGameElement(game) {
  const li = document.createElement('li');
  li.className = 'game' + (game.is_available ? '' : ' unavailable');

  const name = document.createElement('h3');
  name.textContent = game.name;

  const category = document.createElement('span');
  category.className = 'badge';
  category.textContent = game.category_display;

  const players = document.createElement('p');
  players.textContent = `Liczba graczy: ${game.min_players}-${game.max_players}`;

  const time = document.createElement('p');
  time.textContent = `Czas gry: ~${game.playtime_minutes} min`;

  const description = document.createElement('p');
  description.className = 'description';
  description.textContent = game.description;

  const rating = document.createElement('p');
  rating.className = 'rating';
  rating.textContent = game.rating ? `Ocena: ${game.rating}/10` : 'Ocena: brak';

  const condition = document.createElement('p');
  condition.textContent = `Stan egzemplarza: ${game.condition_display}`;

  const status = document.createElement('p');
  status.className = 'status';
  status.textContent = game.is_available ? 'Dostępna' : 'Niedostępna';

  li.append(name, category, players, time, description, rating, condition, status);
  return li;
}

function renderFeatured(featured) {
  featuredBox.replaceChildren();
  if (!featured) {
    featuredBox.hidden = true;
    return;
  }
  const title = document.createElement('strong');
  title.textContent = `Polecana gra: ${featured.name}`;
  const info = document.createElement('span');
  info.textContent = ` (ocena ${featured.rating}/10)`;
  featuredBox.append(title, info);
  featuredBox.hidden = false;
}

function renderGames(games) {
  list.replaceChildren();
  games.forEach((game) => list.appendChild(createGameElement(game)));
  emptyInfo.hidden = games.length > 0;
}

async function loadGames() {
  showLoading();
  list.replaceChildren();

  const params = new URLSearchParams();
  if (filterSelect.value) {
    params.set('available', filterSelect.value);
  }
  const url = params.toString() ? `${API_URL}?${params.toString()}` : API_URL;

  try {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`Błąd serwera (${response.status})`);
    }
    const data = await response.json();
    hideStatusMessages();
    renderGames(data.items);
    renderFeatured(data.featured);
  } catch (error) {
    showError('Nie udało się pobrać listy gier: ' + error.message);
  }
}

loadButton.addEventListener('click', loadGames);
filterSelect.addEventListener('change', loadGames);
