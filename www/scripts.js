async function loadNews() {
  const container = document.getElementById("news-container");
  container.innerHTML = "<p>Loading...</p>";

  try {
    const res = await fetch("data/news.json");
    const news = await res.json();

    container.innerHTML = "";

    news.forEach(item => {
      const card = document.createElement("div");
      card.className = "news-card";

      card.innerHTML = `
        <div class="title">${item.title}</div>
        <div class="date">${item.date}</div>
        <div class="content">${item.content}</div>
      `;

      container.appendChild(card);

      setTimeout(() => card.classList.add("loaded"), 50);
    });

  } catch (err) {
    container.innerHTML = "<p>Failed to load news.</p>";
    console.error(err);
  }
}

// Initial load
loadNews();

// Optional: refresh button
const refreshBtn = document.getElementById("refresh-btn");
if (refreshBtn) {
  refreshBtn.addEventListener("click", loadNews);
}
