import { useEffect, useRef, useState } from 'react';
import { ImagePlus, LockKeyhole, UploadCloud } from 'lucide-react';
import { uploadImage } from '../../services/uploadService';
import { getErrorMessage } from '../../services/api/client';
import Alert from '../common/Alert';

const ACCEPTED = 'image/jpeg,image/png,image/webp';

export default function ImageUploader({ onUploaded, storedName }) {
  const inputRef = useRef(null);
  const [preview, setPreview] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState('');
  const [uploaded, setUploaded] = useState(null);

  useEffect(() => {
    return () => {
      if (preview) URL.revokeObjectURL(preview);
    };
  }, [preview]);

  const handleFile = async (file) => {
    if (!file) return;
    if (!ACCEPTED.split(',').includes(file.type)) {
      setError('Use a JPG, PNG, or WEBP image.');
      return;
    }
    if (file.size > 10 * 1024 * 1024) {
      setError('The image must be under 10 MB.');
      return;
    }

    setError('');
    setUploaded(null);
    setUploading(true);
    const nextPreview = URL.createObjectURL(file);
    setPreview((prev) => {
      if (prev) URL.revokeObjectURL(prev);
      return nextPreview;
    });
    try {
      const result = await uploadImage(file);
      setUploaded(result);
      onUploaded?.(result);
    } catch (err) {
      setError(getErrorMessage(err));
      setUploaded(null);
    } finally {
      setUploading(false);
    }
  };

  const activePreview = preview;

  return (
    <div>
      <div
        className="group relative overflow-hidden rounded-4xl border border-dashed border-moss/50 bg-gradient-to-br from-white via-cream to-beige/60 p-8 text-center transition hover:border-forest"
        onDragOver={(event) => event.preventDefault()}
        onDrop={(event) => {
          event.preventDefault();
          handleFile(event.dataTransfer.files?.[0]);
        }}
      >
        {activePreview ? (
          <div className="relative mx-auto max-h-80 w-fit">
            <img src={activePreview} alt="Selected skin photo preview" className="max-h-80 rounded-3xl object-contain" />
            {uploading && (
              <div className="absolute inset-0 grid place-items-center rounded-3xl bg-cream/75 text-sm text-forest">
                Uploading and validating…
              </div>
            )}
          </div>
        ) : storedName || uploaded ? (
          <div className="mx-auto grid h-20 w-20 place-items-center rounded-full bg-sage/25 text-forest animate-slow-pulse">
            <ImagePlus size={30} />
          </div>
        ) : (
          <UploadCloud size={34} className="mx-auto text-forest" />
        )}

        <h3 className="mt-4 text-lg">
          {uploaded || storedName ? 'Photo ready to analyse' : 'Add a clear facial photo'}
        </h3>
        <p className="mx-auto mt-2 max-w-sm text-sm text-muted">
          Face the camera in even light. JPG, PNG, or WEBP up to 10 MB.
        </p>

        <input
          ref={inputRef}
          type="file"
          accept={ACCEPTED}
          className="sr-only"
          onChange={(event) => handleFile(event.target.files?.[0])}
          aria-label="Upload facial image"
        />
        <button
          type="button"
          onClick={() => inputRef.current?.click()}
          disabled={uploading}
          className="mt-6 rounded-full bg-forest px-5 py-2.5 text-sm font-medium text-white transition hover:bg-ink disabled:opacity-60"
        >
          {uploaded || storedName ? 'Choose another photo' : 'Choose photo'}
        </button>

        <p className="mt-4 inline-flex items-center gap-1.5 text-xs text-muted">
          <LockKeyhole size={13} /> Stored privately, never served publicly.
        </p>
      </div>

      {error && (
        <div className="mt-4">
          <Alert tone="error" title="We couldn't use that image">
            {error}
          </Alert>
        </div>
      )}
    </div>
  );
}
