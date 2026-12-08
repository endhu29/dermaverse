export default function RoutineList({ title, subtitle, steps = [] }) {
  return (
    <section className="card">
      <div className="flex items-baseline justify-between gap-4">
        <h3 className="text-xl">{title}</h3>
        {subtitle && <span className="text-xs text-muted">{subtitle}</span>}
      </div>

      {steps.length === 0 ? (
        <p className="mt-4 text-sm text-muted">No steps recorded.</p>
      ) : (
        <ol className="mt-6 space-y-0">
          {steps.map((step, index) => (
            <li key={step.step ?? index} className="relative flex gap-4 pb-6 last:pb-0">
              <div className="flex flex-col items-center">
                <span className="grid h-8 w-8 shrink-0 place-items-center rounded-full bg-forest text-sm font-medium text-white">
                  {index + 1}
                </span>
                {index < steps.length - 1 && <span className="mt-1 h-full w-px bg-beige" />}
              </div>
              <div className="pb-1">
                <p className="font-medium text-ink">{step.name}</p>
                <p className="mt-1 text-sm leading-relaxed text-muted">{step.detail}</p>
                {step.tip && <p className="mt-2 text-xs italic text-forest/80">{step.tip}</p>}
              </div>
            </li>
          ))}
        </ol>
      )}
    </section>
  );
}
