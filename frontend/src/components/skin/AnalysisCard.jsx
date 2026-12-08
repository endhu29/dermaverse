import { Link } from 'react-router-dom';
import { ArrowUpRight, CalendarDays, Sparkles } from 'lucide-react';
import Badge from '../common/Badge';

const formatDate = (value) =>
  value ? new Date(value).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' }) : '—';

export default function AnalysisCard({ analysis }) {
  return (
    <article className="group rounded-4xl border border-beige bg-white/80 p-5 shadow-card transition hover:-translate-y-0.5 hover:shadow-soft">
      <div className="flex items-start justify-between gap-3">
        <div>
          <p className="text-xs text-muted">{formatDate(analysis.created_at)}</p>
          <h3 className="mt-1 text-lg">{analysis.image_filename}</h3>
        </div>
        <Badge tone={analysis.model_status === 'pending_model' ? 'warn' : 'sage'}>
          {analysis.model_status === 'pending_model' ? 'Model pending' : analysis.status}
        </Badge>
      </div>

      <div className="mt-5 flex flex-wrap gap-2">
        {analysis.skin_type && (
          <Badge tone="beige" className="capitalize">
            {analysis.skin_type} skin
          </Badge>
        )}
        {analysis.concerns.slice(0, 3).map((concern) => (
          <Badge key={concern.key} tone="white">
            {concern.name}
          </Badge>
        ))}
      </div>

      <Link
        to={`/results/${analysis.id}`}
        className="mt-6 inline-flex items-center gap-1.5 text-sm font-medium text-forest group-hover:underline"
      >
        View result <ArrowUpRight size={15} />
      </Link>

      <div className="mt-4 flex items-center gap-4 border-t border-beige/70 pt-4 text-xs text-muted">
        <span className="inline-flex items-center gap-1.5">
          <CalendarDays size={13} /> Saved
        </span>
        <span className="inline-flex items-center gap-1.5">
          <Sparkles size={13} /> {analysis.concerns.length} concerns
        </span>
      </div>
    </article>
  );
}
