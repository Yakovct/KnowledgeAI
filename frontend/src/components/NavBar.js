"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"

export default function Navbar() {
  const pathname = usePathname()

  return (
    <div className="fixed top-4 left-1/2 -translate-x-1/2 z-50 flex justify-between items-center w-[calc(100%-2rem)] max-w-5xl pointer-events-none">
      {/* Left Side: Brand Box */}
      <div className="pointer-events-auto px-6 py-3 rounded-2xl bg-zinc-900/80 backdrop-blur-md border border-zinc-800/80 shadow-xl">
        <Link
          href="/"
          className="text-xl font-bold text-white tracking-tight hover:text-purple-400 transition-colors"
        >
          Knowledge.AI
        </Link>
      </div>

      {/* Right Side: Navigation Menu Box */}
      <nav className="pointer-events-auto flex items-center gap-8 px-6 py-3 rounded-2xl bg-zinc-900/80 backdrop-blur-md border border-zinc-800/80 shadow-xl">
        <Link
          href="/upload"
          className={`text-base font-semibold pb-0.5 border-b-2 transition-all ${
            pathname === "/upload"
              ? "text-purple-400 border-purple-500"
              : "text-zinc-400 border-transparent hover:text-white"
          }`}
        >
          Upload
        </Link>

        <Link
          href="/chat"
          className={`text-base font-semibold pb-0.5 border-b-2 transition-all ${
            pathname === "/chat"
              ? "text-purple-400 border-purple-500"
              : "text-zinc-400 border-transparent hover:text-white"
          }`}
        >
          Chat
        </Link>

        <Link
          href="/documents"
          className={`text-base font-semibold pb-0.5 border-b-2 transition-all ${
            pathname === "/documents"
              ? "text-purple-400 border-purple-500"
              : "text-zinc-400 border-transparent hover:text-white"
          }`}
        >
          Documents
        </Link>
      </nav>
    </div>
  )
}