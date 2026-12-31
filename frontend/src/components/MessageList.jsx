import { useEffect, useRef } from "react";
import MessageBubble from "./MessageBubble";
import LoadingDots from "./LoadingDots";

function MessageList({ messages, loading }) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  return (
    <div className="message-list">
      {messages.length === 0 && (
        <div className="welcome-message">
          <h2>Welcome to Agentic RAG Assistant</h2>
          <p>
            Ask me anything. I'll search your knowledge
            base or the web to find an answer.
          </p>
        </div>
      )}

      {messages.map((message) => (
        <MessageBubble
          key={message.id}
          message={message}
        />
      ))}

      {loading && <LoadingDots />}

      <div ref={bottomRef} />
    </div>
  );
}

export default MessageList;