const myCharts = document.getElementById("myCharts").getContext("2d");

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


const avgMonthTrainingChart = new Chart(myCharts, {
    type: "bar",
    data:{
        labels: avgMonthTrainingLabels,
        datasets: [{
            label: "Completed training",
            data: avgMonthTrainingValues
        }]
    },
});

