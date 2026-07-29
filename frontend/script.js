async function searchIncident() {

    const issue = document.getElementById("issue").value;

    if (issue.trim() === "") {
        alert("Please enter an incident.");
        return;
    }

    document.getElementById("result").innerHTML = `
<div style="text-align:center;padding:20px;font-size:18px;">
⏳ <b>Analyzing incident...</b><br>
Please wait while the AI retrieves similar incidents.
</div>`;

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/search/${encodeURIComponent(issue)}`
        );

        if (!response.ok) {
            throw new Error(`HTTP Error: ${response.status}`);
        }

        const data = await response.json();

        // Show validation errors returned by the backend
        if (data.error) {
            document.getElementById("result").innerHTML = `<p style="color:red;">❌ ${data.error}</p>`;
            return;
        }

        document.getElementById("result").innerHTML = `
            <h2>Incident Analysis</h2>
            <p style="color:green;"><b>✅ Analysis completed successfully</b></p>

            <p><b>Matched Ticket:</b><br>${data.matched_ticket.Ticket}</p>

            <p><b>Priority:</b><br>${data.matched_ticket.Priority}</p>

            <p><b>Category:</b><br>${data.matched_ticket.Category}</p>

            <p><b>Resolution:</b><br>${data.matched_ticket.Resolution}</p>

            <p><b>AI Troubleshooting:</b></p>
            <div style="background:#f8f9fa;padding:15px;border-radius:8px;line-height:1.7;white-space:pre-wrap;">
            ${data.ai_solution
                .replace(/\n/g, "<br>")
                .replace(/^## (.*)$/gm, "<h3>$1</h3>")
                .replace(/^- (.*)$/gm, "• $1")}
            </div>
            <hr>
            <p><b>Generated:</b> ${new Date().toLocaleString()}</p>
        `;

    } catch (error) {

        console.error(error);

        document.getElementById("result").innerHTML =
            "❌ Unable to connect to the backend.";

    }
}