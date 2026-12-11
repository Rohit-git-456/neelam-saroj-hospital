
document.addEventListener("DOMContentLoaded", () => {
  const menuBtn = document.querySelector(".menu-btn");
  const nav = document.querySelector(".navlinks");
  if(menuBtn && nav){
    menuBtn.addEventListener("click", () => nav.classList.toggle("open"));
    nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => nav.classList.remove("open")));
  }

  const form = document.querySelector("#appointmentForm");
  if(form){
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const data = new FormData(form);
      const name = data.get("name") || "";
      const userPhone = data.get("phone") || "";
      const department = data.get("department") || "";
      const date = data.get("date") || "";
      const message = data.get("message") || "";
      const phone = "7985299207";
      const msg = `Hello Neelam Saroj Hospital, I want to book an appointment.%0AName: ${encodeURIComponent(name)}%0APhone: ${encodeURIComponent(userPhone)}%0ADepartment: ${encodeURIComponent(department)}%0APreferred Date: ${encodeURIComponent(date)}%0AMessage: ${encodeURIComponent(message)}`;
      const waUrl = `https://wa.me/${phone}?text=${msg}`;

      const qrModal = document.querySelector("#qrModal");
      const waBtn = document.querySelector("#whatsappProceedBtn");
      if(qrModal){
        if(waBtn) waBtn.href = waUrl;
        qrModal.style.display = "flex";
      }else{
        window.open(waUrl,"_blank");
      }
    });
  }

  const qrModal = document.querySelector("#qrModal");
  const closeQrModal = document.querySelector("#closeQrModal");
  if(qrModal && closeQrModal){
    closeQrModal.addEventListener("click", () => { qrModal.style.display = "none"; });
    qrModal.addEventListener("click", (e) => {
      if(e.target === qrModal) qrModal.style.display = "none";
    });
  }
});
