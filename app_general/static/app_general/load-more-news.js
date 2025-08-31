let page = 1; // หน้าเริ่มต้น
const loadMoreBtn = document.getElementById("load-more-btn");
const newsContainer = document.getElementById("news-container");

// หาค่า team_type จาก path
let teamType = ""; // default
const path_url = window.location.pathname
const team_type_param = path_url.split("/")[2]
if (team_type_param != "") {
  teamType = team_type_param;
}
// if (window.location.pathname.includes("/men/")) {
//   teamType = "men";
// } else if (window.location.pathname.includes("/woman/")) {
//   teamType = "woman";
// }

loadMoreBtn.addEventListener("click", function () {
  page += 1; // เพิ่ม page ทีละ 1

  // URL fix เป็น absolute ไม่ผูกกับ pathname แล้ว
  const url = `/news/load-more-news/?page=${page}&team_type=${teamType}`;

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

      // ถ้าไม่มีหน้าต่อไปแล้ว → ซ่อนปุ่ม
      if (!data.has_next) {
        loadMoreBtn.style.display = "none";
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
