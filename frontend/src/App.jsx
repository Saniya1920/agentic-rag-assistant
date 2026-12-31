import { useState } from 'react'
import ReactMarkdown from 'react-markdown'
import useChat from './hooks/useChat'
import './App.css'

const exampleQuestions = [
  'What can you help me with?',
  'Explain the latest developments in AI.',
  'How does Agentic RAG work?',
]

function App() {
  const [question, setQuestion] = useState('')

  const {
    messages,
    loading,
    error,
    sendMessage,
    retryMessage,
    clearError,
    clearChat,
  } = useChat()

  const handleSubmit = async (e) => {
    e.preventDefault()

    const currentQuestion = question.trim()

    if (!currentQuestion || loading) return

    setQuestion('')
    await sendMessage(currentQuestion)
  }

  const handleExampleClick = async (example) => {
    if (loading) return

    setQuestion('')
    await sendMessage(example)
  }

  const handleQuestionChange = (e) => {
    setQuestion(e.target.value)
    clearError()
  }

  const getSourceLabel = (source) => {
    const labels = {
      knowledge_base: 'Knowledge Base',
      web: 'Web Search',
      direct: 'Direct Answer',
      none: 'No Source',
    }

    return labels[source] || 'Unknown'
  }

  return (
    <div className="app-container">

      {/* Sidebar */}
      <aside className="sidebar">
        <h2 className="brand">Agentic RAG</h2>

        <button
          type="button"
          className="new-chat-button"
          onClick={clearChat}
        >
          + New Chat
        </button>

        <div className="sidebar-info">
          <p>Powered by</p>
          <span>LangGraph · Groq · Pinecone</span>
          <span>Tavily · FastAPI</span>
        </div>
      </aside>

      {/* Main Chat Area */}
      <main className="chat-container">

        {/* Header */}
        <header className="chat-header">
          <h2>AI Assistant</h2>

          <span className="status" aria-live="polite">
            {loading ? '● Thinking...' : '● Ready'}
          </span>
        </header>

        {/* Messages */}
        <section
          className="messages-container"
          aria-live="polite"
          aria-label="Chat messages"
        >

          {messages.length === 0 ? (
            <div className="welcome-screen">
              <h1>How can I help you today?</h1>

              <p>
                Ask a question. I'll search my knowledge base
                or the web to find an answer.
              </p>

              {/* Example Questions */}
              <div className="example-questions">
                {exampleQuestions.map((example, index) => (
                  <button
                    type="button"
                    key={index}
                    onClick={() => handleExampleClick(example)}
                    disabled={loading}
                  >
                    {example}
                  </button>
                ))}
              </div>
            </div>
          ) : (
            messages.map((message, index) => (
              <div
                key={index}
                className={`message ${message.role}`}
              >
                <div className="message-role">
                  {message.role === 'user'
                    ? 'You'
                    : 'AI Assistant'}
                </div>

                <div className="message-content">
                  {message.role === 'assistant' ? (
                    <ReactMarkdown>
                      {message.content}
                    </ReactMarkdown>
                  ) : (
                    message.content
                  )}
                </div>

                {/* Sources */}
                {message.role === 'assistant' && (
                  <div className="message-source">
                    <small>
                      Source: {getSourceLabel(message.source)}
                    </small>

                    {message.sources?.length > 0 && (
                      <ul>
                        {message.sources.map((source, i) => (
                          <li key={i}>
                            {source.url ? (
                              <a
                                href={source.url}
                                target="_blank"
                                rel="noopener noreferrer"
                              >
                                {source.title || source.url}
                              </a>
                            ) : (
                              source.title || 'Document source'
                            )}
                          </li>
                        ))}
                      </ul>
                    )}
                  </div>
                )}
              </div>
            ))
          )}

          {/* Loading Indicator */}
          {loading && (
            <div className="message assistant">
              <div className="message-role">
                AI Assistant
              </div>

              <div className="message-content">
                Thinking...
              </div>
            </div>
          )}

          {/* Error Message and Retry */}
          {error && (
            <div
              className="error-message"
              role="alert"
            >
              <p>{error}</p>

              <button
                type="button"
                className="error-retry-button"
                onClick={retryMessage}
                disabled={loading}
              >
                Retry
              </button>
            </div>
          )}

        </section>

        {/* Input Area */}
        <form
          className="chat-input-area"
          onSubmit={handleSubmit}
        >
          <input
            type="text"
            placeholder="Ask anything..."
            value={question}
            onChange={handleQuestionChange}
            disabled={loading}
            aria-label="Type your question"
          />

          <button
            type="submit"
            disabled={!question.trim() || loading}
          >
            {loading ? 'Sending...' : 'Send'}
          </button>
        </form>

        {/* Footer */}
        <p className="footer-text">
          Agentic RAG · AI-powered knowledge assistant
        </p>

      </main>
    </div>
  )
}

export default App