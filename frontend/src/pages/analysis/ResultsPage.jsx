import { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { ArrowRight, RefreshCw } from 'lucide-react';
import Button from '../../components/common/Button';
import Card, { CardTitle } from '../../components/common/Card';
import Badge from '../../components/common/Badge';
import Spinner from '../../components/common/Spinner';
import Alert from '../../components/common/Alert';
import SafetyNotice from '../../components/skin/SafetyNotice';
import { useToast } from '../../context/ToastContext';
import { getAnalysis, rerunAnalysis } from '../../services/analysisService';
import { getRecommendationForAnalysis, generateRecommendation } from '../../services/recommendationService';
import { getErrorMessage } from '../../services/api/client';

export default function ResultsPage() {
  const { id } = useParams();
  const { notify } = useToast();
  const [analysis, setAnalysis] = useState(null);
  const [recommendation, setRecommendation] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [rerunning, setRerunning] = useState(false);

  const load = async () => {
    const result = await getAnalysis(id);
    setAnalysis(result);
    try {
      setRecommendation(await getRecommendationForAnalysis(id));
    } catch {
      setRecommendation(null);
    }
  };

  useEffect(() => {
    let active = true;
    load()
      .catch((err) => active && setError(getErrorMessage(err)))
      .finally(() => active && setLoading(false));
    return () => {
      active = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  const rerun = async () => {
    setRerunning(true);
    try {
      setAnalysis(await rerunAnalysis(id));
      notify('Analysis refreshed.', 'success');
    } catch (err) {
      notify(getErrorMessage(err), 'error');
    } finally {
      setRerunning(false);
    }
  };

  const generate = async () => {
    try {
      setRecommendation(await generateRecommendation(id));
      notify('Routine generated.', 'success');
    } catch (err) {
      notify(getErrorMessage(err), 'error');
    }
  };

  if (loading) return <Spinner label="Loading your result" />;
  if (error || !analysis) {
    return (
      <Alert tone="error" title="Result unavailable">
        {error || 'This analysis could not be found.'}
        <div className="mt-4">
          <Button to="/history" variant="secondary" size="sm">Back to history</Button>
        </div>
      </Alert>
    );
  }

  return (
    <div className="space-y-8">
      <header className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <p className="text-sm text-muted">Analysis #{analysis.id}</p>
          <h1 className="mt-1 text-4xl">{analysis.image_filename}</h1>
          <p className="mt-2 text-sm text-muted">
            Saved {new Date(analysis.created_at).toLocaleString()}
          </p>
        </div>
        <div className="flex flex-wrap gap-3">
          <Button variant="outline" onClick={rerun} loading={rerunning}>
            <RefreshCw size={15} /> Re-run analysis
          </Button>
          <Button to="/recommendations">View routines</Button>
        </div>
      </header>

      <div className="grid gap-8 lg:grid-cols-[0.9fr_1.1fr]">
        <Card>
          <CardTitle subtitle="Private image saved with this analysis">Your photo</CardTitle>
          {analysis.image_data_url ? (
            <div className="relative mt-5 overflow-hidden rounded-3xl border border-beige bg-cream p-3">
              <img
                src={analysis.image_data_url}
                alt="Saved skin analysis"
                className="mx-auto max-h-[26rem] rounded-2xl object-contain"
              />
              <span className="pointer-events-none absolute inset-3 rounded-2xl border border-white/60 ring-1 ring-forest/10" />
            </div>
          ) : (
            <p className="mt-5 text-sm text-muted">Image preview unavailable.</p>
          )}
          <div className="mt-5 flex flex-wrap gap-2">
            <Badge tone={analysis.model_status === 'pending_model' ? 'warn' : 'sage'}>
              {analysis.model_status === 'pending_model' ? 'Model pending' : analysis.model_status || analysis.status}
            </Badge>
            {analysis.skin_type && (
              <Badge tone="beige" className="capitalize">
                {analysis.skin_type} skin · {analysis.skin_type_source}
              </Badge>
            )}
          </div>
        </Card>

        <div className="space-y-6">
          <Card>
            <CardTitle subtitle="What was recorded">Analysis notes</CardTitle>
            <p className="mt-4 text-sm leading-relaxed text-muted">{analysis.summary}</p>
            <div className="mt-6">
              <p className="label">Concerns you selected</p>
              <div className="flex flex-wrap gap-2">
                {analysis.concerns.length ? (
                  analysis.concerns.map((concern) => (
                    <Badge key={concern.key} tone="white">
                      {concern.name} · {concern.source}
                    </Badge>
                  ))
                ) : (
                  <p className="text-sm text-muted">No concerns selected.</p>
                )}
              </div>
            </div>
            {analysis.notes && (
              <div className="mt-6 rounded-2xl bg-cream p-4 text-sm text-muted">{analysis.notes}</div>
            )}
          </Card>

          <Alert tone="info" title="About model-based findings">
            No trained image model is connected yet, so Dermaverse has not produced any predicted
            scores or detected concerns from the photo. The details above come only from what you saved.
          </Alert>

          {recommendation ? (
            <Card>
              <CardTitle subtitle={`Generated ${new Date(recommendation.created_at).toLocaleDateString()}`}>
                Your routine is ready
              </CardTitle>
              <p className="mt-3 text-sm text-muted">
                {recommendation.morning_routine.length} morning steps · {recommendation.night_routine.length} night steps
              </p>
              <Link to="/recommendations" className="mt-5 inline-flex items-center gap-1.5 text-sm font-medium text-forest">
                Open routine <ArrowRight size={15} />
              </Link>
            </Card>
          ) : (
            <Card>
              <p className="text-sm text-muted">No routine has been generated for this analysis yet.</p>
              <Button variant="secondary" size="sm" className="mt-4" onClick={generate}>
                Generate routine
              </Button>
            </Card>
          )}

          <SafetyNotice />
        </div>
      </div>
    </div>
  );
}
