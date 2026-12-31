const API_URL = (
  import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
).replace(/\/+$/, '')

function getReadableError(errorData, status) {
  const detail = errorData?.detail

  if (Array.isArray(detail)) {
    return detail
      .map((item) => {
        if (typeof item === 'string') return item
        return item?.msg || 'Invalid input.'
      })
      .join('. ')
  }

  if (typeof detail === 'string') {
    return detail
  }

  if (typeof errorData?.message === 'string') {
    return errorData.message
  }

  return `Server error (${status})`
}

export async function sendMessageToAPI(question) {
  try {
    const response = await fetch(`${API_URL}/api/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        question: question.trim(),
      }),
    })

    if (!response.ok) {
      let errorMessage = `Server error (${response.status})`

      try {
        const errorData = await response.json()
        errorMessage = getReadableError(errorData, response.status)
      } catch {
        // Keep the default error message
      }

      throw new Error(errorMessage)
    }

    const data = await response.json()

    if (!data || typeof data.answer !== 'string') {
      throw new Error('Invalid response received from the backend.')
    }

    return {
      answer: data.answer,
      source: data.source || 'none',
      sources: Array.isArray(data.sources) ? data.sources : [],
    }
  } catch (error) {
    console.error('Chat API Error:', error)

    if (error instanceof TypeError) {
      throw new Error(
        'Unable to connect to the backend. Please check whether the FastAPI server is running.'
      )
    }

    throw error
  }
}