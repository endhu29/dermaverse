import { Link, Outlet } from 'react-router-dom';
import { Leaf, ShieldCheck } from 'lucide-react';

export default function AuthLayout() {
  return (
    <div className="grid min-h-screen lg:grid-cols-2">
      <div className="hidden flex-col justify-between bg-gradient-to-br from-forest to-ink p-12 text-white lg:flex">
        <Link to="/" className="flex items-center gap-2 text-white">
          <span className="grid h-9 w-9 place-items-center rounded-full bg-white/15">
            <Leaf size={18} />
          </span>
          <span className="font-display text-xl">Dermaverse</span>
        </Link>
        <div>
          <h2 className="max-w-md text-4xl leading-tight text-white">A private space for your skin notes.</h2>
          <p className="mt-5 max-w-md leading-relaxed text-white/75">
            Save photos, track what changes, and keep every routine in one calm place.
          </p>
        </div>
        <p className="inline-flex items-center gap-2 text-xs text-white/70">
          <ShieldCheck size={15} /> General guidance, not a medical diagnosis.
        </p>
      </div>

      <div className="flex items-center justify-center px-5 py-12 sm:px-10">
        <div className="w-full max-w-md">
          <Link to="/" className="mb-8 inline-flex items-center gap-2 text-forest lg:hidden">
            <span className="grid h-9 w-9 place-items-center rounded-full bg-forest text-white">
              <Leaf size={18} />
            </span>
            <span className="font-display text-lg text-ink">Dermaverse</span>
          </Link>
          <Outlet />
        </div>
      </div>
    </div>
  );
}
