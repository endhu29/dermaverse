import { ShieldCheck } from 'lucide-react';
import Alert from '../common/Alert';

export default function SafetyNotice({ children }) {
  return (
    <Alert tone="info" title="General guidance, not a medical diagnosis">
      {children || (
        <>
          Dermaverse offers general skincare suggestions. It does not diagnose conditions or replace
          advice from a qualified clinician. Patch test new products and stop use if irritation occurs.
        </>
      )}
      <span className="mt-2 inline-flex items-center gap-1.5 text-xs text-forest">
        <ShieldCheck size={14} /> Your safety comes first
      </span>
    </Alert>
  );
}
