import { useState, useRef } from 'react'
import { sendMessageToAPI } from '../api/chatApi'

function useChat() {
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [lastQuestion, setLastQuestion] = useState('')

  // Identifies the currently active request
  const activeRequestId = useRef(0)

  const processMessage = async (question, addUserMessage = true) => {
    if (!question || loading) return

    // Give this request a unique ID
    const requestId = ++activeRequestId.current

    if (addUserMessage) {
      const userMessage = {
        role: 'user',
        content: question,
      }

      setMessages((previous) => [...previous, userMessage])
      setLastQuestion(question)
    }

    setError('')
    setLoading(true)

    try {
      const data = await sendMessageToAPI(question)

      // Ignore responses from an older chat
      if (requestId !== activeRequestId.current) return

      const assistantMessage = {
        role: 'assistant',
        content: data.answer || 'No answer was received.',
        source: data.source || 'none',
        sources: Array.isArray(data.sources) ? data.sources : [],
      }

      setMessages((previous) => [
        ...previous,
        assistantMessage,
      ])
    } catch (err) {
      console.error('Message sending failed:', err)

      // Ignore errors from an older chat
      if (requestId !== activeRequestId.current) return

      setError(
        err.message ||
        'Something went wrong while contacting the AI. Please try again.'
      )
    } finally {
      // Only the active request can change loading state
      if (requestId === activeRequestId.current) {
        setLoading(false)
      }
    }
  }

  const sendMessage = async (question) => {
    const trimmedQuestion = question?.trim()

    if (!trimmedQuestion || loading) return

    await processMessage(trimmedQuestion)
  }

  const retryMessage = async () => {
    if (!lastQuestion || loading) return

    await processMessage(lastQuestion, false)
  }

  const clearError = () => {
    setError('')
  }

  const clearChat = () => {
    // Invalidate any request belonging to the previous chat
    activeRequestId.current += 1

    setMessages([])
    setError('')
    setLastQuestion('')
    setLoading(false)
  }

  return {
    messages,
    loading,
    error,
    sendMessage,
    retryMessage,
    clearError,
    clearChat,
  }
}

export default useChat