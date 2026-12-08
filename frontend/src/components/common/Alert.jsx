import { AlertCircle, CheckCircle2, Info } from 'lucide-react';

const tones = {
  error: { icon: AlertCircle, classes: 'border-red-200 bg-red-50 text-red-800' },
  success: { icon: CheckCircle2, classes: 'border-moss/30 bg-moss/10 text-forest' },
  info: { icon: Info, classes: 'border-beige bg-beige/50 text-ink' },
};

export default function Alert({ tone = 'info', title, children }) {
  const config = tones[tone] || tones.info;
  const Icon = config.icon;
  return (
    <div className={`flex gap-3 rounded-2xl border p-4 text-sm ${config.classes}`} role={tone === 'error' ? 'alert' : 'status'}>
      <Icon size={18} className="mt-0.5 shrink-0" />
      <div>
        {title && <p className="font-semibold">{title}</p>}
        {children && <div className={title ? 'mt-1' : ''}>{children}</div>}
      </div>
    </div>
  );
}
