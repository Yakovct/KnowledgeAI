import Navbar from "@/components/NavBar"
import ChatBox from "@/components/ChatBox"

export default function ChatPage() {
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
        p-8
        overflow-hidden
      "
    >
      {/* Global Separate-Island Navbar Component */}
      <Navbar />

      {/* Purple Glow */}
      <div
        className="
          absolute
          w-[600px]
          h-[600px]
          rounded-full
          bg-purple-600/10
          blur-[150px]
        "
      />

      {/* Main Layout Area - Added mt-24 to push content below the floating navbar */}
      <div className="relative z-10 w-full max-w-5xl flex flex-col items-center gap-6 mt-24">
        <h1
          className="
            text-5xl
            font-bold
            text-white
            tracking-tight
          "
        >
          Chat
        </h1>

        <ChatBox />
      </div>
    </main>
  )
}