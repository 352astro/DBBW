export function saveAuth(username){
  localStorage.setItem("excourt_user", username);
}

export function getAuth(){
  return localStorage.getItem("excourt_user");
}

export function clearAuth(){
  localStorage.removeItem("excourt_user");
}

export function requireAuthOrRedirect(){
  const u = getAuth();
  if(!u){
    window.location.href = "/";
  }
  return u;
}

