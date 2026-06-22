import Link from "next/link";

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen flex flex-col">
      <nav className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16 items-center">
            <div className="flex items-center gap-8">
              <Link href="/" className="text-xl font-bold text-blue-600">
                Hiring Autopilot
              </Link>
              <div className="hidden sm:flex gap-6">
                <Link href="/" className="text-gray-600 hover:text-gray-900">
                  Dashboard
                </Link>
                <Link href="/#jobs" className="text-gray-600 hover:text-gray-900">
                  Jobs
                </Link>
                <Link href="/#candidates" className="text-gray-600 hover:text-gray-900">
                  Candidates
                </Link>
                <Link href="/pipeline" className="text-gray-600 hover:text-gray-900 font-semibold text-blue-600">
                  Multi-Agent Pipeline
                </Link>
              </div>
            </div>
          </div>
        </div>
      </nav>
      <main className="flex-1 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 w-full">
        {children}
      </main>
    </div>
  );
}
