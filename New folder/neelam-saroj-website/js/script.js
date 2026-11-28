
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
      const department = data.get("department") || "";
      const date = data.get("date") || "";
      const phone = "REPLACE_WITH_HOSPITAL_WHATSAPP_NUMBER";
      const msg = `Hello Neelam Saroj Hospital, I want to book an appointment.%0AName: ${name}%0ADepartment: ${department}%0APreferred Date: ${date}`;
      if(phone.includes("REPLACE")){
        alert("Appointment form is working. Please add the hospital WhatsApp number in js/script.js before going live.");
      }else{
        window.open(`https://wa.me/${phone}?text=${msg}`,"_blank");
      }
    });
  }
});
