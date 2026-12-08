import { useEffect, useState } from 'react';
import { Activity, ArrowRight, Camera, Sparkles } from 'lucide-react';
import Button from '../../components/common/Button';
import Card from '../../components/common/Card';
import Spinner from '../../components/common/Spinner';
import EmptyState from '../../components/common/EmptyState';
import AnalysisCard from '../../components/skin/AnalysisCard';
import SafetyNotice from '../../components/skin/SafetyNotice';
import { useAuth } from '../../context/AuthContext';
import { useToast } from '../../context/ToastContext';
import { listAnalyses } from '../../services/analysisService';
import { listMyRecommendations } from '../../services/recommendationService';
import { getProfile } from '../../services/profileService';
import { getErrorMessage } from '../../services/api/client';

export default function DashboardPage() {
  const { user } = useAuth();
  const { notify } = useToast();
  const [analyses, setAnalyses] = useState([]);
  const [routines, setRoutines] = useState([]);
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    Promise.all([listAnalyses(), listMyRecommendations(), getProfile()])
      .then(([analysisData, routineData, profileData]) => {
        if (!active) return;
        setAnalyses(analysisData.items || []);
        setRoutines(routineData.items || []);
        setProfile(profileData);
      })
      .catch((error) => notify(getErrorMessage(error), 'error'))
      .finally(() => active && setLoading(false));
    return () => {
      active = false;
    };
  }, [notify]);

  if (loading) return <Spinner label="Loading your dashboard" />;

  return (
    <div className="space-y-8">
      <header className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <p className="text-sm text-muted">Your skin space</p>
          <h1 className="mt-1 text-4xl">Hello, {user?.full_name?.split(' ')[0]}</h1>
          <p className="mt-2 text-muted">Everything you've saved, in one quiet place.</p>
        </div>
        <Button to="/analyze">
          <Camera size={16} /> New analysis
        </Button>
      </header>

      <div className="grid gap-4 sm:grid-cols-3">
        {[
          { label: 'Analyses saved', value: analyses.length, icon: Activity },
          { label: 'Routines generated', value: routines.length, icon: Sparkles },
          { label: 'Skin type on file', value: profile?.skin_type ? `${profile.skin_type}` : 'Not set', icon: Activity },
        ].map(({ label, value, icon: Icon }) => (
          <Card key={label} className="flex items-center justify-between">
            <div>
              <p className="text-xs text-muted">{label}</p>
              <p className="mt-1 text-2xl font-display capitalize">{value}</p>
            </div>
            <span className="grid h-11 w-11 place-items-center rounded-2xl bg-sage/25 text-forest">
              <Icon size={19} />
            </span>
          </Card>
        ))}
      </div>

      <div className="grid gap-8 lg:grid-cols-[1.4fr_0.6fr]">
        <section>
          <div className="mb-4 flex items-center justify-between">
            <h2 className="text-2xl">Recent analyses</h2>
            <Button to="/history" variant="ghost" size="sm">
              All history <ArrowRight size={14} />
            </Button>
          </div>
          {analyses.length ? (
            <div className="grid gap-4 sm:grid-cols-2">
              {analyses.slice(0, 4).map((analysis) => (
                <AnalysisCard key={analysis.id} analysis={analysis} />
              ))}
            </div>
          ) : (
            <EmptyState
              title="No analyses yet"
              description="Add your first photo to see what's visible and start a routine."
              actionLabel="Upload a photo"
              actionTo="/analyze"
            />
          )}
        </section>

        <div className="space-y-6">
          <Card>
            <h3 className="text-lg">A note on results</h3>
            <p className="mt-2 text-sm leading-relaxed text-muted">
              Model-based image findings are pending until trained artifacts are added. Your saved
              concerns and skin type still generate a useful general routine.
            </p>
          </Card>
          <SafetyNotice />
        </div>
      </div>
    </div>
  );
}
