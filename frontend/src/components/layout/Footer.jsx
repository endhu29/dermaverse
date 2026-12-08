import { Leaf } from 'lucide-react';

export default function Footer() {
  return (
    <footer className="border-t border-beige/70 bg-white/50">
      <div className="mx-auto flex max-w-7xl flex-col gap-4 px-5 py-8 text-sm text-muted sm:flex-row sm:items-center sm:justify-between sm:px-8">
        <div className="flex items-center gap-2 text-forest">
          <Leaf size={16} />
          <span className="font-display text-base">Dermaverse</span>
        </div>
        <p className="max-w-xl">
          General skincare guidance only. Dermaverse does not diagnose or treat medical conditions.
        </p>
        <p>© {new Date().getFullYear()} Dermaverse</p>
      </div>
    </footer>
  );
}
