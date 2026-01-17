/*
Fetches anomaly data from Flask API
and renders a scatter chart highlighting risk.
*/

fetch("/api/anomalies")
  .then(response => response.json())
  .then(data => {

    // Map data for chart
    const points = data.map(tx => ({
      x: tx.hour,
      y: tx.amount
    }));

    // Color anomalies red, normal green
    // Explicit boolean check for anomaly
const colors = data.map(tx =>
    tx.is_anomaly === true || tx.is_anomaly === "true" ? "red" : "green"
  );
  

    new Chart(document.getElementById("riskChart"), {
      type: "scatter",
      data: {
        datasets: [{
          label: "Transactions",
          data: points,
          backgroundColor: colors
        }]
      },
      options: {
        plugins: {
          tooltip: {
            callbacks: {
              label: function(context) {
                const tx = data[context.dataIndex];
                return `Amount: $${tx.amount} | Risk: ${tx.risk_score}`;
              }
            }
          }
        },
        scales: {
          x: {
            title: {
              display: true,
              text: "Hour of Day"
            }
          },
          y: {
            title: {
              display: true,
              text: "Transaction Amount ($)"
            }
          }
        }
      }
    });
});
