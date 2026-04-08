async function loadFileList() {
  try {
    const response = await fetch("/logs");
    const data = await response.json();
    const select = document.getElementById("file-select");
    data.files.forEach(file => {
      const option = document.createElement("option");
      option.value = file;
      option.textContent = file;
      select.appendChild(option);
    });
  } catch (err) {
    console.error("Could not load file list:", err);
  }
}

async function loadFile() {
  const select = document.getElementById("file-select");
  const filename = select.value;
  if (!filename) return;

  document.getElementById("current-file").textContent = filename;

  const bar = document.getElementById("loading-bar");
  bar.classList.add("active");

  try {
    const response = await fetch("/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ log_name: filename })
    });

    const data = await response.json();
    render(data);
  } catch (err) {
    console.error(err);
  } finally {
    bar.classList.remove("active");
  }
}

function render(data) {
  document.getElementById("total-logs").textContent      = data.total_logs      ?? "—";
  document.getElementById("total-errors").textContent    = data.error_logs      ?? "—";
  document.getElementById("most-common-log").textContent = data.most_common_log ?? "—";
  document.getElementById("most-common-count").textContent = "";

  const list = document.getElementById("users-list");
  list.innerHTML = "";

  if (!data.unique_users || Object.keys(data.unique_users).length === 0) {
    list.innerHTML = '<div class="empty">No users found</div>';
    return;
  }

  const sorted = data.unique_users.map(userId => [userId, ""]);
    sorted.forEach(([userId, count], i) => {
    const row = document.createElement("div");
    row.className = "user-row";
    row.style.animationDelay = `${i * 40}ms`;
    row.innerHTML = `<span class="user-id">userId=${userId}</span>`;
    list.appendChild(row);
});
}

loadFileList();
