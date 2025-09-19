// team-type dropdown
document.addEventListener("DOMContentLoaded", () => {
  const teamTypeDropdown = document.getElementById("team-type-dropdown");
  if (teamTypeDropdown) {
    teamTypeDropdown.addEventListener("change", (event) => {
      const selectedTeamType = event.target.value;

      // รับค่า year จาก URL ปัจจุบัน
      const currentPath = window.location.pathname;
      const pathParts = currentPath
        .split("/")
        .filter((part) => part.length > 0);

      let currentYear = "";
      // ตรวจสอบว่ามีปีใน URL หรือไม่
      if (pathParts.length >= 3 && !isNaN(parseInt(pathParts[2]))) {
        currentYear = `/${pathParts[2]}`;
      }
      if (pathParts[0] == "fixtures") {
        const newUrl = `/fixtures/${selectedTeamType}${currentYear}/`;
        window.location.href = newUrl;
      } else if (pathParts[0] == "results") {
        const newUrl = `/results/${selectedTeamType}${currentYear}/`;
        window.location.href = newUrl;
      } else if (pathParts[0] == "teams") {

        const currentPath = window.location.pathname;
        const pathParts = currentPath
          .split("/")
          .filter((part) => part.length > 0);
          if (pathParts[1] == "players"){
            //Players Page
            const newUrl = `/teams/players/${selectedTeamType}`;
            window.location.href = newUrl;
            
          }else if(pathParts[1] == "staffs"){
            const newUrl = `/teams/staffs/${selectedTeamType}`;
            window.location.href = newUrl;
          }
      }
    });
  }
});
// <--> end

// season dropdown
document.addEventListener("DOMContentLoaded", () => {
  const seasonDropdown = document.getElementById("season-dropdown");

  if (seasonDropdown) {
    seasonDropdown.addEventListener("change", (event) => {
      const selectedSeason = event.target.value;
      const currentPath = window.location.pathname;
      const pathParts = currentPath
        .split("/")
        .filter((part) => part.length > 0);

      let teamType = '';
      
      // ดึง team_type จาก URL
      // pathParts[0] คือ 'fixtures', pathParts[1] คือ team_type
      if (pathParts.length > 1) {
          teamType = pathParts[1];
      }
      seasonDropdown.sece
      if (pathParts[0] == "fixtures") {
      const newUrl = `/fixtures/${teamType}/${selectedSeason}/`;
      window.location.href = newUrl;
      } else {
      const newUrl = `/results/${teamType}/${selectedSeason}/`;
      window.location.href = newUrl;
      }
    });
  }
});

// competitions dropdown
document.addEventListener("DOMContentLoaded", () => {
  const competitionDropdown = document.getElementById("competition-dropdown");

  if (competitionDropdown) {
    competitionDropdown.addEventListener("change", (event) => {
      const selectedCompetition = event.target.value;
      const currentPath = window.location.pathname;
      const pathParts = currentPath.split("/").filter((part) => part.length > 0);

      let teamType = "";
      let season = "";

      // ตรวจสอบความยาวของ path เพื่อดึงค่า teamType และ season
      if (pathParts.length > 1) {
        teamType = pathParts[1];
      }
      if (pathParts.length > 2) {
        season = pathParts[2];
      }

      if (pathParts[0] == "fixtures") {
        let newUrl = `/fixtures/${teamType}/${season}/${selectedCompetition}`;

        if (!season) {
          newUrl = `/fixtures/${teamType}/${selectedCompetition}`;
        }
        window.location.href = newUrl;
      } else {
        let newUrl = `/results/${teamType}/${season}/${selectedCompetition}`;

        if (!season) {
          newUrl = `/results/${teamType}/${selectedCompetition}`;
        }
        window.location.href = newUrl;
      }
      // สร้าง URL ใหม่
      // ตรวจสอบว่ามีค่า season หรือไม่ เพื่อสร้าง URL ที่ถูกต้อง
      
      
      // ถ้าไม่มี season ใน URL เดิม ก็ไม่ต้องใส่ใน URL ใหม่


      // window.location.href = newUrl;
    });
  }
});


//player details start_year dropdown
document.addEventListener('DOMContentLoaded', () =>{
  const playerDetailsSeasonDropdown = document.getElementById(
    "player-details-season-dropdown"
  );
  if (playerDetailsSeasonDropdown) {
    playerDetailsSeasonDropdown.addEventListener('change', (event) =>{
      selectedSeason = event.target.value;
      const currentPath = window.location.pathname;
      const pathParts = currentPath
        .split("/")
        .filter((part) => part.length > 0);

      let player_slug = '';
    
      
      player_slug = pathParts[3];
      const team_type = pathParts[2];
      
      const newUrl = `/teams/players/${team_type}/${player_slug}/${selectedSeason}`
      window.location.href = newUrl;
    })
  }
})

//player details competition dropdown
document.addEventListener('DOMContentLoaded', () =>{
  const playerDetailsCompetitionDropdown = document.getElementById(
    "player-details-competition-dropdown"
  );
  const selectSeasonDropdown = document.getElementById(
    "player-details-season-dropdown"
  );
  if (playerDetailsCompetitionDropdown) {
    playerDetailsCompetitionDropdown.addEventListener("change", (event) => {
      selectedCompetition = event.target.value;
      season = selectSeasonDropdown.value;

      const currentPath = window.location.pathname;
      const pathParts = currentPath
        .split("/")
        .filter((part) => part.length > 0);

      let player_slug = pathParts[3];
      let team_type = pathParts[2];

      const newUrl = `/teams/players/${team_type}/${player_slug}/${season}/${selectedCompetition}`;
      window.location.href = newUrl;

    });
  }
})

// สร้าง instance ของ Swiper
const swiper = new Swiper(".swiper", {
  // ตั้งค่าที่ต้องการ (Options)
  direction: "horizontal", // ทิศทางการสไลด์: 'horizontal' หรือ 'vertical'
  loop: false, // สไลด์แบบวนซ้ำ
  slidesPerView: 1.1,

  breakpoints: {
    768: { slidesPerView: 2.1 },
    992: { slidesPerView: 3.1 },
  },
});