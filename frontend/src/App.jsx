import { useEffect, useState } from "react";
import { fetchEscalations, submitTicket } from "./api.js";

function Tag({ children, kind }) {
  return <span className={`tag ${kind || ""}`}>{children}</span>;
}

function TicketForm({ onDone }) {
  const [form, setForm] = useState({ sender: "customer@example.com", subject: "", body: "" });
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

  async function onSubmit(e) {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      const data = await submitTicket(form);
      setResult(data);
      onDone();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section>
      <h3>Submit a ticket</h3>
      <form onSubmit={onSubmit}>
        <input value={form.sender} onChange={set("sender")} placeholder="Email" />
        <input value={form.subject} onChange={set("subject")} placeholder="Subject" required />
        <textarea value={form.body} onChange={set("body")} rows={6} placeholder="Describe the problem..." required />
        <button disabled={loading}>{loading ? "Thinking..." : "Triage ticket"}</button>
      </form>
      {error && <div className="card esc">Error: {error}</div>}
      {result && (
        <div className="card">
          <b>{result.ticket_id}</b>{" "}
          <Tag kind={result.resolution === "auto_replied" ? "auto" : "esc"}>{result.resolution}</Tag>
          <Tag>{result.category}</Tag>
          <Tag>{result.urgency}</Tag>
          <pre>{result.reply || result.escalation_summary}</pre>
        </div>
      )}
    </section>
  );
}

function Queue({ items, onRefresh }) {
  return (
    <section>
      <h3>Human escalation queue</h3>
      <button onClick={onRefresh}>Refresh</button>
      {items.length === 0 && <p>Queue is empty.</p>}
      {[...items].reverse().map((e, i) => (
        <div className="card" key={i}>
          <b>{e.ticket_id}</b> {e.subject}
          <br />
          <Tag>{e.category}</Tag>
          <Tag>{e.urgency}</Tag>
          <pre>{e.summary}</pre>
        </div>
      ))}
    </section>
  );
}

export default function App() {
  const [queue, setQueue] = useState([]);
  const refresh = () => fetchEscalations().then(setQueue).catch(() => {});
  useEffect(() => { refresh(); }, []);

  return (
    <main>
      <h1>Support Triage Agent</h1>
      <p className="sub">Classify, answer from the knowledge base, or escalate to a human.</p>
      <div className="grid">
        <TicketForm onDone={refresh} />
        <Queue items={queue} onRefresh={refresh} />
      </div>
    </main>
  );
}
