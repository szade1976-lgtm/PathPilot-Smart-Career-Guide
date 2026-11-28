const form = document.getElementById("careerForm");
const results = document.getElementById("results");
const submitBtn = document.getElementById("submitBtn");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const subjects = Array.from(
        document.querySelectorAll('input[name="subjects"]:checked')
    ).map(input => input.value);

    const interests = Array.from(
        document.querySelectorAll('input[name="interests"]:checked')
    ).map(input => input.value);

    const skills = Array.from(
        document.querySelectorAll('input[name="skills"]:checked')
    ).map(input => input.value);

    if (!subjects.length && !interests.length && !skills.length) {
        results.innerHTML = "<p>Please select at least one option before continuing.</p>";
        return;
    }

    submitBtn.disabled = true;
    submitBtn.textContent = "Finding your careers...";
    results.innerHTML = "<p>Analyzing your answers...</p>";

    try {
        const response = await fetch("/recommend", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                subjects: subjects,
                interests: interests,
                skills: skills
            })
        });

        if (!response.ok) {
            throw new Error("Recommendation request failed");
        }

        const careers = await response.json();

        if (!careers.length) {
            results.innerHTML = "<p>No matches found yet. Try selecting more options.</p>";
            return;
        }

        results.innerHTML = `
            <h2>Your Career Matches</h2>
            ${careers.map(career => `
                <div class="career-card">
                    <h3>${escapeHTML(career.name)}</h3>
                    <p><strong>${escapeHTML(career.category)}</strong></p>
                    <span class="match-score">Match score: ${career.score}</span>
                    <p>${escapeHTML(career.description)}</p>
                    <p><strong>Study path:</strong> ${escapeHTML(career.study_path)}</p>
                </div>
            `).join("")`;

    } catch (error) {
        results.innerHTML = "<p>Something went wrong. Please try again.</p>";
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = "Find My Careers";
    }
});

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => {
        const entities = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        };
        return entities[character];
    });
      }
