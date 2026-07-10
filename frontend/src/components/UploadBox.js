"use client"

import { useState } from "react"
import { uploadFile } from "@/services/api"

export default function UploadBox() {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [status, setStatus] = useState({ type: "", message: "" }) // Combined for better state tracking

  async function handleUpload() {
    if (!file) return

    setLoading(true)
    setStatus({ type: "", message: "" })

    const formData = new FormData()
    formData.append("file", file)

    try {
      const data = await uploadFile(formData)
      
      setStatus({
        type: "success",
        message: data.message || "File parsed and added to knowledge base!"
      })
      setFile(null) // Reset staging area so they know it's processed
    } catch (error) {
      setStatus({
        type: "error",
        message: error.message || "Upload failed. Please try again."
      })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div
      className="
        w-full
        max-w-xl
        rounded-3xl
        border border-purple-500/20
        bg-zinc-900
        shadow-[0_0_40px_rgba(168,85,247,0.08)]
        p-8
        flex flex-col
        gap-6
      "
    >
      {/* Dynamic Upload Area */}
      <label
        className={`
          border-2 border-dashed
          rounded-2xl
          p-10
          text-center
          cursor-pointer
          transition-all
          duration-300
          ${
            status.type === "success"
              ? "border-emerald-500/50 bg-emerald-500/5"
              : "border-zinc-700 hover:border-purple-500 hover:bg-purple-500/5"
          }
        `}
      >
        <input
          type="file"
          className="hidden"
          onChange={(e) => {
            if (e.target.files?.[0]) {
              setFile(e.target.files[0])
              setStatus({ type: "", message: "" }) // Clear previous messages when a new file drops
            }
          }}
        />

        <div className="flex flex-col items-center gap-3">
          <div 
            className={`text-5xl transition-transform duration-300 ${
              status.type === "success" ? "scale-110" : ""
            }`}
          >
            {status.type === "success" ? "✅" : file ? "📄" : "📁"}
          </div>

          <h2 className="text-xl font-semibold text-white">
            {status.type === "success" 
              ? "Upload Complete!" 
              : file 
                ? "Ready to upload" 
                : "Choose a file"}
          </h2>

          <p className="text-sm text-zinc-400">
            {status.type === "success"
              ? "Your document is ready for questioning."
              : "Drag & drop or click to upload PDF, TXT, or MD"}
          </p>
        </div>
      </label>

      {/* Selected Staged File Details */}
      {file && (
        <div
          className="
            flex
            items-center
            justify-between
            rounded-xl
            bg-zinc-800/60
            border border-zinc-700/60
            px-4 py-3
            text-sm
          "
        >
          <div className="flex items-center gap-2 overflow-hidden">
            <span className="text-zinc-400 shrink-0">Selected:</span>
            <span className="font-medium text-purple-400 truncate">
              {file.name}
            </span>
          </div>
          <span className="text-xs text-zinc-500 shrink-0 ml-2">
            {(file.size / 1024).toFixed(1)} KB
          </span>
        </div>
      )}

      {/* Action Button */}
      <button
        onClick={handleUpload}
        disabled={!file || loading}
        className="
          relative
          w-full
          bg-purple-600
          hover:bg-purple-500
          disabled:bg-zinc-800
          disabled:text-zinc-500
          text-white
          py-3
          rounded-xl
          font-semibold
          transition-all
          duration-300
          shadow-lg
          shadow-purple-500/10
          disabled:opacity-50
          disabled:cursor-not-allowed
          overflow-hidden
        "
      >
        {loading ? (
          <span className="flex items-center justify-center gap-2">
            {/* Simple Inline Tailwind Spinner */}
            <span className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
            Processing document...
          </span>
        ) : (
          "Upload Component Data"
        )}
      </button>

      {/* Dynamic Status Notification Banner */}
      {status.message && (
        <div
          className={`
            rounded-xl 
            p-3 
            text-center 
            text-sm 
            border
            transition-all
            ${
              status.type === "success"
                ? "bg-emerald-500/10 border-emerald-500/20 text-emerald-400"
                : "bg-rose-500/10 border-rose-500/20 text-rose-400"
            }
          `}
        >
          {status.message}
        </div>
      )}
    </div>
  )
}