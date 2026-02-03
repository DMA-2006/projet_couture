document.addEventListener("DOMContentLoaded", function () {
    const container = document.getElementById("chart-container");
    if (!container) return;

    fetch(container.dataset.url)
        .then(res => res.json())
        .then(data => {
            const ctx = document.getElementById("myChart");
            if (!ctx) return;

            new Chart(ctx, {
                type: "bar",
                data: {
                    labels: Object.keys(data),
                    datasets: [{
                        label: "Prix par commande (FCFA)",
                        data: Object.values(data),
                        borderWidth: 3,
                        tension: 0.4,
                        fill: false,
                        borderColor: "#aa302be1",
                        pointRadius: 5,
                        pointHoverRadius: 7
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        tooltip: {
                            callbacks: {
                                label: ctx =>
                                    ctx.parsed.y.toLocaleString() + " FCFA"
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            ticks: {
                                callback: v =>
                                    v.toLocaleString() + " FCFA"
                            }
                        }
                    }
                }
            });
        })
        .catch(err => console.error("Erreur chart :", err));
});
