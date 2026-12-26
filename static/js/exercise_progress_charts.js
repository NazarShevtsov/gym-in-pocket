const maxWeightCanvas = document.getElementById("max-weight-chart").getContext("2d");
const maxWeight = JSON.parse(
    document.getElementById("max-weight").textContent
);

const maxWeightLabels = maxWeight.map(item => {
    return new Intl.DateTimeFormat("pl-PL", {
        month: "long",
        year: "numeric",
        timeZone: "Europe/Warsaw"
    }).format(new Date(item.date));
});
const maxWeightValues = maxWeight.map(item => item.max_weight);

const maxWeightProgressChart = new Chart(maxWeightCanvas, {
    type: "line",
    data: {
        labels: maxWeightLabels,
        datasets: [{
            label: "Max weight",
            data: maxWeightValues
        }]
    }
});
console.log("Chart:", typeof Chart);
console.log("Labels:", maxWeightLabels);
console.log("Values:", maxWeightValues);
console.log("Canvas:", maxWeightCanvas);

