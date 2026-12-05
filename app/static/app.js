const $ = (id) => document.getElementById(id);
const api = async (url, method = "GET", body) => {
  const r = await fetch(url, {method, headers: {"Content-Type": "application/json"},
    body: body ? JSON.stringify(body) : undefined});
  if (r.status === 204) return null;
  const j = await r.json();
  if (!r.ok) throw new Error(j.error || "erro");
  return j;
};
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));

let members = [];

async function load() {
  members = await api("/api/members");
  $("members").innerHTML = members.map((m) =>
    `<li>${esc(m.name)} <span class="hint">${m.load_hours}h <button class="del" data-m="${m.id}">✕</button></span></li>`).join("");
  const tasks = await api("/api/tasks");
  $("tasks").innerHTML = tasks.map((t) => `<tr>
    <td>${t.id}</td><td>${esc(t.title)}</td><td><span class="tag">${esc(t.category)}</span></td>
    <td><span class="tag ${esc(t.priority)}">${esc(t.priority)}</span></td><td>${t.hours}</td>
    <td><select data-assign="${t.id}"><option value="">—</option>${members.map((m) =>
      `<option value="${m.id}" ${m.id === t.assignee_id ? "selected" : ""}>${esc(m.name)}</option>`).join("")}</select></td>
    <td><select data-status="${t.id}">${["pendente", "andamento", "concluida"].map((s) =>
      `<option ${s === t.status ? "selected" : ""}>${s}</option>`).join("")}</select></td>
    <td><button class="del" data-t="${t.id}">✕</button></td></tr>`).join("");
}

$("btn-classify").onclick = async () => {
  const text = `${$("title").value}. ${$("desc").value}`;
  if (!$("title").value.trim()) return;
  const r = await api("/api/classify", "POST", {text});
  $("priority").value = r.priority; $("category").value = r.category; $("hours").value = r.suggested_hours;
  $("ai-box").textContent = `IA: prioridade ${r.priority} (${(r.priority_confidence * 100).toFixed(0)}%), ` +
    `categoria ${r.category} (${(r.category_confidence * 100).toFixed(0)}%)`;
};

$("btn-add").onclick = async () => {
  try {
    await api("/api/tasks", "POST", {title: $("title").value, description: $("desc").value,
      priority: $("priority").value, category: $("category").value, hours: $("hours").value});
    for (const id of ["title", "desc", "priority", "category", "hours"]) $(id).value = "";
    $("ai-box").textContent = "";
    load();
  } catch (e) { alert(e.message); }
};

$("btn-member").onclick = async () => {
  try { await api("/api/members", "POST", {name: $("member").value}); $("member").value = ""; load(); }
  catch (e) { alert(e.message); }
};

$("btn-opt").onclick = async () => {
  $("opt-box").textContent = "Simulando circuito quântico...";
  try {
    const r = await api("/api/optimize", "POST", {});
    const names = Object.fromEntries(members.map((m) => [m.id, m.name]));
    const loads = Object.entries(r.loads).map(([id, h]) => `${names[id]}: ${h}h`).join(" | ");
    const q = r.quantum_log.filter((l) => l.method === "QAOA")
      .map((l) => `${l.qubits} qubits, p=${l.layers}, P(ótimo)=${(l.prob_optimal * 100).toFixed(1)}%`).join("\n");
    $("opt-box").textContent = `Cargas: ${loads}\nDesbalanceamento: ${r.imbalance}h\n${q}`;
    load();
  } catch (e) { $("opt-box").textContent = e.message; }
};

document.addEventListener("click", async (e) => {
  const d = e.target.dataset;
  if (d.t) { await api(`/api/tasks/${d.t}`, "DELETE"); load(); }
  if (d.m) { await api(`/api/members/${d.m}`, "DELETE"); load(); }
});
document.addEventListener("change", async (e) => {
  const d = e.target.dataset;
  if (d.status) await api(`/api/tasks/${d.status}`, "PUT", {status: e.target.value});
  if (d.assign) await api(`/api/tasks/${d.assign}`, "PUT", {assignee_id: e.target.value ? +e.target.value : null});
  if (d.status || d.assign) load();
});

load();
