document.addEventListener("DOMContentLoaded", function () {
    const container = document.getElementById("chart-container");
    if (!container) return;

    const url = container.dataset.url;

    fetch(url)
        .then(res => res.json())
        .then(data => {
            const ctx = document.getElementById("myChart");
            if (!ctx) return;

            new Chart(ctx, {
                type: "line",
                data: {
                    labels: Object.keys(data),
                    datasets: [{
                        label: "Couturiers connectés par jour",
                        data: Object.values(data),
                        borderWidth: 2,
                        tension: 0.4,
                        fill: false
                        
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: {
                            beginAtZero: true,
                            ticks: {
                                stepSize: 1,
                                precision: 0
                            }
                        }
                    }
                }
            });
        })
        .catch(err => console.error("Erreur chart :", err));
});
