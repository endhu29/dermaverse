import { Link } from 'react-router-dom';
import { Loader2 } from 'lucide-react';

const variants = {
  primary: 'bg-forest text-white hover:bg-ink shadow-soft',
  secondary: 'bg-beige text-forest hover:bg-sand',
  outline: 'border border-forest/30 text-forest hover:bg-forest/5',
  ghost: 'text-forest hover:bg-forest/5',
};

export default function Button({
  children,
  variant = 'primary',
  size = 'md',
  loading = false,
  className = '',
  to,
  disabled,
  ...props
}) {
  const classes = [
    'inline-flex items-center justify-center gap-2 rounded-full font-medium transition duration-200',
    size === 'sm' ? 'px-4 py-2 text-sm' : 'px-6 py-3 text-sm',
    variants[variant],
    disabled || loading ? 'cursor-not-allowed opacity-60' : '',
    className,
  ].join(' ');

  const content = (
    <>
      {loading && <Loader2 size={16} className="animate-spin" />}
      {children}
    </>
  );

  if (to) {
    return (
      <Link to={to} className={classes} {...props}>
        {content}
      </Link>
    );
  }

  return (
    <button className={classes} disabled={disabled || loading} {...props}>
      {content}
    </button>
  );
}
