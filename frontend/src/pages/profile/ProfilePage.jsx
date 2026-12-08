import { useEffect, useState } from 'react';
import Button from '../../components/common/Button';
import Card, { CardTitle } from '../../components/common/Card';
import Input from '../../components/common/Input';
import Alert from '../../components/common/Alert';
import Spinner from '../../components/common/Spinner';
import ConcernPicker from '../../components/skin/ConcernPicker';
import { useToast } from '../../context/ToastContext';
import { getProfile, updateProfile } from '../../services/profileService';
import { getErrorMessage } from '../../services/api/client';

const GOAL_OPTIONS = [
  'Clearer-looking skin',
  'Even tone',
  'Softer texture',
  'Calmer feel',
  'Stronger moisture barrier',
  'Healthy glow',
  'Sun protection habit',
];

export default function ProfilePage() {
  const { notify } = useToast();
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');
  const [form, setForm] = useState({
    skin_type: '',
    concerns: [],
    goals: [],
    allergies: '',
    notes: '',
  });

  useEffect(() => {
    let active = true;
    getProfile()
      .then((profile) => {
        if (!active) return;
        setForm({
          skin_type: profile.skin_type || '',
          concerns: profile.concerns || [],
          goals: profile.goals || [],
          allergies: profile.allergies || '',
          notes: profile.notes || '',
        });
      })
      .catch((err) => active && setError(getErrorMessage(err)))
      .finally(() => active && setLoading(false));
    return () => {
      active = false;
    };
  }, []);

  const toggleGoal = (goal) => {
    setForm((prev) => ({
      ...prev,
      goals: prev.goals.includes(goal) ? prev.goals.filter((item) => item !== goal) : [...prev.goals, goal],
    }));
  };

  const save = async (event) => {
    event.preventDefault();
    setSaving(true);
    setError('');
    try {
      const updated = await updateProfile({
        ...form,
        skin_type: form.skin_type || null,
        allergies: form.allergies || null,
        notes: form.notes || null,
      });
      setForm({
        skin_type: updated.skin_type || '',
        concerns: updated.concerns || [],
        goals: updated.goals || [],
        allergies: updated.allergies || '',
        notes: updated.notes || '',
      });
      notify('Profile saved.', 'success');
    } catch (err) {
      setError(getErrorMessage(err));
    } finally {
      setSaving(false);
    }
  };

  if (loading) return <Spinner label="Loading your profile" />;

  return (
    <div className="space-y-8">
      <header>
        <p className="text-sm text-muted">Your profile</p>
        <h1 className="mt-1 text-4xl">Skin details</h1>
        <p className="mt-2 max-w-2xl text-muted">
          This information helps personalise your routines. Share only what feels comfortable.
        </p>
      </header>

      {error && (
        <Alert tone="error" title="Couldn't save your profile">
          {error}
        </Alert>
      )}

      <form onSubmit={save} className="space-y-6">
        <Card>
          <CardTitle subtitle="Used as a starting point for recommendations">Skin type and concerns</CardTitle>
          <div className="mt-6">
            <ConcernPicker
              selected={form.concerns}
              onChange={(concerns) => setForm((prev) => ({ ...prev, concerns }))}
              skinType={form.skin_type}
              onSkinTypeChange={(skin_type) => setForm((prev) => ({ ...prev, skin_type }))}
            />
          </div>
        </Card>

        <Card>
          <CardTitle subtitle="Optional, but helpful">Goals</CardTitle>
          <div className="mt-5 flex flex-wrap gap-2">
            {GOAL_OPTIONS.map((goal) => {
              const active = form.goals.includes(goal);
              return (
                <button
                  key={goal}
                  type="button"
                  onClick={() => toggleGoal(goal)}
                  className={`rounded-full border px-4 py-2 text-sm transition ${
                    active
                      ? 'border-forest bg-forest text-white'
                      : 'border-beige bg-white text-muted hover:border-forest hover:text-forest'
                  }`}
                  aria-pressed={active}
                >
                  {goal}
                </button>
              );
            })}
          </div>
        </Card>

        <Card>
          <CardTitle subtitle="Keep this up to date for safer suggestions">Sensitivities and notes</CardTitle>
          <div className="mt-6 grid gap-5">
            <Input
              id="allergies"
              label="Allergies or sensitivities (optional)"
              placeholder="For example: fragrance, tea tree, certain sunscreens"
              value={form.allergies}
              onChange={(event) => setForm((prev) => ({ ...prev, allergies: event.target.value }))}
            />
            <div>
              <label className="label" htmlFor="profile-notes">
                Notes (optional)
              </label>
              <textarea
                id="profile-notes"
                rows={4}
                className="input resize-none"
                placeholder="Anything you'd like your routines to keep in mind."
                value={form.notes}
                onChange={(event) => setForm((prev) => ({ ...prev, notes: event.target.value }))}
              />
            </div>
          </div>
        </Card>

        <div className="flex items-center gap-4">
          <Button type="submit" loading={saving}>
            Save profile
          </Button>
          <p className="text-xs text-muted">You can update this anytime.</p>
        </div>
      </form>
    </div>
  );
}
