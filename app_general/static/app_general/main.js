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
      if(pathParts[0] == "fixtures"){
        const newUrl = `/fixtures/${selectedTeamType}${currentYear}/`;
        window.location.href = newUrl;
      }else{
        const newUrl = `/results/${selectedTeamType}${currentYear}/`;
        window.location.href = newUrl;
      }
    });
  }
});
// <--> end

//  season dropdown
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

//  competitions dropdown
document.addEventListener("DOMContentLoaded", () => {
  const competitionDropdown = document.getElementById("competition-dropdown");

  if (competitionDropdown) {
    competitionDropdown.addEventListener("change", (event) => {
      const selectedCompetition = event.target.value;
      const currentPath = window.location.pathname;
      const pathParts = currentPath.split("/").filter((part) => part.length > 0);

      let teamType = "";
      let season = ""; // เปลี่ยนชื่อตัวแปรให้ตรงกับที่คุณต้องการ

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