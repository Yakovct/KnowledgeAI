"use client"

import { useEffect, useState } from "react"

import Navbar from "@/components/NavBar"

import {
  getDocuments,
  deleteDocument,
} from "@/services/api"

export default function DocumentsPage() {
  const [documents, setDocuments] = useState([])
  const [loading, setLoading] = useState(true)

  async function loadDocuments() {
    try {
      const data = await getDocuments()
      setDocuments(data)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadDocuments()
  }, [])

  async function handleDelete(id) {
    if (!confirm("Delete this document?")) return

    try {
      await deleteDocument(id)
      await loadDocuments()
    } catch (err) {
      console.error(err)
      alert("Failed to delete document.")
    }
  }

  return (
    <main
      className="
        relative
        min-h-screen
        bg-gradient-to-b
        from-black
        to-zinc-950
        flex
        flex-col
        items-center
        p-8
      "
    >
      <Navbar />

      <div
        className="
          relative
          z-10
          w-full
          max-w-5xl
          mt-24
        "
      >
        <h1 className="text-5xl font-bold text-white mb-8">
          Documents
        </h1>

        {loading ? (
          <div className="text-zinc-400">
            Loading documents...
          </div>
        ) : documents.length === 0 ? (
          <div
            className="
              rounded-2xl
              border
              border-zinc-800
              bg-zinc-900
              p-8
              text-center
              text-zinc-400
            "
          >
            No documents uploaded yet.
          </div>
        ) : (
          <div className="flex flex-col gap-4">
            {documents.map((doc) => (
              <div
                key={doc.id}
                className="
                  rounded-2xl
                  border
                  border-zinc-800
                  bg-zinc-900
                  p-6
                  flex
                  items-center
                  justify-between
                "
              >
                <div>
                  <h2 className="text-lg font-semibold text-white">
                    📄 {doc.filename}
                  </h2>

                  <p className="text-sm text-zinc-400 mt-2">
                    Status: {doc.status}
                  </p>

                  <p className="text-sm text-zinc-500">
                    Uploaded:{" "}
                    {new Date(
                      doc.uploaded_at
                    ).toLocaleString()}
                  </p>
                </div>

                <button
                  onClick={() =>
                    handleDelete(doc.id)
                  }
                  className="
                    rounded-xl
                    bg-red-600
                    hover:bg-red-500
                    px-5
                    py-2
                    text-white
                    transition
                  "
                >
                  Delete
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </main>
  )
}