import { Link } from 'react-router-dom';

const formatDate = (value) =>
  new Date(value).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' });

export default function ProgressTimeline({ analyses = [] }) {
  if (!analyses.length) return null;

  return (
    <div className="card">
      <h3 className="text-xl">Your timeline</h3>
      <p className="mt-1 text-sm text-muted">Every saved analysis, newest first.</p>
      <ol className="mt-6 space-y-0">
        {analyses.map((analysis, index) => (
          <li key={analysis.id} className="relative flex gap-4 pb-6 last:pb-0">
            <div className="flex flex-col items-center">
              <span className="h-3 w-3 rounded-full bg-forest ring-4 ring-sage/30" />
              {index < analyses.length - 1 && <span className="mt-2 h-full w-px bg-beige" />}
            </div>
            <div>
              <p className="text-sm font-medium text-ink">{formatDate(analysis.created_at)}</p>
              <p className="mt-0.5 text-xs text-muted">
                {analysis.skin_type ? `${analysis.skin_type} skin · ` : ''}
                {analysis.concerns.length} concerns · {analysis.status}
              </p>
              <Link to={`/results/${analysis.id}`} className="mt-1 inline-block text-xs link">
                Open result
              </Link>
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}
