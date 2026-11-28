const state = {
  lessons: [],
  index: 0,
  view: localStorage.getItem("python-lab-view") === "lesson" ? "lesson" : "dashboard",
  drafts: loadJson("python-lab-drafts", {}),
  done: loadJson("python-lab-done", {}),
  busy: false,
};

const lessonList = document.querySelector("#lesson-list");
const progress = document.querySelector("#progress");
const lessonEl = document.querySelector("#lesson");
const dashboardEl = document.querySelector("#dashboard");
const loadError = document.querySelector("#load-error");
const codeEl = document.querySelector("#code");
const resultEl = document.querySelector("#result");

document.querySelector("#show-dashboard").addEventListener("click", showDashboard);
document.querySelector("#back-dashboard").addEventListener("click", showDashboard);
document.querySelector("#continue").addEventListener("click", continueLesson);
document.querySelector("#run").addEventListener("click", () => execute("run"));
document.querySelector("#check").addEventListener("click", () => execute("check"));
document.querySelector("#reset").addEventListener("click", resetDraft);
document.querySelector("#run-example").addEventListener("click", runExample);
codeEl.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
    event.preventDefault();
    execute("run");
  }
});
codeEl.addEventListener("input", () => {
  const lesson = current();
  if (!lesson) return;
  state.drafts[lesson.id] = codeEl.value;
  saveJson("python-lab-drafts", state.drafts);
});

loadLessons();

async function loadLessons() {
  try {
    const response = await fetch("/api/lessons");
    if (!response.ok) throw new Error("Lesson list was not available.");
    const payload = await response.json();
    state.lessons = payload.lessons;
    const savedIndex = Number(localStorage.getItem("python-lab-index") || "0");
    state.index = Number.isInteger(savedIndex) && savedIndex >= 0 && savedIndex < state.lessons.length
      ? savedIndex
      : 0;
    renderSidebar();
    if (state.view === "lesson") renderLesson();
    else renderDashboard(true);
  } catch (error) {
    progress.textContent = "Lessons did not load.";
    loadError.hidden = false;
    loadError.textContent = error.message || "The lesson server did not respond.";
  }
}

function current() {
  return state.lessons[state.index];
}

function selectLesson(index) {
  if (index < 0 || index >= state.lessons.length || state.busy) return;
  if (state.view === "lesson") rememberDraft();
  state.view = "lesson";
  state.index = index;
  localStorage.setItem("python-lab-view", "lesson");
  localStorage.setItem("python-lab-index", String(index));
  renderSidebar();
  renderLesson();
}

function showDashboard() {
  if (state.busy) return;
  if (state.view === "lesson") rememberDraft();
  state.view = "dashboard";
  localStorage.setItem("python-lab-view", "dashboard");
  renderSidebar();
  renderDashboard(true);
}

function continueLesson() {
  const unfinished = state.lessons.findIndex((lesson) => !state.done[lesson.id]);
  selectLesson(unfinished === -1 ? 0 : unfinished);
}

function renderSidebar() {
  lessonList.replaceChildren();
  state.lessons.forEach((lesson, index) => {
    const item = document.createElement("li");
    const button = document.createElement("button");
    button.type = "button";
    if (state.view === "lesson" && index === state.index) button.setAttribute("aria-current", "true");
    button.addEventListener("click", () => selectLesson(index));

    const number = document.createElement("span");
    number.className = "lesson-num";
    number.textContent = String(index + 1).padStart(2, "0");

    const title = document.createElement("span");
    title.textContent = lesson.title;

    button.append(number, title);
    if (state.done[lesson.id]) {
      const mark = document.createElement("span");
      mark.className = "done-mark";
      mark.textContent = "Done";
      button.append(mark);
    }
    item.append(button);
    lessonList.append(item);
  });
  const finished = state.lessons.filter((lesson) => state.done[lesson.id]).length;
  progress.textContent = `${finished} of ${state.lessons.length} finished`;
  const dashButton = document.querySelector("#show-dashboard");
  if (state.view === "dashboard") dashButton.setAttribute("aria-current", "true");
  else dashButton.removeAttribute("aria-current");
}

function lessonStatus(lesson) {
  if (state.done[lesson.id]) return "done";
  const draft = state.drafts[lesson.id];
  if (typeof draft === "string" && draft.trim() !== lesson.starter.trim()) return "started";
  return "new";
}

function renderDashboard(show) {
  if (show) {
    dashboardEl.hidden = false;
    lessonEl.hidden = true;
  }
  const total = state.lessons.length;
  const done = state.lessons.filter((lesson) => lessonStatus(lesson) === "done").length;
  const started = state.lessons.filter((lesson) => lessonStatus(lesson) === "started").length;
  const fresh = total - done - started;
  const nextIndex = state.lessons.findIndex((lesson) => !state.done[lesson.id]);
  document.querySelector("#stat-done").textContent = String(done);
  document.querySelector("#stat-started").textContent = String(started);
  document.querySelector("#stat-new").textContent = String(fresh);
  document.querySelector("#dash-meter").style.width = total ? `${Math.round((done / total) * 100)}%` : "0%";
  const summary = document.querySelector("#dash-summary");
  const continueButton = document.querySelector("#continue");
  if (nextIndex === -1) {
    summary.textContent = `All ${total} lessons are finished.`;
    continueButton.textContent = "Review the first lesson";
  } else if (done === 0 && started === 0) {
    summary.textContent = "Nothing finished yet. Start with the first lesson.";
    continueButton.textContent = "Start the first lesson";
  } else {
    summary.textContent = `${done} of ${total} finished. Next up: ${state.lessons[nextIndex].title}.`;
    continueButton.textContent = "Continue";
  }
  const board = document.querySelector("#board");
  board.replaceChildren();
  state.lessons.forEach((lesson, index) => {
    const status = lessonStatus(lesson);
    const card = document.createElement("button");
    card.type = "button";
    card.className = `card ${status}`;
    const number = document.createElement("span");
    number.className = "lesson-num";
    number.textContent = String(index + 1).padStart(2, "0");
    const title = document.createElement("span");
    title.textContent = lesson.title;
    const label = document.createElement("span");
    label.className = "status";
    label.textContent = status === "done" ? "Done" : status === "started" ? "Started" : "Not started";
    card.append(number, title, label);
    card.addEventListener("click", () => selectLesson(index));
    board.append(card);
  });
}

function renderLesson() {
  const lesson = current();
  dashboardEl.hidden = true;
  lessonEl.hidden = false;
  document.querySelector("#lesson-kicker").textContent = `Lesson ${state.index + 1} of ${state.lessons.length}`;
  document.querySelector("#lesson-title").textContent = lesson.title;
  document.querySelector("#lesson-explanation").textContent = lesson.explanation;
  document.querySelector("#example").textContent = lesson.example.replace(/\n$/, "");
  document.querySelector("#task").textContent = lesson.task;
  document.querySelector("#goal").textContent = lesson.expected;
  codeEl.value = state.drafts[lesson.id] ?? lesson.starter;
  clearResult("Run your program to see what Python prints.");
}

function rememberDraft() {
  const lesson = current();
  if (!lesson) return;
  state.drafts[lesson.id] = codeEl.value;
  saveJson("python-lab-drafts", state.drafts);
}

function resetDraft() {
  const lesson = current();
  if (!lesson || state.busy) return;
  codeEl.value = lesson.starter;
  state.drafts[lesson.id] = lesson.starter;
  saveJson("python-lab-drafts", state.drafts);
  clearResult("Reset to the starting program.");
}

async function runExample() {
  const lesson = current();
  if (!lesson || state.busy) return;
  await postRun(lesson.example, "run");
}

async function execute(mode) {
  const lesson = current();
  if (!lesson || state.busy) return;
  rememberDraft();
  await postRun(codeEl.value, mode);
}

async function postRun(code, mode) {
  const lesson = current();
  setBusy(true);
  clearResult(mode === "check" ? "Checking…" : "Running…");
  try {
    const path = mode === "check" ? "/api/check" : "/api/run";
    const payload = mode === "check"
      ? { lesson_id: lesson.id, code }
      : { code };
    const response = await fetch(path, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await response.json();
    if (!response.ok) {
      showResult({ stderr: (data.error || "The server rejected that program.") + "\n" }, "run");
      return;
    }
    if (mode === "check" && data.passed) {
      state.done[lesson.id] = true;
      saveJson("python-lab-done", state.done);
      renderSidebar();
      renderDashboard(false);
    }
    showResult(data, mode);
  } catch (error) {
    showResult({ stderr: "The lesson server did not respond.\n" }, "run");
  } finally {
    setBusy(false);
  }
}

function showResult(data, mode) {
  resultEl.replaceChildren();
  if (mode === "check") {
    const verdict = document.createElement("p");
    verdict.className = data.passed ? "verdict pass" : "verdict fail";
    if (data.timed_out) {
      verdict.textContent = "That ran too long. Look for a loop that never stops.";
    } else if (data.passed) {
      verdict.textContent = state.index < state.lessons.length - 1
        ? "That prints the right line."
        : "That prints the right line. You finished the last lesson.";
    } else if (data.stderr && !data.stdout) {
      verdict.textContent = "Python could not finish the program.";
    } else {
      verdict.textContent = "Not yet. Compare the goal with what Python printed.";
    }
    resultEl.append(verdict);
    if (data.passed && state.index < state.lessons.length - 1) {
      const next = document.createElement("button");
      next.type = "button";
      next.className = "next";
      next.textContent = "Next lesson";
      next.addEventListener("click", () => selectLesson(state.index + 1));
      resultEl.append(next);
    }
  }
  if (data.stdout) addBlock("Output", data.stdout, "stdout");
  if (data.stderr) addBlock("Python says", data.stderr, "stderr");
  if (!data.stdout && !data.stderr) addBlock("Output", "(nothing printed)", "stdout");
  resultEl.scrollIntoView({ block: "nearest" });
}

function addBlock(label, text, kind) {
  const pre = document.createElement("pre");
  pre.className = `output ${kind}`;
  const caption = document.createElement("span");
  caption.className = "output-label";
  caption.textContent = label;
  pre.append(caption, document.createTextNode(text.replace(/\s+$/, "")));
  resultEl.append(pre);
}

function clearResult(message) {
  resultEl.replaceChildren();
  const hint = document.createElement("p");
  hint.className = "hint";
  hint.textContent = message;
  resultEl.append(hint);
}

function setBusy(busy) {
  state.busy = busy;
  for (const id of ["run", "check", "reset", "run-example"]) {
    document.querySelector(`#${id}`).disabled = busy;
  }
}

function loadJson(key, fallback) {
  try {
    const parsed = JSON.parse(localStorage.getItem(key) || "");
    if (parsed && typeof parsed === "object") return parsed;
  } catch (error) {
    return fallback;
  }
  return fallback;
}

function saveJson(key, value) {
  localStorage.setItem(key, JSON.stringify(value));
}
