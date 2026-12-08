const tones = {
  sage: 'bg-sage/25 text-forest',
  beige: 'bg-beige text-forest',
  white: 'bg-white text-ink border border-beige',
  warn: 'bg-amber-100 text-amber-800',
};

export default function Badge({ children, tone = 'sage', className = '' }) {
  return (
    <span className={`inline-flex items-center rounded-full px-3 py-1 text-xs font-medium ${tones[tone]} ${className}`}>
      {children}
    </span>
  );
}
