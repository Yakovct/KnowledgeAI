import Link from "next/link"
import Navbar from "@/components/NavBar"

export default function Home() {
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
        justify-center 
        p-6 
        overflow-hidden
      "
    >
      {/* Shared Global Split Island Navbar */}
      <Navbar />

      {/* Ambient Radial Background Glow */}
      <div
        className="
          absolute
          w-[500px]
          h-[500px]
          rounded-full
          bg-purple-600/10
          blur-[120px]
          top-1/2
          left-1/2
          -translate-x-1/2
          -translate-y-1/2
          pointer-events-none
        "
      />

      {/* Subtle UI Grid Overlay */}
      <div 
        className="
          absolute 
          inset-0 
          bg-[linear-gradient(to_right,#ffffff03_1px,transparent_1px),linear-gradient(to_bottom,#ffffff03_1px,transparent_1px)] 
          bg-[size:32px_32px]
          pointer-events-none
        " 
      />

      {/* Main Content Container - Added mt-20 to balance the layout below the navbar */}
      <div className="relative z-10 text-center max-w-2xl flex flex-col items-center gap-8 mt-20">
        {/* Header Section */}
        <div className="flex flex-col gap-3">
          <h1 
            className="
              text-5xl 
              md:text-6xl 
              font-bold 
              tracking-tight 
              text-transparent 
              bg-clip-text 
              bg-gradient-to-r 
              from-white 
              via-zinc-200 
              to-purple-400
            "
          >
            Knowledge AI Assistant
          </h1>
          <p className="text-zinc-400 text-lg md:text-xl max-w-md mx-auto">
            Upload your documents and immediately tap into your custom AI knowledge base.
          </p>
        </div>

        {/* Navigation Grid */}
        <div className="flex flex-col sm:flex-row gap-4 w-full justify-center mt-4">
          
          {/* Upload Card Link */}
          <Link
            href="/upload"
            className="
              group
              relative
              w-full
              sm:w-48
              p-5
              rounded-2xl
              bg-zinc-900/50
              border
              border-zinc-800
              hover:border-blue-500/30
              transition-all
              duration-300
              flex
              flex-col
              items-center
              gap-2
              shadow-[0_4px_20px_rgba(0,0,0,0.3)]
            "
          >
            
            <span className="text-white font-medium group-hover:text-blue-400 transition-colors">
              Upload Files
            </span>
            <span className="text-xs text-zinc-500 text-center">
              Train your assistant
            </span>
          </Link>

          {/* Chat Card Link */}
          <Link
            href="/chat"
            className="
              group
              relative
              w-full
              sm:w-48
              p-5
              rounded-2xl
              bg-zinc-900/50
              border
              border-zinc-800
              hover:border-purple-500/30
              transition-all
              duration-300
              flex
              flex-col
              items-center
              gap-2
              shadow-[0_4px_20px_rgba(0,0,0,0.3)]
            "
          >
            
            <span className="text-white font-medium group-hover:text-purple-400 transition-colors">
              Start Chatting
            </span>
            <span className="text-xs text-zinc-500 text-center">
              Ask your questions
            </span>
          </Link>

        </div>
      </div>
    </main>
  )
}