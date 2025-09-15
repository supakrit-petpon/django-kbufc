document.addEventListener("DOMContentLoaded", () => {
  const navItems = document.querySelectorAll(".nav-item");
  const allNavPanels = document.querySelectorAll(".nav-panel");
  
  navItems.forEach((item) => {
    const targetPanelId = item.dataset.target;
    const targetPanel = document.getElementById(targetPanelId);

    // แสดง panel ที่เกี่ยวข้องเมื่อเมาส์ชี้ไปที่เมนู
    item.addEventListener("mouseenter", () => {
      // ซ่อน panel ทั้งหมดก่อน
      allNavPanels.forEach((panel) => {
        panel.style.display = "none";
      });

      // แสดงเฉพาะ panel ที่ต้องการ
      if (targetPanel) {
        targetPanel.style.display = "flex";
      }

    });

    // ซ่อน panel เมื่อเมาส์ออกจากเมนู หรือ panel
    item.addEventListener("mouseleave", () => {
      // ใช้ setTimeout เพื่อให้มีเวลาในการเลื่อนเมาส์ไปที่ panel
      setTimeout(() => {
        if (!targetPanel.matches(":hover")) {
          targetPanel.style.display = "none";
        }
      }, 100);
    });

    if (targetPanel) {
      targetPanel.addEventListener("mouseleave", () => {
        targetPanel.style.display = "none";
      });
    }
  });
});

