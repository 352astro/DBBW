const API_BASE = ""; // same origin

function $(id){return document.getElementById(id)}

function setMessage(text, type){
  const el = $("message");
  el.textContent = text || "";
  el.className = "message" + (type ? ` ${type}` : "");
}

function switchTab(to){
  const isLogin = to === "login";
  $("tab-login").classList.toggle("active", isLogin);
  $("tab-register").classList.toggle("active", !isLogin);
  $("panel-login").classList.toggle("hidden", !isLogin);
  $("panel-register").classList.toggle("hidden", isLogin);
  setMessage("");
}

$("tab-login").addEventListener("click", () => switchTab("login"));
$("tab-register").addEventListener("click", () => switchTab("register"));

async function postJSON(path, data){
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

$("btn-login").addEventListener("click", async () => {
  const username = $("login-username").value.trim();
  const password = $("login-password").value;
  if(!username || !password){ setMessage("请输入用户名和密码", "error"); return; }
  setMessage("登录中...");
  try {
    const res = await postJSON("/auth/login", {username, password});
    setMessage(res?.message || "登录成功", "success");
  } catch(e){
    setMessage(String(e.message || e), "error");
  }
});

$("btn-register").addEventListener("click", async () => {
  const username = $("register-username").value.trim();
  const password = $("register-password").value;
  if(!username || !password){ setMessage("请输入用户名和密码", "error"); return; }
  if(password.length < 6){ setMessage("密码至少6位", "error"); return; }
  setMessage("注册中...");
  try {
    const res = await postJSON("/auth/register", {username, password});
    setMessage(res?.message || "注册成功", "success");
    switchTab("login");
    $("login-username").value = username;
  } catch(e){
    setMessage(String(e.message || e), "error");
  }
});


