import { Activity, AlertTriangle, Plus } from 'lucide-react';

export default function TrafficDashboard({ reports, onAdd }) {
  const counts = ['Light', 'Moderate', 'Heavy', 'Blocked'].map((level) => ({ level, count: reports.filter((report) => report.level === level).length }));
  return (
    <section className="panel-section traffic-section">
      <div className="section-heading heading-with-action"><span>COMMUNITY TRAFFIC</span><button onClick={onAdd} type="button"><Plus size={14} /> Add note</button></div>
      <p className="notice-copy"><AlertTriangle size={14} /> User-submitted notes only — not a verified live traffic feed.</p>
      <div className="traffic-counts">{counts.map((item) => <div key={item.level}><b>{item.count}</b><span>{item.level}</span></div>)}</div>
      <div className="report-list">{reports.slice(0, 3).map((report) => <div className="report-item" key={report.id}><span><Activity size={13} />{report.place}</span><small>{report.level} · {new Date(report.at).toLocaleString()}</small></div>)}</div>
    </section>
  );
}
