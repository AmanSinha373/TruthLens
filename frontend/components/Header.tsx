'use client'

import Link from 'next/link'

export default function Header() {
  return (
    <header className="bg-white border-b border-gray-200">
      <div className="max-w-7xl mx-auto px-4 py-4">
        <div className="flex justify-between items-center">
          <Link href="/" className="flex items-center gap-2">
            <div className="w-8 h-8 bg-blue-600 rounded flex items-center justify-center">
              <span className="text-white font-bold">TL</span>
            </div>
            <span className="text-xl font-bold text-gray-900">TruthLens AI</span>
          </Link>
          
          <nav className="flex gap-6">
            <Link href="/" className="text-gray-700 hover:text-gray-900">
              Home
            </Link>
            <Link href="/stories" className="text-gray-700 hover:text-gray-900">
              Stories
            </Link>
            <Link href="/sources" className="text-gray-700 hover:text-gray-900">
              Sources
            </Link>
            <Link href="/methodology" className="text-gray-700 hover:text-gray-900">
              Methodology
            </Link>
            <Link href="/admin" className="text-gray-700 hover:text-gray-900">
              Admin
            </Link>
          </nav>
        </div>
      </div>
    </header>
  )
}
