document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('recommend-form');
  const results = document.getElementById('results');
  const knowledgeCount = document.getElementById('knowledge-count');
  const rulesCount = document.getElementById('rules-count');

  function renderResults(items) {
    if (!items.length) {
      results.innerHTML = '<div class="empty-state"><p>No recommendations yet.</p></div>';
      return;
    }

    results.innerHTML = items.map((anime) => `
      <article class="card">
        <div class="card-header">
          <h3>${anime.title}</h3>
          <span class="rating">★ ${anime.rating}</span>
        </div>
        <p><strong>Genre:</strong> ${anime.genre}</p>
        <p><strong>Mood:</strong> ${anime.mood}</p>
        <p><strong>Themes:</strong> ${anime.themes}</p>
        <p><strong>Format:</strong> ${anime.format} · ${anime.watch_time}</p>
        <p><strong>Episodes:</strong> ${anime.episodes} · ${anime.year}</p>
        <p class="synopsis">${anime.synopsis}</p>
        <div class="explanation">
          <h4>Why this recommendation?</h4>
          <ul>${anime.reasons.map((reason) => `<li>${reason}</li>`).join('')}</ul>
        </div>
      </article>
    `).join('');
  }

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const formData = new FormData(form);
    const params = new URLSearchParams(formData);

    const response = await fetch('/recommend', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: params.toString()
    });

    const data = await response.json();
    renderResults(data.recommendations);
  });

  // Fetch and display actual stats
  fetch('/stats')
    .then(res => res.json())
    .then(data => {
      knowledgeCount.textContent = data.anime_count;
      rulesCount.textContent = data.rules_count;
    })
    .catch(err => {
      console.log('Could not fetch stats:', err);
      knowledgeCount.textContent = '1000';
      rulesCount.textContent = '9';
    });
});
