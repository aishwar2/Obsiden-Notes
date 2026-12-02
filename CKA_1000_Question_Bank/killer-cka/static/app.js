// Killer-CKA Simulator Frontend Application Logic

let allQuestions = [];
let currentQuestionId = "Q0001";
let currentQuestionData = null;
let term = null;
let fitAddon = null;
let timerSeconds = 120 * 60; // 120 minutes exam countdown
let timerInterval = null;
let isTimerRunning = true;
let notesDebounce = null;

document.addEventListener("DOMContentLoaded", async () => {
  initTerminal();
  initResizer();
  initTimer();
  initEventListeners();
  
  await refreshClusterStatus();
  await loadStats();
  await loadQuestionsList();
  await loadQuestion(currentQuestionId);

  // Poll cluster and stats every 30s
  setInterval(refreshClusterStatus, 15000);
});

// Initialize Web Terminal with xterm.js
function initTerminal() {
  const container = document.getElementById("terminal-container");
  if (!container) return;

  term = new Terminal({
    cursorBlink: true,
    fontFamily: '"JetBrains Mono", "Fira Code", monospace',
    fontSize: 13,
    lineHeight: 1.2,
    theme: {
      background: "#000000",
      foreground: "#e2e8f0",
      cursor: "#38bdf8",
      selectionBackground: "#1e3a8a",
      black: "#000000",
      red: "#ef4444",
      green: "#22c55e",
      yellow: "#f59e0b",
      blue: "#3b82f6",
      magenta: "#a855f7",
      cyan: "#06b6d4",
      white: "#f8fafc"
    }
  });

  if (window.FitAddon && window.FitAddon.FitAddon) {
    fitAddon = new window.FitAddon.FitAddon();
    term.loadAddon(fitAddon);
  }

  term.open(container);
  if (fitAddon) fitAddon.fit();

  // Send input to backend
  term.onData(data => {
    fetch("/api/terminal/input", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ input: data })
    });
  });

  // Start polling terminal output
  pollTerminalOutput();

  window.addEventListener("resize", () => {
    if (fitAddon) {
      fitAddon.fit();
      const dims = fitAddon.proposeDimensions();
      if (dims) {
        fetch("/api/terminal/resize", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ rows: dims.rows, cols: dims.cols })
        });
      }
    }
  });
}

async function pollTerminalOutput() {
  try {
    const res = await fetch("/api/terminal/poll");
    if (res.ok) {
      const data = await res.json();
      if (data.output && term) {
        term.write(data.output);
      }
    }
  } catch (err) {
    // silently retry
  }
  setTimeout(pollTerminalOutput, 80);
}

// Timer Functions
function initTimer() {
  updateTimerDisplay();
  startTimer();

  document.getElementById("btnToggleTimer").addEventListener("click", () => {
    if (isTimerRunning) {
      pauseTimer();
    } else {
      startTimer();
    }
  });

  document.getElementById("btnResetTimer").addEventListener("click", () => {
    timerSeconds = 120 * 60;
    updateTimerDisplay();
    startTimer();
  });
}

function startTimer() {
  if (timerInterval) clearInterval(timerInterval);
  isTimerRunning = true;
  document.getElementById("btnToggleTimer").innerHTML = '<i class="fa-solid fa-pause"></i>';
  timerInterval = setInterval(() => {
    if (timerSeconds > 0) {
      timerSeconds--;
      updateTimerDisplay();
    } else {
      clearInterval(timerInterval);
      alert("⏱️ Time is up! Review your completed labs.");
    }
  }, 1000);
}

function pauseTimer() {
  isTimerRunning = false;
  clearInterval(timerInterval);
  document.getElementById("btnToggleTimer").innerHTML = '<i class="fa-solid fa-play"></i>';
}

function updateTimerDisplay() {
  const mins = Math.floor(timerSeconds / 60);
  const secs = timerSeconds % 60;
  const disp = `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
  document.getElementById("timerDisplay").innerText = disp;
}

// Cluster Status
async function refreshClusterStatus() {
  try {
    const res = await fetch("/api/cluster");
    const data = await res.json();
    const dot = document.getElementById("clusterDot");
    const text = document.getElementById("clusterStatusText");

    if (data.connected) {
      dot.className = "status-dot online";
      text.innerText = `Online (${data.context})`;
    } else {
      dot.className = "status-dot offline";
      text.innerText = "Cluster Offline (Click refresh)";
    }
  } catch (err) {
    document.getElementById("clusterDot").className = "status-dot offline";
    document.getElementById("clusterStatusText").innerText = "Offline";
  }
}

// Load Questions List with Filters
async function loadQuestionsList() {
  const module = document.getElementById("moduleSelect").value;
  const status = document.getElementById("statusSelect").value;
  const search = document.getElementById("searchInput").value.trim();

  let url = `/api/questions?module=${encodeURIComponent(module)}&status=${encodeURIComponent(status)}`;
  if (search) url += `&search=${encodeURIComponent(search)}`;

  try {
    const res = await fetch(url);
    allQuestions = await res.json();
    renderQuestionListDrawer();
  } catch (err) {
    console.error("Failed to load questions list:", err);
  }
}

function renderQuestionListDrawer() {
  const scrollContainer = document.getElementById("questionListScroll");
  scrollContainer.innerHTML = "";
  document.getElementById("listCountLabel").innerText = `Questions (${allQuestions.length})`;

  allQuestions.forEach(q => {
    const item = document.createElement("div");
    item.className = `q-nav-item ${q.status} ${q.flagged ? "flagged" : ""} ${q.id === currentQuestionId ? "active" : ""}`;
    item.id = `nav-${q.id}`;
    item.innerHTML = `
      <div class="item-id">${q.id}</div>
      <div class="item-title" title="${q.title}">${q.title}</div>
    `;
    item.onclick = () => {
      loadQuestion(q.id);
      document.getElementById("questionListDrawer").classList.add("hidden");
    };
    scrollContainer.appendChild(item);
  });
}

// Load Single Question
async function loadQuestion(qid) {
  try {
    const res = await fetch(`/api/question/${qid}`);
    if (!res.ok) return;
    const q = await res.json();
    currentQuestionData = q;
    currentQuestionId = qid;

    // Header info
    document.getElementById("headerQid").innerText = q.id;
    document.getElementById("headerTitle").innerText = q.title;
    document.getElementById("qTitle").innerText = `${q.id}: ${q.title}`;
    document.getElementById("qDomain").innerText = q.domain || q.module_name;
    document.getElementById("qTopic").innerText = q.topic;
    document.getElementById("qDifficulty").innerText = q.difficulty;
    document.getElementById("qTargetTime").innerHTML = `<i class="fa-regular fa-clock"></i> ${q.target_time}`;

    // Target namespace detection
    const nsMatch = q.scenario.match(/namespace\s+[`']?([a-zA-Z0-9_-]+)[`']?/i);
    const ns = nsMatch ? nsMatch[1] : "default";
    document.getElementById("qNamespaceBadge").innerHTML = `<i class="fa-solid fa-server"></i> Namespace: <b>${ns}</b>`;

    // Markdown bodies
    document.getElementById("qScenario").innerHTML = marked.parse(q.scenario);
    document.getElementById("hintText").innerHTML = marked.parse(q.explanation || "No hint available.");
    document.getElementById("solutionText").innerHTML = marked.parse(q.solution || "No solution provided.");

    // User Notes
    document.getElementById("userNotes").value = q.user_notes || "";

    // Flag button state
    const flagBtn = document.getElementById("btnToggleFlag");
    const flagIcon = document.getElementById("flagIcon");
    if (q.flagged) {
      flagBtn.classList.add("flagged");
      flagIcon.className = "fa-solid fa-flag";
    } else {
      flagBtn.classList.remove("flagged");
      flagIcon.className = "fa-regular fa-flag";
    }

    // Hide result & accordions on question switch
    document.getElementById("resultCard").classList.add("hidden");
    document.getElementById("hintBox").classList.add("hidden");
    document.getElementById("solutionBox").classList.add("hidden");

    // Highlight active in drawer
    document.querySelectorAll(".q-nav-item").forEach(el => el.classList.remove("active"));
    const activeEl = document.getElementById(`nav-${qid}`);
    if (activeEl) activeEl.classList.add("active");

  } catch (err) {
    console.error("Failed to load question:", err);
  }
}

// Verification / Grading Action
async function gradeWork() {
  const btn = document.getElementById("btnGrade");
  const resultCard = document.getElementById("resultCard");
  const resultHeader = document.getElementById("resultHeader");
  const resultIcon = document.getElementById("resultIcon");
  const resultMessage = document.getElementById("resultMessage");
  const resultOutput = document.getElementById("resultOutput");

  btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Grading...';
  btn.disabled = true;

  try {
    const res = await fetch(`/api/verify/${currentQuestionId}`, { method: "POST" });
    const data = await res.json();

    resultCard.classList.remove("hidden");
    if (data.passed) {
      resultCard.className = "result-card pass";
      resultIcon.innerHTML = '<i class="fa-solid fa-circle-check"></i>';
      resultMessage.innerText = data.message || "Passed!";
    } else {
      resultCard.className = "result-card fail";
      resultIcon.innerHTML = '<i class="fa-solid fa-circle-xmark"></i>';
      resultMessage.innerText = data.message || "Verification Failed";
    }

    resultOutput.innerText = data.output || "No output returned.";
    await loadStats();
    await loadQuestionsList();
  } catch (err) {
    resultCard.classList.remove("hidden");
    resultCard.className = "result-card fail";
    resultIcon.innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i>';
    resultMessage.innerText = "Error running verifier";
    resultOutput.innerText = String(err);
  } finally {
    btn.innerHTML = '<i class="fa-solid fa-circle-check"></i> <b>Check / Grade My Work</b>';
    btn.disabled = false;
  }
}

// Stats counter
async function loadStats() {
  try {
    const res = await fetch("/api/stats");
    const data = await res.json();
    document.getElementById("dailyStat").innerText = `${data.today_solved}/10`;
    document.getElementById("totalSolvedStat").innerText = `${data.solved}/${data.total}`;
  } catch (err) {
    console.error("Failed to load stats:", err);
  }
}

// Daily 10 Drill
async function startDailyDrill() {
  try {
    const res = await fetch("/api/daily");
    const drillQs = await res.json();
    if (drillQs && drillQs.length > 0) {
      allQuestions = drillQs;
      renderQuestionListDrawer();
      await loadQuestion(drillQs[0].id);
      timerSeconds = 60 * 60; // 60 minutes for daily 10 drill
      updateTimerDisplay();
      startTimer();
      alert(`🎯 Daily 10 Drill started! 10 questions selected across all domains. Timer set to 60 mins.`);
    }
  } catch (err) {
    console.error("Failed to start daily drill:", err);
  }
}

// Event Listeners
function initEventListeners() {
  document.getElementById("btnGrade").addEventListener("click", gradeWork);

  document.getElementById("btnToggleList").addEventListener("click", () => {
    document.getElementById("questionListDrawer").classList.toggle("hidden");
  });

  document.getElementById("moduleSelect").addEventListener("change", loadQuestionsList);
  document.getElementById("statusSelect").addEventListener("change", loadQuestionsList);

  let searchTimeout = null;
  document.getElementById("searchInput").addEventListener("input", () => {
    clearTimeout(searchTimeout);
    searchTimeout = setTimeout(loadQuestionsList, 300);
  });

  document.getElementById("btnDailyDrill").addEventListener("click", startDailyDrill);

  document.getElementById("btnRefreshCluster").addEventListener("click", async () => {
    await refreshClusterStatus();
  });

  document.getElementById("btnToggleHint").addEventListener("click", () => {
    document.getElementById("hintBox").classList.toggle("hidden");
  });

  document.getElementById("btnToggleSolution").addEventListener("click", () => {
    document.getElementById("solutionBox").classList.toggle("hidden");
  });

  document.getElementById("btnCloseResult").addEventListener("click", () => {
    document.getElementById("resultCard").classList.add("hidden");
  });

  document.getElementById("btnToggleFlag").addEventListener("click", async () => {
    if (!currentQuestionData) return;
    const newFlag = !currentQuestionData.flagged;
    currentQuestionData.flagged = newFlag ? 1 : 0;
    
    await fetch(`/api/progress/${currentQuestionId}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ flagged: newFlag })
    });
    
    const flagBtn = document.getElementById("btnToggleFlag");
    const flagIcon = document.getElementById("flagIcon");
    if (newFlag) {
      flagBtn.classList.add("flagged");
      flagIcon.className = "fa-solid fa-flag";
    } else {
      flagBtn.classList.remove("flagged");
      flagIcon.className = "fa-regular fa-flag";
    }
    loadQuestionsList();
  });

  // Auto-save user notes
  document.getElementById("userNotes").addEventListener("input", (e) => {
    clearTimeout(notesDebounce);
    const statusLabel = document.getElementById("notesSaveStatus");
    statusLabel.innerText = "Saving...";
    notesDebounce = setTimeout(async () => {
      await fetch(`/api/progress/${currentQuestionId}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_notes: e.target.value })
      });
      statusLabel.innerText = "Saved";
      setTimeout(() => { statusLabel.innerText = ""; }, 1500);
    }, 600);
  });

  // Next / Prev navigation
  document.getElementById("btnNextQ").addEventListener("click", () => {
    const currNum = parseInt(currentQuestionId.replace("Q", ""), 10);
    if (currNum < 1000) {
      const nextId = "Q" + String(currNum + 1).padStart(4, "0");
      loadQuestion(nextId);
    }
  });

  document.getElementById("btnPrevQ").addEventListener("click", () => {
    const currNum = parseInt(currentQuestionId.replace("Q", ""), 10);
    if (currNum > 1) {
      const prevId = "Q" + String(currNum - 1).padStart(4, "0");
      loadQuestion(prevId);
    }
  });

  // Terminal buttons
  document.getElementById("btnClearTerm").addEventListener("click", () => {
    if (term) term.clear();
  });

  document.getElementById("btnRestartTerm").addEventListener("click", () => {
    fetch("/api/terminal/input", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ input: "reset\n" })
    });
  });
}

// Split Pane Resizer
function initResizer() {
  const gutter = document.getElementById("gutter");
  const leftPane = document.getElementById("leftPane");
  let isDragging = false;

  gutter.addEventListener("mousedown", (e) => {
    isDragging = true;
    document.body.style.cursor = "col-resize";
  });

  window.addEventListener("mousemove", (e) => {
    if (!isDragging) return;
    const width = (e.clientX / window.innerWidth) * 100;
    if (width > 25 && width < 75) {
      leftPane.style.width = `${width}%`;
      if (fitAddon) fitAddon.fit();
    }
  });

  window.addEventListener("mouseup", () => {
    if (isDragging) {
      isDragging = false;
      document.body.style.cursor = "default";
      if (fitAddon) fitAddon.fit();
    }
  });
}
