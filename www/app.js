async function fetchNews() {
  try {
    const response = await fetch("/news");
    const data = await response.json();
    const list = document.getElementById("news-list");
    list.innerHTML = "";
    data.forEach(item => {
      const li = document.createElement("li");
      li.innerHTML = `<strong>${item.title}</strong> - ${item.date}<br>${item.content}`;
      list.appendChild(li);
    });
  } catch (error) {
    console.error("Error fetching news:", error);
  }
}

window.onload = fetchNews;
