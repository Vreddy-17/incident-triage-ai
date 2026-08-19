let incidentChart = null;


// ======================================================
// ANALYZE INCIDENT
// ======================================================

async function searchIncident() {

    const issue = document.getElementById("issue").value.trim();
    const result = document.getElementById("result");

    if (issue === "") {
        alert("Please enter an incident.");
        return;
    }

    result.innerHTML = `
        <div style="
            padding:20px;
            text-align:center;
            font-size:18px;
        ">
            ⏳ <strong>Analyzing incident...</strong>
        </div>
    `;

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/analyze/${encodeURIComponent(issue)}`
        );

        if (!response.ok) {
            throw new Error(`HTTP Error: ${response.status}`);
        }

        const data = await response.json();

        if (data.error) {
            result.innerHTML = `
                <p style="color:red;">
                    ❌ ${data.error}
                </p>
            `;
            return;
        }

        const ticket =
            data.search_result?.matched_ticket || {};

        const solution =
            data.search_result?.ai_solution ||
            "No troubleshooting solution available.";

        result.innerHTML = `

            <div class="analysis-card">

                <h2>Incident Analysis</h2>

                <p style="color:green;">
                    <strong>
                        ✅ Analysis completed successfully
                    </strong>
                </p>

                <p>
                    <strong>Issue:</strong><br>
                    ${data.issue || issue}
                </p>

                <p>
                    <strong>ML Predicted Priority:</strong><br>
                    🔴 ${data.predicted_priority || "Unknown"}
                </p>

                <p>
                    <strong>Matched Ticket:</strong><br>
                    ${ticket.Ticket || "Not found"}
                </p>

                <p>
                    <strong>Ticket Priority:</strong><br>
                    ${ticket.Priority || "Unknown"}
                </p>

                <p>
                    <strong>Category:</strong><br>
                    ${ticket.Category || "Unknown"}
                </p>

                <p>
                    <strong>Resolution:</strong><br>
                    ${ticket.Resolution || "Not available"}
                </p>

                <p>
                    <strong>AI Troubleshooting:</strong>
                </p>

                <div style="
                    background:#f8f9fa;
                    padding:15px;
                    border-radius:8px;
                    line-height:1.7;
                    white-space:pre-wrap;
                ">
                    ${solution}
                </div>

                <hr>

                <p>
                    <strong>Generated:</strong>
                    ${new Date().toLocaleString()}
                </p>

            </div>
        `;

        // Update dashboard immediately
        await loadMetrics();

    }

    catch (error) {

        console.error("Analyze error:", error);

        result.innerHTML = `
            <p style="color:red;">
                ❌ Unable to connect to the backend.
            </p>
        `;
    }
}



// ======================================================
// LOAD PROMETHEUS METRICS
// ======================================================

async function loadMetrics() {

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/metrics"
        );

        if (!response.ok) {
            throw new Error(`HTTP Error: ${response.status}`);
        }

        const text = await response.text();

        console.log("PROMETHEUS METRICS:");
        console.log(text);


        // Get P1
        const p1 = getMetricValue(
            text,
            "p1_incidents_total"
        );


        // Get P2
        const p2 = getMetricValue(
            text,
            "p2_incidents_total"
        );


        // Get P3
        const p3 = getMetricValue(
            text,
            "p3_incidents_total"
        );


        console.log("P1:", p1);
        console.log("P2:", p2);
        console.log("P3:", p3);


        // Update numbers

        document.getElementById(
            "p1-count"
        ).textContent = p1;

        document.getElementById(
            "p2-count"
        ).textContent = p2;

        document.getElementById(
            "p3-count"
        ).textContent = p3;


        // Update graph

        updateChart(
            p1,
            p2,
            p3
        );

    }

    catch (error) {

        console.error(
            "Metrics error:",
            error
        );
    }
}



// ======================================================
// READ PROMETHEUS METRIC VALUE
// ======================================================

function getMetricValue(
    text,
    metricName
) {

    const regex = new RegExp(
        "^" +
        metricName +
        "(?:\\{[^}]*\\})?\\s+([0-9.eE+-]+)",
        "m"
    );

    const match = text.match(regex);

    if (match) {
        return Number(match[1]);
    }

    return 0;
}



// ======================================================
// DOUGHNUT GRAPH
// ======================================================

function updateChart(
    p1,
    p2,
    p3
) {

    const canvas =
        document.getElementById(
            "incidentChart"
        );


    if (!canvas) {
        return;
    }


    if (typeof Chart === "undefined") {
        console.error(
            "Chart.js is not loaded."
        );
        return;
    }


    // Destroy old chart
    if (incidentChart) {
        incidentChart.destroy();
    }


    incidentChart = new Chart(
        canvas,
        {

            type: "doughnut",

            data: {

                labels: [
                    "P1 Critical",
                    "P2 High",
                    "P3 Normal"
                ],

                datasets: [

                    {
                        data: [
                            p1,
                            p2,
                            p3
                        ],

                        backgroundColor: [
                            "#ef4444",
                            "#f59e0b",
                            "#22c55e"
                        ],

                        borderColor: "#ffffff",

                        borderWidth: 3,

                        hoverOffset: 8
                    }

                ]
            },


            options: {

                responsive: true,

                maintainAspectRatio: false,

                cutout: "65%",


                plugins: {

                    legend: {

                        position: "bottom",

                        labels: {

                            padding: 20,

                            usePointStyle: true,

                            font: {
                                size: 13
                            }
                        }
                    },


                    tooltip: {

                        callbacks: {

                            label: function(context) {

                                return (
                                    context.label +
                                    ": " +
                                    context.raw
                                );
                            }
                        }
                    }
                }
            }
        }
    );
}



// ======================================================
// START DASHBOARD
// ======================================================

// Load immediately
loadMetrics();


// Refresh every 5 seconds
setInterval(
    loadMetrics,
    5000
);