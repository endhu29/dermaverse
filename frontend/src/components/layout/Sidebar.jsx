import { NavLink } from 'react-router-dom';
import {
  Activity,
  ClipboardList,
  LayoutDashboard,
  Leaf,
  Sparkles,
  UserRound,
  Users,
} from 'lucide-react';
import { useAuth } from '../../context/AuthContext';

const baseItems = [
  { to: '/dashboard', label: 'Overview', icon: LayoutDashboard },
  { to: '/analyze', label: 'New analysis', icon: Activity },
  { to: '/history', label: 'History', icon: ClipboardList },
  { to: '/recommendations', label: 'Routines', icon: Sparkles },
  { to: '/profile', label: 'Profile', icon: UserRound },
];

export default function Sidebar({ onNavigate }) {
  const { user } = useAuth();
  const items = user?.is_admin ? [...baseItems, { to: '/admin', label: 'Admin', icon: Users }] : baseItems;

  return (
    <aside className="flex h-full flex-col border-r border-beige/70 bg-white/70 px-4 py-6">
      <NavLink to="/" className="mb-8 flex items-center gap-2 px-3" onClick={onNavigate}>
        <span className="grid h-9 w-9 place-items-center rounded-full bg-forest text-white">
          <Leaf size={17} />
        </span>
        <span className="font-display text-lg">Dermaverse</span>
      </NavLink>

      <nav className="flex flex-1 flex-col gap-1" aria-label="Dashboard navigation">
        {items.map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            onClick={onNavigate}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-2xl px-3 py-2.5 text-sm transition ${
                isActive ? 'bg-forest text-white shadow-card' : 'text-muted hover:bg-beige/60 hover:text-forest'
              }`
            }
          >
            <Icon size={17} />
            {label}
          </NavLink>
        ))}
      </nav>

      <p className="mt-6 px-3 text-xs leading-relaxed text-muted">
        Your images stay private. Analysis is general guidance, not a diagnosis.
      </p>
    </aside>
  );
}
