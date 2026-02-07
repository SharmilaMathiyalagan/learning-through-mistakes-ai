async function analyze() {
  const question = document.getElementById("question").value;
  const output = document.getElementById("output");
  const loading = document.getElementById("loading");

  output.classList.add("hidden");
  loading.classList.remove("hidden");

  try {
    const response = await fetch("http://localhost:8000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ question })
    });

    const data = await response.json();

    loading.classList.add("hidden");
    output.classList.remove("hidden");

    output.innerHTML = formatResponse(data.result);

  } catch (err) {
    loading.innerText = "❌ Something went wrong.";
    console.error(err);
  }
}


function formatResponse(text) {
  const sections = text.split("\n### ");

  return sections.map(section => {
    if (section.includes("Correct Solution")) {
      return card("✅ Correct Understanding", section);
    }
    if (section.includes("Wrong Answer")) {
      return card("❌ Common Wrong Thinking", section);
    }
    if (section.includes("Rebuilding")) {
      return card("🧠 Rebuild Your Mental Model", section);
    }
    if (section.includes("Practical Tip")) {
      return card("💡 Tip to Avoid This Forever", section);
    }
    return card("📘 Explanation", section);
  }).join("");
}

function card(title, content) {
  return `
    <div class="card">
      <h3>${title}</h3>
      <p>${content.replace(/\n/g, "<br>")}</p>
    </div>
  `;
}
