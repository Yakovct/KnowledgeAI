import Navbar from "@/components/NavBar"
import UploadBox from "@/components/UploadBox"

export default function UploadPage() {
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
      {/* Global Navbar */}
      <Navbar />

      {/* Purple Background Glow */}
      <div
        className="
          absolute
          w-[500px]
          h-[500px]
          rounded-full
          bg-purple-600/10
          blur-[120px]
        "
      />

      {/* Core Page Content */}
      <div className="relative z-10 flex flex-col items-center mt-20">
        <h1
          className="
            text-4xl
            md:text-5xl
            font-bold
            text-white
            tracking-tight
            mb-8
          "
        >
          Upload Documents 
        </h1>

        <UploadBox />
      </div>
    </main>
  )
}