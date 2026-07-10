const API_URL =
  process.env.NEXT_PUBLIC_API_URL

// -------------------------
// Upload File
// -------------------------

export async function uploadFile(
  formData
) {
  const response = await fetch(
    `${API_URL}/upload`,
    {
      method: "POST",
      body: formData
    }
  )

  if (!response.ok) {
    throw new Error(
      "Upload failed"
    )
  }

  return response.json()
}

// -------------------------
// Chat Query
// -------------------------

export async function createConversation() {
  const response = await fetch(
    `${API_URL}/conversations/`,
    {
      method: "POST",
    }
  )

  if (!response.ok) {
    throw new Error("Failed to create conversation")
  }

  return response.json()
}

export async function sendMessage(
  conversationId,
  query
) {
  const response = await fetch(
    `${API_URL}/chat`,
    {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        conversation_id: conversationId,
        query,
      }),
    }
  )

  if (!response.ok) {
    throw new Error("Chat request failed")
  }

  return response.json()
}
export async function getMessages(conversationId) {
  const response = await fetch(
    `${API_URL}/messages/${conversationId}`
  )

  if (!response.ok) {
    throw new Error("Failed to load messages")
  }

  return response.json()
}

export async function getConversations() {
  const response = await fetch(
    `${API_URL}/conversations/`
  )

  if (!response.ok) {
    throw new Error("Failed to load conversations")
  }

  return response.json()
}
export async function getDocuments() {
  const response = await fetch(
    `${API_URL}/documents/`
  )

  if (!response.ok) {
    throw new Error("Failed to load documents")
  }

  return response.json()
}

export async function deleteDocument(documentId) {
  const response = await fetch(
    `${API_URL}/documents/${documentId}`,
    {
      method: "DELETE",
    }
  )

  if (!response.ok) {
    throw new Error("Failed to delete document")
  }

  return response.json()
}