let page = 1; // หน้าเริ่มต้น
const loadMoreBtn = document.getElementById("load-more-btn");
const newsContainer = document.getElementById("news-container");

let page_url = ["/news/", "/news/men/", "/news/woman/"];

loadMoreBtn.addEventListener("click", function () {
  page += 1; // เพิ่ม page ทีละ 1
  let url = null;
  let request_path = window.location.pathname;
  for (let i = 0; i < page_url.length; i++) {
    if (request_path === page_url[i]) {
      url = `${page_url[i]}load-more-news/?page=${page}`;
      break;
    }
  }

  if (!url) {
    console.error("URL not matched with page_url list");
    return;
  }
  fetch(url)
    .then((response) => response.json())
    .then((data) => {
      if (data.news.length > 0) {
        data.news.forEach((news) => {
          const cardHTML = `
          <div class="col col-card">
              <a href="/news/${news.id}/" class="text-decoration-none">
                  <div class="card h-100 border-0 overflow-hidden">
                      <img src="${news.image}" class="card-img-top" alt="${
            news.title
          }">
                      <div class="card-body d-flex flex-column">
                          <h5 class="card-title card-items-title">${
                            news.title
                          }</h5>
                          <p class="card-text card-items-sub_title">${
                            news.sub_title
                          }</p>
                          <p class="card-text mt-auto">
                              <span class="card-stat-text">${shortTimesince(
                                news.created_at
                              )}</span>
                              <span class="card-stat-text">|</span>
                              <span class="card-stat-text">news</span>
                          </p>
                      </div>
                  </div>
              </a>
          </div>
        `;
          newsContainer.insertAdjacentHTML("beforeend", cardHTML);
        });
      }

      // 👇 สำคัญ: เช็ค has_next จาก Django
      if (!data.has_next) {
        loadMoreBtn.style.display = "none"; // ซ่อนปุ่มเมื่อไม่มีหน้าใหม่
      }
    })
    .catch((error) => console.error("Error:", error));
});

// utils.js หรือ main.js
function shortTimesince(dateString) {
  if (!dateString) return "";

  const now = new Date();
  const past = new Date(dateString);
  const diffMs = now - past; // ms
  const diffSec = Math.floor(diffMs / 1000);
  const diffMin = Math.floor(diffSec / 60);
  const diffHr = Math.floor(diffMin / 60);
  const diffDay = Math.floor(diffHr / 24);

  if (diffDay > 0) {
    return `${diffDay} d`;
  } else if (diffHr > 0) {
    return `${diffHr} h`;
  } else if (diffMin > 0) {
    return `${diffMin} m`;
  } else {
    return `${diffSec} s`;
  }
}
