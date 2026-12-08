import { useState } from 'react';
import { Outlet } from 'react-router-dom';
import { LogOut, Menu, X } from 'lucide-react';
import Sidebar from './Sidebar';
import { useAuth } from '../../context/AuthContext';
import { useToast } from '../../context/ToastContext';

export default function DashboardLayout() {
  const [open, setOpen] = useState(false);
  const { user, logout } = useAuth();
  const { notify } = useToast();

  const handleLogout = async () => {
    await logout();
    notify('Signed out.', 'success');
  };

  return (
    <div className="min-h-screen bg-cream lg:grid lg:grid-cols-[15rem_1fr]">
      <div className={`fixed inset-y-0 left-0 z-50 w-72 transform transition lg:static lg:w-auto lg:translate-x-0 ${open ? 'translate-x-0' : '-translate-x-full'}`}>
        <button
          type="button"
          className="absolute right-3 top-5 rounded-full p-2 text-muted lg:hidden"
          onClick={() => setOpen(false)}
          aria-label="Close navigation"
        >
          <X size={18} />
        </button>
        <Sidebar onNavigate={() => setOpen(false)} />
      </div>

      {open && (
        <button
          type="button"
          className="fixed inset-0 z-40 bg-ink/30 lg:hidden"
          onClick={() => setOpen(false)}
          aria-label="Close navigation overlay"
        />
      )}

      <div className="min-w-0">
        <header className="flex items-center justify-between border-b border-beige/70 bg-cream/80 px-5 py-4 backdrop-blur sm:px-8">
          <button
            type="button"
            className="rounded-2xl border border-beige bg-white p-2 text-forest lg:hidden"
            onClick={() => setOpen(true)}
            aria-label="Open navigation"
          >
            <Menu size={18} />
          </button>
          <div className="hidden sm:block">
            <p className="text-sm text-muted">Welcome back</p>
            <p className="font-medium text-ink">{user?.full_name}</p>
          </div>
          <button
            type="button"
            onClick={handleLogout}
            className="inline-flex items-center gap-2 rounded-full border border-beige bg-white px-4 py-2 text-sm text-muted transition hover:text-forest"
          >
            <LogOut size={15} />
            Sign out
          </button>
        </header>

        <main className="mx-auto max-w-6xl px-5 py-8 sm:px-8">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
