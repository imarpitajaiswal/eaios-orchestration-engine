export async function fetchWithAuth(path: string, init: RequestInit = {}) {
  const base = process.env.NEXT_PUBLIC_API_URL;
  if (!base) throw new Error("Configure NEXT_PUBLIC_API_URL");
  const token = localStorage.getItem("eaios_access_token");
  if (!token) throw new Error("Please sign in");
  const headers = new Headers(init.headers);
  headers.set("Authorization", "Bearer " + token);
  if (init.body && !headers.has("Content-Type")) headers.set("Content-Type", "application/json");
  const response = await fetch(base.replace(/\/$/, "") + "/" + path.replace(/^\//, ""), { ...init, headers });
  if (response.status === 401) {
    localStorage.removeItem("eaios_access_token");
    throw new Error("Session expired; please sign in again");
  }
  if (!response.ok) throw new Error("API request failed (" + response.status + ")");
  return response.json();
}
