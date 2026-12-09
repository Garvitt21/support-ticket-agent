export async function submitTicket(ticket) {
  const r = await fetch("/api/tickets", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(ticket),
  });
  if (!r.ok) throw new Error(await r.text());
  return r.json();
}

export async function fetchEscalations() {
  const r = await fetch("/api/escalations");
  if (!r.ok) throw new Error(await r.text());
  return r.json();
}
