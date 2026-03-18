<canvas id="resultsChart"></canvas>

<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

<script>
new Chart(document.getElementById("resultsChart"), {
    type: "bar",
    data: {
        labels: ["Math", "English", "Science"],
        datasets: [{
            label: "Marks",
            data: [80, 75, 90]
        }]
    }
});
</script>