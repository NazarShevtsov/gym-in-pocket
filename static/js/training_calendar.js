document.addEventListener("DOMContentLoaded", function () {
    const calendarEl = document.getElementById("calendar");
    const calendar = new FullCalendar.Calendar(calendarEl, {
        initialView: "dayGridMonth",
        headerToolbar:{
            left: 'dayGridMonth timeGridWeek timeGridDay',
            center: 'title',
            right: 'prev today next'
        }
    });
    calendar.render();
});