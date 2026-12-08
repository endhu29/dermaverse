import { useEffect, useState } from 'react';
import { Check } from 'lucide-react';
import { getReferenceData } from '../../services/profileService';
import Spinner from '../common/Spinner';

export default function ConcernPicker({ selected = [], onChange, skinType, onSkinTypeChange }) {
  const [options, setOptions] = useState([]);
  const [skinTypes, setSkinTypes] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    getReferenceData()
      .then((data) => {
        if (!active) return;
        setOptions(data.concerns || []);
        setSkinTypes(data.skin_types || []);
      })
      .finally(() => active && setLoading(false));
    return () => {
      active = false;
    };
  }, []);

  const toggle = (key) => {
    onChange(selected.includes(key) ? selected.filter((item) => item !== key) : [...selected, key]);
  };

  if (loading) return <Spinner label="Loading options" />;

  return (
    <div className="space-y-6">
      {onSkinTypeChange && (
        <div>
          <p className="label">Your skin type (optional)</p>
          <div className="flex flex-wrap gap-2">
            {skinTypes.filter((type) => type !== 'unknown').map((type) => (
              <button
                key={type}
                type="button"
                onClick={() => onSkinTypeChange(skinType === type ? '' : type)}
                className={`rounded-full border px-4 py-2 text-sm capitalize transition ${
                  skinType === type
                    ? 'border-forest bg-forest text-white'
                    : 'border-beige bg-white text-muted hover:border-forest hover:text-forest'
                }`}
              >
                {type}
              </button>
            ))}
          </div>
          <p className="mt-2 text-xs text-muted">You can leave this blank until a model is available.</p>
        </div>
      )}

      <div>
        <p className="label">What would you like help with?</p>
        <div className="grid gap-3 sm:grid-cols-2">
          {options.map((option) => {
            const active = selected.includes(option.key);
            return (
              <button
                key={option.key}
                type="button"
                aria-pressed={active}
                onClick={() => toggle(option.key)}
                className={`flex items-start gap-3 rounded-2xl border p-4 text-left transition ${
                  active ? 'border-forest bg-sage/15' : 'border-beige bg-white hover:border-moss'
                }`}
              >
                <span className={`mt-0.5 grid h-5 w-5 shrink-0 place-items-center rounded-full border ${active ? 'border-forest bg-forest text-white' : 'border-beige bg-white'}`}>
                  {active && <Check size={13} />}
                </span>
                <span>
                  <span className="block text-sm font-medium text-ink">{option.name}</span>
                  <span className="mt-1 block text-xs leading-relaxed text-muted">{option.description}</span>
                </span>
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
}
