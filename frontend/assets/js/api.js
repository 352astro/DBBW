const API_BASE = ""; // same origin

export async function postJSON(path, data){
  const res = await fetch(API_BASE + path, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify(data)
  });
  const text = await res.text();
  let json;
  try { json = text ? JSON.parse(text) : {}; } catch { json = {detail: text}; }
  if(!res.ok){
    const err = json?.detail || json?.message || "请求失败";
    throw new Error(err);
  }
  return json;
}

export function $(id){ return document.getElementById(id); }

export function setMessage(text, type){
  const el = $("message");
  if(!el) return;
  el.textContent = text || "";
  el.className = "message" + (type ? ` ${type}` : "");
}

