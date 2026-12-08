import { Link, useNavigate } from 'react-router-dom';
import { Leaf, LogOut } from 'lucide-react';
import Button from '../common/Button';
import { useAuth } from '../../context/AuthContext';
import { useToast } from '../../context/ToastContext';

const links = [
  { label: 'How it works', to: '/#how-it-works' },
  { label: 'Routines', to: '/#routines' },
  { label: 'Safety', to: '/#safety' },
];

export default function Navbar() {
  const { isAuthenticated, user, logout } = useAuth();
  const { notify } = useToast();
  const navigate = useNavigate();

  const handleLogout = async () => {
    await logout();
    notify('Signed out.', 'success');
    navigate('/');
  };

  return (
    <header className="sticky top-0 z-40 border-b border-beige/70 bg-cream/90 backdrop-blur-lg">
      <nav className="mx-auto flex max-w-7xl items-center justify-between gap-4 px-5 py-4 sm:px-8">
        <Link to="/" className="flex items-center gap-2" aria-label="Dermaverse home">
          <span className="grid h-9 w-9 place-items-center rounded-full bg-forest text-white">
            <Leaf size={18} />
          </span>
          <span className="font-display text-xl text-ink">Dermaverse</span>
        </Link>

        <div className="hidden items-center gap-8 md:flex">
          {links.map((link) => (
            <a key={link.label} href={link.to} className="text-sm text-muted transition hover:text-forest">
              {link.label}
            </a>
          ))}
        </div>

        <div className="flex items-center gap-2">
          {isAuthenticated ? (
            <>
              <Button to="/dashboard" variant="ghost" size="sm">
                Dashboard
              </Button>
              <button
                type="button"
                onClick={handleLogout}
                className="hidden items-center gap-2 rounded-full px-4 py-2 text-sm text-muted transition hover:bg-beige/60 hover:text-forest sm:inline-flex"
                aria-label="Sign out"
              >
                <LogOut size={16} />
                {user?.full_name?.split(' ')[0] || 'Sign out'}
              </button>
            </>
          ) : (
            <>
              <Button to="/login" variant="ghost" size="sm">
                Log in
              </Button>
              <Button to="/register" size="sm">
                Get started
              </Button>
            </>
          )}
        </div>
      </nav>
    </header>
  );
}
