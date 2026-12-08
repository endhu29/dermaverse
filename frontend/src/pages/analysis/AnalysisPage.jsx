import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Button from '../../components/common/Button';
import Card from '../../components/common/Card';
import Input from '../../components/common/Input';
import Alert from '../../components/common/Alert';
import ImageUploader from '../../components/skin/ImageUploader';
import ConcernPicker from '../../components/skin/ConcernPicker';
import SafetyNotice from '../../components/skin/SafetyNotice';
import { useToast } from '../../context/ToastContext';
import { createAnalysis } from '../../services/analysisService';
import { generateRecommendation } from '../../services/recommendationService';
import { getErrorMessage } from '../../services/api/client';

export default function AnalysisPage() {
  const navigate = useNavigate();
  const { notify } = useToast();
  const [upload, setUpload] = useState(null);
  const [concerns, setConcerns] = useState([]);
  const [skinType, setSkinType] = useState('');
  const [notes, setNotes] = useState('');
  const [error, setError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const submit = async (event) => {
    event.preventDefault();
    if (!upload) {
      setError('Upload a photo first.');
      return;
    }

    setSubmitting(true);
    setError('');
    try {
      const analysis = await createAnalysis({
        stored_name: upload.stored_name,
        original_filename: upload.original_filename,
        skin_type: skinType || null,
        concerns,
        notes: notes || null,
      });
      await generateRecommendation(analysis.id);
      notify('Analysis saved and routine generated.', 'success');
      navigate(`/results/${analysis.id}`);
    } catch (err) {
      setError(getErrorMessage(err));
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="space-y-8">
      <header>
        <p className="text-sm text-muted">New analysis</p>
        <h1 className="mt-1 text-4xl">Add a photo and note what you see</h1>
        <p className="mt-2 max-w-2xl text-muted">
          Your selections are saved with the analysis. They guide your routine while model-based
          image findings are still being prepared.
        </p>
      </header>

      <form onSubmit={submit} className="grid gap-8 lg:grid-cols-[0.9fr_1.1fr]">
        <div className="space-y-6">
          <ImageUploader onUploaded={setUpload} storedName={upload?.stored_name} />
          <Card>
            <label className="label" htmlFor="notes">
              Anything else? (optional)
            </label>
            <textarea
              id="notes"
              rows={3}
              className="input resize-none"
              placeholder="For example: this area has felt tight lately."
              value={notes}
              onChange={(event) => setNotes(event.target.value)}
            />
          </Card>
        </div>

        <Card>
          <h2 className="text-2xl">Your notes</h2>
          <p className="mt-2 text-sm text-muted">Pick only what you're comfortable sharing.</p>
          <div className="mt-6">
            <ConcernPicker
              selected={concerns}
              onChange={setConcerns}
              skinType={skinType}
              onSkinTypeChange={setSkinType}
            />
          </div>
        </Card>

        {error && (
          <div className="lg:col-span-2">
            <Alert tone="error" title="Couldn't save the analysis">
              {error}
            </Alert>
          </div>
        )}

        <div className="lg:col-span-2">
          <SafetyNotice />
        </div>

        <div className="flex flex-wrap items-center gap-4 lg:col-span-2">
          <Button type="submit" loading={submitting} disabled={!upload}>
            Save analysis and build routine
          </Button>
          {!upload && <p className="text-sm text-muted">Upload a photo to continue.</p>}
        </div>
      </form>
    </div>
  );
}
