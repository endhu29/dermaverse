import { useEffect, useState } from 'react';
import Spinner from '../../components/common/Spinner';
import EmptyState from '../../components/common/EmptyState';
import AnalysisCard from '../../components/skin/AnalysisCard';
import ProgressTimeline from '../../components/skin/ProgressTimeline';
import { listAnalyses } from '../../services/analysisService';
import { listMyHistory } from '../../services/historyService';
import { useToast } from '../../context/ToastContext';
import { getErrorMessage } from '../../services/api/client';

export default function HistoryPage() {
  const { notify } = useToast();
  const [analyses, setAnalyses] = useState([]);
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    Promise.all([listAnalyses(), listMyHistory()])
      .then(([analysisData, historyData]) => {
        if (!active) return;
        setAnalyses(analysisData.items || []);
        setEvents(historyData.items || []);
      })
      .catch((error) => notify(getErrorMessage(error), 'error'))
      .finally(() => active && setLoading(false));
    return () => {
      active = false;
    };
  }, [notify]);

  if (loading) return <Spinner label="Loading history" />;

  return (
    <div className="space-y-8">
      <header>
        <p className="text-sm text-muted">Your record</p>
        <h1 className="mt-1 text-4xl">Analysis history</h1>
        <p className="mt-2 text-muted">Every saved photo and the steps that followed.</p>
      </header>

      {!analyses.length ? (
        <EmptyState
          title="Nothing here yet"
          description="Your analyses will appear here once you add a photo."
          actionLabel="Start an analysis"
          actionTo="/analyze"
        />
      ) : (
        <div className="grid gap-8 lg:grid-cols-[1.4fr_0.6fr]">
          <div className="grid gap-4 sm:grid-cols-2">
            {analyses.map((analysis) => (
              <AnalysisCard key={analysis.id} analysis={analysis} />
            ))}
          </div>
          <div className="space-y-6">
            <ProgressTimeline analyses={analyses} />
            <div className="card">
              <h3 className="text-lg">Recent activity</h3>
              <ul className="mt-4 space-y-3 text-sm text-muted">
                {events.slice(0, 8).map((event) => (
                  <li key={event.id} className="flex justify-between gap-3 border-b border-beige/60 pb-2 last:border-0">
                    <span>{event.event.replace(/_/g, ' ')}</span>
                    <span className="text-xs">{new Date(event.created_at).toLocaleDateString()}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
