import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import SourceList from "./SourceList";

function MessageBubble({ message }) {
  const isUser = message.role === "user";

  return (
    <div
      className={`message-row ${isUser ? "user-row" : "assistant-row"}`}
    >
      <div
        className={`message-bubble ${
          isUser ? "user-bubble" : "assistant-bubble"
        }`}
      >
        <div className="message-content">
          {isUser ? (
            <p>{message.content}</p>
          ) : (
            <ReactMarkdown remarkPlugins={[remarkGfm]}>
              {message.content || ""}
            </ReactMarkdown>
          )}
        </div>

        {!isUser && (
          <SourceList
            source={message.source}
            sources={message.sources}
          />
        )}
      </div>
    </div>
  );
}

export default MessageBubble;