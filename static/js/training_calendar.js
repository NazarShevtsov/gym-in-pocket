document.addEventListener("DOMContentLoaded", function () {
    const calendarEl = document.getElementById("calendar");
    const eventsUrl = calendarEl.dataset.eventsUrl
    const calendar = new FullCalendar.Calendar(calendarEl, {
        initialView: "dayGridMonth",
        headerToolbar:{
            left: 'dayGridMonth timeGridWeek timeGridDay',
            center: 'title',
            right: 'prev today next'
        },
        events: eventsUrl,
    });
    calendar.render();
});