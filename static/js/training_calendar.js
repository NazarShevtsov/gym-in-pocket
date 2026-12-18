document.addEventListener("DOMContentLoaded", function () {
    const calendarEl = document.getElementById("calendar");
    const eventsUrl = calendarEl.dataset.eventsUrl;
    const createURL = calendarEl.dataset.createUrl;
    const calendar = new FullCalendar.Calendar(calendarEl, {
        initialView: "dayGridMonth",
        headerToolbar:{
            left: 'dayGridMonth timeGridWeek timeGridDay',
            center: 'title',
            right: 'prev today next'
        },
        events: eventsUrl,
        eventClick: function(info) {
            info.jsEvent.preventDefault();

            if (info.event.extendedProps.detail_url) {
                window.location.href = info.event.extendedProps.detail_url;
            }
        },
        dateClick: function(info){
            const selectedDate = info.dateStr;
            window.location.href = `${createURL}?date=${selectedDate}`
        }
    });
    calendar.render();
});