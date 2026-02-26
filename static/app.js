// ── State ────────────────────────────────────────────────────────────────
const state = {
  profile: null,
  lessons: [],
  currentLesson: null,
  // Per-exercise: { code, passed, output, error, hintVisible }
  exState: {},
};

// ── API helpers ───────────────────────────────────────────────────────────
async function api(method, path, body) {
  const opts = {
    method,
    headers: { 'Content-Type': 'application/json' },
  };
  if (body) opts.body = JSON.stringify(body);
  const res = await fetch(path, opts);
  return res.json();
}

// ── Profile colors ────────────────────────────────────────────────────────
const AVATAR_COLORS = ['#4c97ff','#ff8c1a','#9966ff','#59c059','#ff6680','#5cb1d6','#cf63cf'];
function avatarColor(id) { return AVATAR_COLORS[(id - 1) % AVATAR_COLORS.length]; }
function avatarInitial(name) { return (name || '?').charAt(0).toUpperCase(); }

// ── Init ──────────────────────────────────────────────────────────────────
async function init() {
  const [profiles, profile] = await Promise.all([
    api('GET', '/api/profiles'),
    api('GET', '/api/profile'),
  ]);

  if (profile.hasProfile) {
    state.profile = profile;
    showApp();
    await loadLessons();
  } else if (profiles.length === 0) {
    // Nobody exists yet — show first-time setup
    showModal();
  } else {
    // Students exist but none selected — show picker
    showProfileSelector(profiles);
  }
}

// ── First-time modal (creates first profile) ──────────────────────────────
function showModal() {
  document.getElementById('modal').classList.remove('hidden');
  setTimeout(() => document.getElementById('name-input').focus(), 50);
}

function hideModal() {
  document.getElementById('modal').classList.add('hidden');
}

async function submitName() {
  const name = document.getElementById('name-input').value.trim();
  const errEl = document.getElementById('modal-error');
  if (!name) { errEl.classList.remove('hidden'); return; }
  errEl.classList.add('hidden');
  const result = await api('POST', '/api/profiles', { name });
  if (result.id) {
    state.profile = { id: result.id, name: result.name, hasProfile: true };
    hideModal();
    showApp();
    await loadLessons();
  }
}

document.getElementById('start-btn').addEventListener('click', submitName);
document.getElementById('name-input').addEventListener('keydown', e => {
  if (e.key === 'Enter') submitName();
});

// ── Profile selector ──────────────────────────────────────────────────────
function showProfileSelector(profiles) {
  const sel = document.getElementById('profile-selector');
  sel.classList.remove('hidden');
  renderProfileGrid(profiles);
  // Reset the add-form state
  document.getElementById('add-profile-form').classList.add('hidden');
  document.getElementById('add-profile-btn').classList.remove('hidden');
  document.getElementById('new-profile-name').value = '';
}

function hideProfileSelector() {
  document.getElementById('profile-selector').classList.add('hidden');
}

function renderProfileGrid(profiles) {
  const grid = document.getElementById('profile-grid');
  grid.innerHTML = profiles.map(p => `
    <div class="profile-card" data-id="${p.id}">
      <button class="profile-delete" data-id="${p.id}" title="Remove student">✕</button>
      <div class="profile-avatar" style="background:${avatarColor(p.id)}">${avatarInitial(p.name)}</div>
      <div class="profile-name">${escHtml(p.name)}</div>
      <div class="profile-completed">${p.completed}/10 done</div>
    </div>
  `).join('');

  grid.querySelectorAll('.profile-card').forEach(card => {
    card.addEventListener('click', e => {
      if (e.target.closest('.profile-delete')) return;
      selectProfile(+card.dataset.id);
    });
  });

  grid.querySelectorAll('.profile-delete').forEach(btn => {
    btn.addEventListener('click', async e => {
      e.stopPropagation();
      const pid = +btn.dataset.id;
      const name = btn.closest('.profile-card').querySelector('.profile-name').textContent;
      if (!confirm(`Remove ${name} and all their progress?`)) return;
      await api('DELETE', `/api/profiles/${pid}`);
      const profiles = await api('GET', '/api/profiles');
      if (profiles.length === 0) {
        hideProfileSelector();
        showModal();
      } else {
        renderProfileGrid(profiles);
      }
    });
  });
}

async function selectProfile(profileId) {
  const result = await api('POST', '/api/session', { profile_id: profileId });
  state.profile = { id: result.id, name: result.name, hasProfile: true };
  hideProfileSelector();
  showApp();
  await loadLessons();
}

// Add student form inside selector
document.getElementById('add-profile-btn').addEventListener('click', () => {
  document.getElementById('add-profile-btn').classList.add('hidden');
  document.getElementById('add-profile-form').classList.remove('hidden');
  setTimeout(() => document.getElementById('new-profile-name').focus(), 50);
});

async function createNewProfile() {
  const name = document.getElementById('new-profile-name').value.trim();
  const errEl = document.getElementById('add-profile-error');
  if (!name) { errEl.classList.remove('hidden'); return; }
  errEl.classList.add('hidden');
  const result = await api('POST', '/api/profiles', { name });
  if (result.id) {
    state.profile = { id: result.id, name: result.name, hasProfile: true };
    hideProfileSelector();
    showApp();
    await loadLessons();
  }
}

document.getElementById('create-profile-btn').addEventListener('click', createNewProfile);
document.getElementById('new-profile-name').addEventListener('keydown', e => {
  if (e.key === 'Enter') createNewProfile();
});

// ── App visibility ────────────────────────────────────────────────────────
function showApp() {
  document.getElementById('app').classList.remove('hidden');
  const chip = document.getElementById('switch-user-btn');
  chip.classList.remove('hidden');
  document.getElementById('header-name').textContent = state.profile.name;
  const av = document.getElementById('header-avatar');
  av.textContent = avatarInitial(state.profile.name);
  av.style.background = avatarColor(state.profile.id);
}

document.getElementById('switch-user-btn').addEventListener('click', async () => {
  const profiles = await api('GET', '/api/profiles');
  showProfileSelector(profiles);
});

// ── Reset ─────────────────────────────────────────────────────────────────
document.getElementById('reset-btn').addEventListener('click', async () => {
  const name = state.profile ? state.profile.name : 'this student';
  if (!confirm(`Reset all of ${name}'s progress? Their name is kept.`)) return;
  await api('POST', '/api/reset');
  state.lessons = [];
  state.currentLesson = null;
  state.exState = {};
  await loadLessons();
  document.getElementById('lesson-content').innerHTML =
    '<div class="welcome-screen"><div class="welcome-icon">🐍</div>' +
    '<h2>Progress reset</h2><p>Choose a lesson to start again.</p></div>';
});

// ── Lessons ────────────────────────────────────────────────────────────────
async function loadLessons() {
  state.lessons = await api('GET', '/api/lessons');
  renderSidebar();
}

async function loadLesson(n) {
  if (state.currentLesson && state.currentLesson.number === n) return;
  const lesson = await api('GET', `/api/lessons/${n}`);
  state.currentLesson = lesson;
  state.exState = {};
  renderLesson();
  renderSidebar();
  document.getElementById('content').scrollTop = 0;
}

// ── Sidebar ───────────────────────────────────────────────────────────────
function renderSidebar() {
  const list = document.getElementById('lesson-list');
  const completed = state.lessons.filter(l => l.completed).length;
  const total = state.lessons.length;
  const current = state.currentLesson ? state.currentLesson.number : null;

  list.innerHTML = state.lessons.map(l => {
    const isDone = l.completed;
    const isActive = l.number === current;
    const dotClass = isDone ? 'done' : (isActive ? 'current' : '');
    const itemClass = [isDone ? 'completed' : '', isActive ? 'active' : ''].filter(Boolean).join(' ');
    const icon = isDone ? '✓' : l.number;
    return `<div class="lesson-item ${itemClass}" data-n="${l.number}">
      <div class="lesson-dot ${dotClass}">${icon}</div>
      <span class="lesson-item-title">${l.number}. ${l.title}</span>
    </div>`;
  }).join('');

  list.querySelectorAll('.lesson-item').forEach(el => {
    el.addEventListener('click', () => loadLesson(+el.dataset.n));
  });

  const pct = total > 0 ? Math.round((completed / total) * 100) : 0;
  document.getElementById('progress-fill').style.width = pct + '%';
  document.getElementById('progress-label').textContent =
    `${completed} / ${total} lessons complete`;
}

// ── Lesson rendering ──────────────────────────────────────────────────────
function renderLesson() {
  const lesson = state.currentLesson;
  const content = document.getElementById('lesson-content');

  const objectivesHtml = lesson.objectives.map(o =>
    `<li>${escHtml(o)}</li>`
  ).join('');

  const sectionsHtml = lesson.sections.map(renderSection).join('');
  const exercisesHtml = lesson.exercises.map((ex, i) => renderExercise(ex, i)).join('');

  const isAllComplete = state.lessons.find(l => l.number === lesson.number)?.completed;

  content.innerHTML = `
    <div class="lesson-header">
      <div class="lesson-number">Lesson ${lesson.number}</div>
      <div class="lesson-title">${escHtml(lesson.title)}</div>
      <div class="lesson-tagline">${escHtml(lesson.tagline)}</div>
    </div>
    <div class="objectives-box">
      <h4>In this lesson</h4>
      <ul>${objectivesHtml}</ul>
    </div>
    <div class="theory-area">${sectionsHtml}</div>
    ${lesson.exercises.length > 0 ? `
      <div class="exercises-header">💻 Exercises</div>
      ${exercisesHtml}
      <div class="complete-btn-wrap" id="complete-wrap">
        ${isAllComplete
          ? '<div class="lesson-complete-banner"><h3>✓ Lesson Complete!</h3><p>Choose the next lesson from the sidebar.</p></div>'
          : `<button class="btn-complete" id="complete-btn" disabled>Mark Lesson Complete</button>`
        }
      </div>
    ` : ''}
  `;

  // Attach exercise event handlers
  lesson.exercises.forEach((ex, i) => bindExercise(ex, i));

  if (!isAllComplete && lesson.exercises.length > 0) {
    checkAllPassed();
  }
}

// ── Section renderers ─────────────────────────────────────────────────────
function renderSection(sec) {
  switch (sec.type) {
    case 'heading':
      return `<h2>${escHtml(sec.text)}</h2>`;
    case 'text':
      return `<p class="section-text">${renderInline(sec.content)}</p>`;
    case 'callout':
      return `<div class="callout ${sec.level}">${renderInlineMultiline(sec.content)}</div>`;
    case 'code':
      return renderCodeBlock(sec);
    case 'comparison':
      return renderComparison(sec);
    default:
      return '';
  }
}

function renderCodeBlock(sec) {
  const labelHtml = sec.label
    ? `<div class="code-block-label">${escHtml(sec.label)}</div>` : '';
  const outputHtml = sec.output
    ? `<div class="code-output"><div class="code-output-label">Output</div>${escHtml(sec.output)}</div>` : '';
  return `<div class="code-block-wrap">
    ${labelHtml}
    <div class="code-block">${highlight(sec.code)}</div>
    ${outputHtml}
  </div>`;
}

function renderComparison(sec) {
  const blocksHtml = sec.scratch.map(line =>
    line === ''
      ? `<div class="scratch-block empty"></div>`
      : `<div class="scratch-block ${sec.category}">${escHtml(line)}</div>`
  ).join('');
  const noteHtml = sec.note
    ? `<p class="section-text" style="margin-top:8px;font-size:13px;color:var(--text-dim)">${renderInline(sec.note)}</p>` : '';
  return `
    <div class="comparison-wrap">
      <div class="comparison-scratch">${blocksHtml}</div>
      <div class="comparison-arrow">→</div>
      <div class="comparison-python">
        <div class="code-block">${highlight(sec.python)}</div>
      </div>
    </div>
    ${noteHtml}
  `;
}

// ── Exercise rendering ────────────────────────────────────────────────────
function renderExercise(ex, i) {
  const id = `ex-${i}`;
  const starter = ex.starter_code || '';
  return `
    <div class="exercise-card" id="${id}">
      <div class="exercise-head">
        <div class="exercise-num">${ex.number}</div>
        <div class="exercise-title">${escHtml(ex.title)}</div>
        <div class="exercise-status" id="${id}-status"></div>
      </div>
      <div class="exercise-body">
        <div class="exercise-desc" id="${id}-desc">${renderInlineMultiline(ex.description)}</div>
        <div class="editor-wrap">
          <div class="line-numbers" id="${id}-ln">1</div>
          <textarea class="code-editor" id="${id}-ed" spellcheck="false" autocorrect="off" autocapitalize="off">${escHtml(starter)}</textarea>
        </div>
        <div class="exercise-actions">
          <button class="btn-run" id="${id}-run">▶ Run</button>
          <button class="btn-hint" id="${id}-hint">💡 Hint</button>
          <button class="btn-skip" id="${id}-skip">Skip →</button>
        </div>
        <div id="${id}-hint-panel" class="hint-panel hidden">
          <strong>Hint</strong>
          <div class="hint-code">${highlight(ex.hint)}</div>
        </div>
        <div id="${id}-output" class="output-panel hidden">
          <div class="output-label">Output</div>
          <div class="output-text" id="${id}-out-text"></div>
        </div>
        <div id="${id}-feedback" class="feedback-panel hidden"></div>
      </div>
    </div>
  `;
}

function bindExercise(ex, i) {
  const id = `ex-${i}`;
  const ed = document.getElementById(`${id}-ed`);
  const ln = document.getElementById(`${id}-ln`);

  // Line numbers sync
  const updateLn = () => {
    const lines = ed.value.split('\n').length;
    ln.innerHTML = Array.from({ length: lines }, (_, j) => j + 1).join('<br>');
    ln.scrollTop = ed.scrollTop;
  };
  ed.addEventListener('input', updateLn);
  ed.addEventListener('scroll', () => { ln.scrollTop = ed.scrollTop; });
  updateLn();

  // Tab key → 4 spaces
  ed.addEventListener('keydown', e => {
    if (e.key === 'Tab') {
      e.preventDefault();
      const start = ed.selectionStart;
      const end = ed.selectionEnd;
      ed.value = ed.value.slice(0, start) + '    ' + ed.value.slice(end);
      ed.selectionStart = ed.selectionEnd = start + 4;
      updateLn();
    }
  });

  // Run button
  document.getElementById(`${id}-run`).addEventListener('click', () => runExercise(ex, i));

  // Hint toggle
  document.getElementById(`${id}-hint`).addEventListener('click', () => {
    const panel = document.getElementById(`${id}-hint-panel`);
    panel.classList.toggle('hidden');
  });

  // Skip → show solution in editor
  document.getElementById(`${id}-skip`).addEventListener('click', () => {
    ed.value = ex.solution;
    updateLn();
  });
}

// ── Run code ──────────────────────────────────────────────────────────────
async function runExercise(ex, i) {
  const id = `ex-${i}`;
  const code = document.getElementById(`${id}-ed`).value;
  const runBtn = document.getElementById(`${id}-run`);
  runBtn.disabled = true;
  runBtn.textContent = '⏳ Running...';

  const result = await api('POST', '/api/run', {
    code,
    mock_inputs: ex.mock_inputs,
    check_output_contains: ex.check_output_contains,
    check_code_contains: ex.check_code_contains,
    run_only: ex.run_only,
  });

  runBtn.disabled = false;
  runBtn.textContent = '▶ Run';

  // Show output
  const outPanel = document.getElementById(`${id}-output`);
  const outText = document.getElementById(`${id}-out-text`);
  const hasOutput = result.output && result.output.trim();
  const hasError = !result.success && result.error;

  if (hasOutput || hasError) {
    outPanel.classList.remove('hidden');
    if (hasOutput) {
      outText.className = 'output-text';
      outText.textContent = result.output;
    }
    if (hasError && !result.success) {
      outText.className = 'output-text output-error';
      outText.textContent = result.error || result.output;
    }
  } else {
    outPanel.classList.add('hidden');
  }

  // Show feedback
  const fb = document.getElementById(`${id}-feedback`);
  fb.classList.remove('hidden', 'feedback-pass', 'feedback-fail');
  if (result.check_passed) {
    fb.classList.add('feedback-pass');
    fb.textContent = '✓ ' + (result.check_message || 'Looks great!');
    markExercisePassed(i);
  } else {
    fb.classList.add('feedback-fail');
    fb.textContent = '✗ ' + (result.check_message || 'Not quite — try again!');
    if (!result.success && !result.check_message) {
      fb.textContent = '✗ ' + (result.error || 'There was an error — check your code.');
    }
  }
}

function markExercisePassed(i) {
  const id = `ex-${i}`;
  const card = document.getElementById(id);
  card.classList.add('passed');
  document.getElementById(`${id}-status`).textContent = '✓';
  document.getElementById(`${id}-num`) && (document.getElementById(`${id}-num`).textContent = '✓');
  const numEl = card.querySelector('.exercise-num');
  if (numEl) { numEl.textContent = '✓'; }
  state.exState[i] = { ...(state.exState[i] || {}), passed: true };
  checkAllPassed();
}

function checkAllPassed() {
  const lesson = state.currentLesson;
  if (!lesson || lesson.exercises.length === 0) return;
  const allPassed = lesson.exercises.every((_, i) => state.exState[i]?.passed);
  const btn = document.getElementById('complete-btn');
  if (btn) btn.disabled = !allPassed;

  if (allPassed) {
    const btn = document.getElementById('complete-btn');
    if (btn) {
      btn.addEventListener('click', completeLesson, { once: true });
    }
  }
}

async function completeLesson() {
  const n = state.currentLesson.number;
  await api('POST', `/api/lessons/${n}/complete`);
  state.lessons = await api('GET', '/api/lessons');
  renderSidebar();

  const wrap = document.getElementById('complete-wrap');
  if (wrap) {
    wrap.innerHTML = '<div class="lesson-complete-banner"><h3>🎉 Lesson Complete!</h3>' +
      '<p>Great work! Choose the next lesson from the sidebar.</p></div>';
  }

  // If this was the last lesson, show course complete
  const allDone = state.lessons.every(l => l.completed);
  if (allDone) showCourseComplete();
}

// ── Course complete ───────────────────────────────────────────────────────
function showCourseComplete() {
  const content = document.getElementById('lesson-content');
  content.innerHTML = `
    <div class="course-complete">
      <div class="trophy">🏆</div>
      <h2>Course Complete!</h2>
      <p>You've finished all 10 lessons. Amazing work!</p>
      <ul>
        <li>Variables — storing information</li>
        <li>Printing — showing output with print()</li>
        <li>Math — operators and calculations</li>
        <li>Input — interactive programs</li>
        <li>Conditionals — if/elif/else decisions</li>
        <li>For loops — repeating a set number of times</li>
        <li>While loops — repeating until a condition changes</li>
        <li>Lists — storing collections of data</li>
        <li>Functions — reusable blocks of code</li>
        <li>A real project — putting it all together</li>
      </ul>
    </div>
  `;
}

// ── Inline text rendering ─────────────────────────────────────────────────
// Renders `backtick` → <code> and **bold** → <strong>
function renderInline(str) {
  return escHtml(str)
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
}

function renderInlineMultiline(str) {
  return str.split('\n').map(line => renderInline(line)).join('\n');
}

// ── HTML escape ───────────────────────────────────────────────────────────
function escHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

// ── Syntax highlighter ────────────────────────────────────────────────────
const KEYWORDS = new Set([
  'import', 'from', 'def', 'class', 'return', 'if', 'elif', 'else',
  'for', 'while', 'in', 'not', 'and', 'or', 'break', 'continue',
  'True', 'False', 'None', 'pass', 'with', 'as', 'try', 'except',
  'finally', 'raise', 'lambda', 'yield', 'global', 'nonlocal',
]);
const BUILTINS = new Set([
  'print', 'input', 'int', 'float', 'str', 'bool', 'list', 'dict',
  'tuple', 'set', 'len', 'range', 'enumerate', 'zip', 'map', 'filter',
  'sorted', 'reversed', 'max', 'min', 'sum', 'abs', 'round', 'type',
  'isinstance', 'append', 'random', 'randint',
]);

function highlight(code) {
  const lines = String(code).split('\n');
  return lines.map(line => {
    let result = '';
    let i = 0;
    while (i < line.length) {
      // Comment: everything from # to end of line
      if (line[i] === '#') {
        result += `<span class="hl-comment">${escHtml(line.slice(i))}</span>`;
        break;
      }

      // Triple-quoted strings (simplified: f"""...""" or """...""")
      if (
        (line[i] === 'f' || line[i] === 'r') &&
        line[i + 1] === '"' && line[i + 2] === '"' && line[i + 3] === '"'
      ) {
        const end = line.indexOf('"""', i + 4);
        const j = end === -1 ? line.length : end + 3;
        result += `<span class="hl-string">${escHtml(line.slice(i, j))}</span>`;
        i = j; continue;
      }

      // f-string or regular string
      const isF = (line[i] === 'f' || line[i] === 'r') &&
        (line[i + 1] === '"' || line[i + 1] === "'");
      const isStr = line[i] === '"' || line[i] === "'";

      if (isF || isStr) {
        const offset = isF ? 1 : 0;
        const q = line[i + offset];
        let j = i + offset + 1;
        while (j < line.length) {
          if (line[j] === '\\') { j += 2; continue; }
          if (line[j] === q) { j++; break; }
          j++;
        }
        result += `<span class="hl-string">${escHtml(line.slice(i, j))}</span>`;
        i = j; continue;
      }

      // Number
      if (/[0-9]/.test(line[i]) && (i === 0 || !/[a-zA-Z_]/.test(line[i - 1]))) {
        let j = i;
        while (j < line.length && /[0-9._]/.test(line[j])) j++;
        result += `<span class="hl-number">${escHtml(line.slice(i, j))}</span>`;
        i = j; continue;
      }

      // Identifier or keyword
      if (/[a-zA-Z_]/.test(line[i])) {
        let j = i;
        while (j < line.length && /[a-zA-Z_0-9]/.test(line[j])) j++;
        const word = line.slice(i, j);
        if (KEYWORDS.has(word)) {
          result += `<span class="hl-keyword">${word}</span>`;
        } else if (BUILTINS.has(word)) {
          result += `<span class="hl-builtin">${word}</span>`;
        } else {
          result += escHtml(word);
        }
        i = j; continue;
      }

      // Everything else
      result += escHtml(line[i]);
      i++;
    }
    return result;
  }).join('\n');
}

// ── Boot ──────────────────────────────────────────────────────────────────
init();
