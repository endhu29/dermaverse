import Button from './Button';

export default function EmptyState({ title, description, actionLabel, actionTo, onAction }) {
  return (
    <div className="rounded-4xl border border-dashed border-beige bg-white/60 px-6 py-14 text-center">
      <h3 className="text-lg">{title}</h3>
      <p className="mx-auto mt-2 max-w-md text-sm text-muted">{description}</p>
      {(actionTo || onAction) && (
        <div className="mt-6">
          <Button to={actionTo} onClick={onAction} variant="secondary" size="sm">
            {actionLabel}
          </Button>
        </div>
      )}
    </div>
  );
}
