function ErrorBanner({ error, onRetry }) {
  if (!error) {
    return null;
  }

  return (
    <div className="error-banner">
      <p>{error}</p>

      {onRetry && (
        <button onClick={onRetry}>
          Retry
        </button>
      )}
    </div>
  );
}

export default ErrorBanner;