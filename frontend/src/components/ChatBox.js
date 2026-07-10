"use client"

import { useState, useEffect } from "react"

import {
  sendMessage,
  createConversation,
  getMessages,
} from "@/services/api"

export default function ChatBox() {
  const [query, setQuery] = useState("")
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [initializing, setInitializing] = useState(true)
  const [conversationId, setConversationId] = useState(null)

  useEffect(() => {
    async function restoreConversation() {
      const savedConversationId =
        localStorage.getItem("conversationId")

      if (!savedConversationId) {
        setInitializing(false)
        return
      }

      try {
        const history = await getMessages(
          savedConversationId
        )

        setConversationId(
          Number(savedConversationId)
        )

        setMessages(history)
      } catch (err) {
        console.error(err)

        localStorage.removeItem(
          "conversationId"
        )
      } finally {
        setInitializing(false)
      }
    }

    restoreConversation()
  }, [])

  async function handleClearChat() {
    if (!confirm("Start a new conversation?")) return

    try {
      const conversation =
        await createConversation()

      const currentConversationId =
        conversation.id

      setConversationId(
        currentConversationId
      )

      localStorage.setItem(
        "conversationId",
        currentConversationId
      )

      setMessages([])
      setQuery("")
    } catch (err) {
      console.error(err)
    }
  }

  async function handleSend() {
    if (!query.trim()) return

    const currentQuery = query

    setMessages(prev => [
      ...prev,
      {
        role: "user",
        content: currentQuery,
      },
    ])

    setQuery("")
    setLoading(true)

    try {
      let currentConversationId =
        conversationId

      if (!currentConversationId) {
        const conversation =
          await createConversation()

        currentConversationId =
          conversation.id

        setConversationId(
          currentConversationId
        )

        localStorage.setItem(
          "conversationId",
          currentConversationId
        )
      }

      const data = await sendMessage(
        currentConversationId,
        currentQuery
      )

      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources || [],
        },
      ])
    } catch (err) {
      console.error(err)

      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          content: "Something went wrong.",
          sources: [],
        },
      ])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div
      className="
        w-full
        max-w-4xl
        mx-auto
        h-[600px]
        flex
        flex-col
        gap-4
      "
    >
      <div
        className="
          flex-1
          min-h-0
          rounded-3xl
          bg-zinc-900
          border border-purple-500/20
          shadow-[0_0_40px_rgba(168,85,247,0.08)]
          p-6
          overflow-y-auto
        "
      >
        {initializing ? (
          <div className="h-full flex items-center justify-center">
            <div className="text-zinc-400 text-lg">
              Loading conversation...
            </div>
          </div>
        ) : !loading && messages.length === 0 ? (
          <div className="h-full flex items-center justify-center">
            <div className="text-center">
              <h2 className="text-2xl text-white font-semibold mb-2">
                Ask questions about your documents
              </h2>

              <p className="text-zinc-400">
                Upload files and ask anything from your knowledge base
              </p>
            </div>
          </div>
        ) : (
          <div className="flex flex-col gap-4">
            {messages.map((message, index) => (
              <div
                key={index}
                className={`flex ${
                  message.role === "user"
                    ? "justify-end"
                    : "justify-start"
                }`}
              >
                <div
                  className={`
                    max-w-[75%]
                    rounded-2xl
                    px-5
                    py-4
                    whitespace-pre-wrap
                    ${
                      message.role === "user"
                        ? "bg-violet-700 text-white"
                        : "bg-zinc-800 border border-zinc-700 text-zinc-200"
                    }
                  `}
                >
                  {message.content}

                  {message.role === "assistant" &&
                    message.sources &&
                    message.sources.length > 0 && (
                      <div className="mt-4 pt-3 border-t border-zinc-700 flex flex-wrap gap-2">
                        {message.sources.map((source, i) => (
                          <div
                            key={i}
                            className="text-xs rounded-lg bg-zinc-900 border border-zinc-700 px-3 py-1 text-zinc-400"
                          >
                            📄 {source.source} • p. {source.page}
                          </div>
                        ))}
                      </div>
                    )}
                </div>
              </div>
            ))}

            {loading && (
              <div className="flex justify-start">
                <div className="rounded-2xl bg-zinc-800 border border-zinc-700 px-5 py-4 text-zinc-400">
                  Thinking...
                </div>
              </div>
            )}
          </div>
        )}
      </div>

      <div className="flex gap-3 h-12 shrink-0">
        <input
          type="text"
          value={query}
          disabled={loading || initializing}
          onChange={(e) =>
            setQuery(e.target.value)
          }
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              handleSend()
            }
          }}
          placeholder="Ask a question..."
          className="
            flex-1
            rounded-xl
            bg-zinc-900
            border border-zinc-700
            px-4
            text-white
            outline-none
            focus:border-violet-500
            disabled:opacity-50
          "
        />

        <button
          onClick={handleClearChat}
          disabled={loading || initializing}
          className="
            px-5
            rounded-xl
            bg-zinc-800
            hover:bg-zinc-700
            disabled:opacity-50
            text-zinc-300
            transition
          "
        >
          New Chat
        </button>

        <button
          onClick={handleSend}
          disabled={
            loading || initializing
          }
          className="
            px-6
            rounded-xl
            bg-violet-700
            hover:bg-violet-600
            disabled:opacity-50
            text-white
            font-medium
            transition
          "
        >
          Ask
        </button>
      </div>
    </div>
  )
}