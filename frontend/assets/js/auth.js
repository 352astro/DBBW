export function saveAuth(username, token){
  localStorage.setItem("excourt_user", username);
  if(token) localStorage.setItem("excourt_token", token);
}

export function getAuth(){
  return localStorage.getItem("excourt_user");
}

export function getToken(){
  return localStorage.getItem("excourt_token");
}

export function clearAuth(){
  localStorage.removeItem("excourt_user");
  localStorage.removeItem("excourt_token");
}

export function requireAuthOrRedirect(){
  const u = getAuth();
  const t = getToken();
  if(!u || !t){
    window.location.href = "/";
  }
  return u;
}

