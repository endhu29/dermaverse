import { ArrowRight, Camera, ClipboardList, Leaf, ShieldCheck, Sparkles } from 'lucide-react';
import Button from '../../components/common/Button';

const steps = [
  {
    icon: Camera,
    title: 'Add one clear photo',
    text: 'Upload a facial image in even light. Your image is stored privately and validated before use.',
  },
  {
    icon: ClipboardList,
    title: 'Tell us what you notice',
    text: 'Choose any concerns you already see. Until a trained model is connected, these guide your routine.',
  },
  {
    icon: Sparkles,
    title: 'Get a simple routine',
    text: 'Receive a morning and night plan built around your skin type and selected concerns.',
  },
];

export default function LandingPage() {
  return (
    <div>
      <section className="relative overflow-hidden">
        <div className="pointer-events-none absolute -right-32 -top-32 h-[28rem] w-[28rem] rounded-full bg-gradient-to-br from-sage/50 to-beige/70 blur-3xl" />
        <div className="pointer-events-none absolute -bottom-40 -left-32 h-[24rem] w-[24rem] rounded-full bg-gradient-to-tr from-sand/60 to-white blur-3xl" />

        <div className="relative mx-auto grid max-w-7xl items-center gap-12 px-5 py-20 sm:px-8 lg:grid-cols-[1.05fr_0.95fr] lg:py-28">
          <div className="animate-fade-up">
            <span className="inline-flex items-center gap-2 rounded-full border border-beige bg-white/70 px-4 py-2 text-xs text-forest">
              <Leaf size={14} /> A calmer way to understand your skin
            </span>
            <h1 className="mt-6 max-w-2xl text-5xl leading-[1.05] sm:text-6xl">
              See what your skin is showing.
            </h1>
            <p className="mt-6 max-w-xl text-base leading-relaxed text-muted sm:text-lg">
              Dermaverse saves your photos, records what you notice, and builds a gentle, personalised
              skincare routine you can actually follow.
            </p>
            <div className="mt-9 flex flex-wrap gap-3">
              <Button to="/register" className="group">
                Start your first analysis
                <ArrowRight size={16} className="transition group-hover:translate-x-1" />
              </Button>
              <Button to="/login" variant="outline">
                I already have an account
              </Button>
            </div>
            <p className="mt-5 inline-flex items-center gap-2 text-xs text-muted">
              <ShieldCheck size={15} className="text-forest" />
              General skincare guidance, not a medical diagnosis.
            </p>
          </div>

          <div className="relative animate-fade-up [animation-delay:120ms]">
            <div className="absolute inset-6 rotate-3 rounded-4xl bg-gradient-to-br from-sage/40 to-beige/60" />
            <div className="relative rounded-4xl border border-beige bg-white/85 p-6 shadow-soft backdrop-blur">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-xs text-muted">Today's routine</p>
                  <p className="font-display text-2xl">A gentle start</p>
                </div>
                <span className="grid h-11 w-11 place-items-center rounded-full bg-forest text-white">
                  <Sparkles size={19} />
                </span>
              </div>
              <div className="mt-6 space-y-3">
                {[
                  ['Morning', 'Cleanse · Moisturise · SPF 30+'],
                  ['Night', 'Cleanse · Moisturise'],
                  ['Focus', 'Niacinamide for even tone'],
                ].map(([label, text]) => (
                  <div key={label} className="flex items-center justify-between rounded-2xl bg-cream px-4 py-3">
                    <span className="text-sm font-medium text-forest">{label}</span>
                    <span className="text-sm text-muted">{text}</span>
                  </div>
                ))}
              </div>
              <div className="mt-6 rounded-2xl border border-dashed border-moss/40 p-4 text-center text-xs text-muted">
                Your full routine appears after an analysis
              </div>
            </div>
          </div>
        </div>
      </section>

      <section id="how-it-works" className="border-y border-beige/70 bg-white/50 py-20">
        <div className="mx-auto max-w-7xl px-5 sm:px-8">
          <h2 className="text-3xl sm:text-4xl">How Dermaverse works</h2>
          <p className="mt-3 max-w-2xl text-muted">
            Three small steps, with honest language about what is known and what is still pending.
          </p>
          <div className="mt-10 grid gap-6 md:grid-cols-3">
            {steps.map(({ icon: Icon, title, text }) => (
              <div key={title} className="card animate-fade-up">
                <span className="grid h-12 w-12 place-items-center rounded-2xl bg-sage/25 text-forest">
                  <Icon size={21} />
                </span>
                <h3 className="mt-5 text-xl">{title}</h3>
                <p className="mt-2 text-sm leading-relaxed text-muted">{text}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section id="routines" className="py-20">
        <div className="mx-auto grid max-w-7xl gap-10 px-5 sm:px-8 lg:grid-cols-2 lg:items-center">
          <div>
            <h2 className="text-3xl sm:text-4xl">A routine made for real life</h2>
            <p className="mt-4 max-w-xl leading-relaxed text-muted">
              Each plan is split into morning and night steps, with ingredient notes and product types
              rather than invented brand claims. You can save every plan to your account.
            </p>
            <Button to="/register" variant="secondary" className="mt-7">
              Create your routine
            </Button>
          </div>
          <div className="grid gap-4 sm:grid-cols-2">
            {[
              ['Broad-spectrum SPF', 'Daily protection is the foundation of most routines.'],
              ['Barrier support', 'Ceramides and glycerin help keep skin comfortable.'],
              ['Targeted care', 'Niacinamide, vitamin C or retinoids based on your concerns.'],
              ['Slow changes', 'One new product at a time, introduced gently.'],
            ].map(([title, text]) => (
              <div key={title} className="rounded-4xl border border-beige bg-white/80 p-5 shadow-card">
                <p className="font-medium text-forest">{title}</p>
                <p className="mt-2 text-sm leading-relaxed text-muted">{text}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section id="safety" className="px-5 pb-24 sm:px-8">
        <div className="mx-auto max-w-5xl rounded-4xl bg-gradient-to-br from-forest to-ink px-8 py-12 text-center text-white shadow-soft sm:px-14">
          <ShieldCheck size={28} className="mx-auto" />
          <h2 className="mt-4 text-3xl text-white sm:text-4xl">Honest by design</h2>
          <p className="mx-auto mt-4 max-w-2xl leading-relaxed text-white/80">
            Image analysis modules are clearly marked as pending until trained models are added.
            Dermaverse never presents invented scores, and every routine includes a safety note.
          </p>
          <Button to="/register" variant="secondary" className="mt-8">
            Get started
          </Button>
        </div>
      </section>
    </div>
  );
}
