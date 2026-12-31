function SourceList({ source, sources = [] }) {
  if (!source || source === "none") {
    return null;
  }

  const sourceLabels = {
    knowledge_base: "Knowledge Base",
    web: "Web Search",
    direct: "Direct Answer",
  };

  return (
    <div className="source-list">
      <div className="source-label">
        Source: {sourceLabels[source] || source}
      </div>

      {sources.length > 0 && (
        <div className="source-links">
          {sources.map((item, index) => (
            <a
              key={index}
              href={item.url}
              target="_blank"
              rel="noopener noreferrer"
            >
              {item.title || "View Source"}
            </a>
          ))}
        </div>
      )}
    </div>
  );
}

export default SourceList;