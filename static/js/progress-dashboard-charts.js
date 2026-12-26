const completedTrainingCanvas = document.getElementById("completed-training").getContext("2d");
const avgMonthTraining = JSON.parse(
    document.getElementById("avg-month-training").textContent
);
const avgMonthTrainingLabels = avgMonthTraining.map(item => {
    return new Intl.DateTimeFormat("pl-PL", {
        month: "long",
        year: "numeric",
        timeZone: "Europe/Warsaw"
    }).format(new Date(item.month));
});
const avgMonthTrainingValues = avgMonthTraining.map(item => item.total);

const volumeWeekCanvas = document.getElementById("volume-weeks").getContext("2d")
const volumePerWeek = JSON.parse(
    document.getElementById("volume-per-week").textContent
);
const volumePerWeekLabels = volumePerWeek.map(item => item.week)
const volumePerWeekValues = volumePerWeek.map(item => item.total_volume);


const avgMonthTrainingChart = new Chart(completedTrainingCanvas, {
    type: "bar",
    data:{
        labels: avgMonthTrainingLabels,
        datasets: [{
            label: "Completed training",
            data: avgMonthTrainingValues
        }]
    },
});

const volumePerWeekChart = new Chart(volumeWeekCanvas, {
    type: "line",
    data:{
        labels: volumePerWeekLabels,
        datasets: [{
            label: "Volume per week",
            data: volumePerWeekValues
        }]
    },
})