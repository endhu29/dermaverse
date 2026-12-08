import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import Button from '../../components/common/Button';
import Card from '../../components/common/Card';
import Badge from '../../components/common/Badge';
import Spinner from '../../components/common/Spinner';
import EmptyState from '../../components/common/EmptyState';
import RoutineList from '../../components/skin/RoutineList';
import SafetyNotice from '../../components/skin/SafetyNotice';
import { useToast } from '../../context/ToastContext';
import { listMyRecommendations, generateRecommendation } from '../../services/recommendationService';
import { listAnalyses } from '../../services/analysisService';
import { getErrorMessage } from '../../services/api/client';

export default function RecommendationsPage() {
  const { notify } = useToast();
  const [routines, setRoutines] = useState([]);
  const [analyses, setAnalyses] = useState([]);
  const [selected, setSelected] = useState('');
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);

  const load = async () => {
    const [routineData, analysisData] = await Promise.all([
      listMyRecommendations(),
      listAnalyses(),
    ]);
    setRoutines(routineData.items || []);
    setAnalyses(analysisData.items || []);
  };

  useEffect(() => {
    let active = true;
    load()
      .catch((error) => active && notify(getErrorMessage(error), 'error'))
      .finally(() => active && setLoading(false));
    return () => {
      active = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const current = routines[0] || null;
  const available = useMemo(
    () => analyses.filter((item) => !routines.some((routine) => routine.analysis_id === item.id)),
    [analyses, routines],
  );

  const generate = async () => {
    if (!selected) return;
    setGenerating(true);
    try {
      await generateRecommendation(selected);
      notify('Routine generated.', 'success');
      setSelected('');
      await load();
    } catch (error) {
      notify(getErrorMessage(error), 'error');
    } finally {
      setGenerating(false);
    }
  };

  if (loading) return <Spinner label="Loading routines" />;

  return (
    <div className="space-y-8">
      <header className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <p className="text-sm text-muted">Personalised care</p>
          <h1 className="mt-1 text-4xl">Your skincare routines</h1>
          <p className="mt-2 max-w-2xl text-muted">
            General suggestions based on the information you saved. No brand claims, no diagnosis.
          </p>
        </div>
        {available.length > 0 && (
          <div className="flex flex-wrap items-center gap-2">
            <select
              className="input max-w-xs"
              value={selected}
              onChange={(event) => setSelected(event.target.value)}
              aria-label="Select an analysis"
            >
              <option value="">Choose an analysis</option>
              {available.map((item) => (
                <option key={item.id} value={item.id}>
                  #{item.id} · {new Date(item.created_at).toLocaleDateString()}
                </option>
              ))}
            </select>
            <Button onClick={generate} loading={generating} disabled={!selected} size="sm">
              Generate
            </Button>
          </div>
        )}
      </header>

      {!current ? (
        <EmptyState
          title="No routines yet"
          description="Add an analysis and we'll build a gentle morning and night routine."
          actionLabel="Start an analysis"
          actionTo="/analyze"
        />
      ) : (
        <>
          <div className="flex flex-wrap items-center gap-3">
            <Badge tone="beige">Routine #{current.id}</Badge>
            <Badge tone="sage">Analysis #{current.analysis_id}</Badge>
            <span className="text-xs text-muted">
              Generated {new Date(current.created_at).toLocaleDateString()}
            </span>
          </div>

          <div className="grid gap-6 lg:grid-cols-2">
            <RoutineList title="Morning" subtitle="Protect and prepare" steps={current.morning_routine} />
            <RoutineList title="Night" subtitle="Cleanse and restore" steps={current.night_routine} />
          </div>

          <div className="grid gap-6 md:grid-cols-2">
            <Card>
              <h3 className="text-lg">Ingredients to look for</h3>
              <div className="mt-4 flex flex-wrap gap-2">
                {current.ingredients.map((item) => (
                  <Badge key={item} tone="white">{item}</Badge>
                ))}
              </div>
            </Card>
            <Card>
              <h3 className="text-lg">Product types</h3>
              <div className="mt-4 flex flex-wrap gap-2">
                {current.products.map((item) => (
                  <Badge key={item} tone="sage">{item}</Badge>
                ))}
              </div>
            </Card>
          </div>

          {routines.length > 1 && (
            <Card>
              <h3 className="text-lg">Earlier routines</h3>
              <ul className="mt-4 space-y-2 text-sm">
                {routines.slice(1).map((routine) => (
                  <li key={routine.id} className="flex justify-between border-b border-beige/60 pb-2 last:border-0">
                    <span>Routine #{routine.id} · Analysis #{routine.analysis_id}</span>
                    <span className="text-xs text-muted">
                      {new Date(routine.created_at).toLocaleDateString()}
                    </span>
                  </li>
                ))}
              </ul>
            </Card>
          )}

          <Card>
            <p className="text-sm leading-relaxed text-muted">{current.disclaimer}</p>
            <Link to={`/results/${current.analysis_id}`} className="mt-4 inline-block text-sm link">
              Back to this analysis
            </Link>
          </Card>

          <SafetyNotice />
        </>
      )}
    </div>
  );
}
