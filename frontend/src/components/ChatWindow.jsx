import MessageList from "./MessageList";
import ChatInput from "./ChatInput";
import ErrorBanner from "./ErrorBanner";

function ChatWindow({
  messages,
  loading,
  error,
  sendMessage,
  retryMessage,
}) {
  return (
    <div className="chat-window">
      <ErrorBanner
        error={error}
        onRetry={retryMessage}
      />

      <MessageList
        messages={messages}
        loading={loading}
      />

      <ChatInput
        onSend={sendMessage}
        loading={loading}
      />
    </div>
  );
}

export default ChatWindow;