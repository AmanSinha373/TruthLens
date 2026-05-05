'use client'

'use client'

export default function HomePage() {
  return (
    <div className="min-h-screen bg-white">
      {/* Hero Section */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 text-white py-12">
        <div className="max-w-7xl mx-auto px-4">
          <h1 className="text-4xl font-bold mb-4">Multi-Source News Intelligence</h1>
          <p className="text-xl text-blue-100">
            Compare how different sources report the same event. Transparent confidence scoring backed by evidence.
          </p>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 py-12">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
          <div className="text-center">
            <div className="text-3xl font-bold text-blue-600 mb-2">📊</div>
            <h3 className="text-lg font-semibold mb-2">Evidence-Backed</h3>
            <p className="text-gray-600">Every claim is traced to sources and verified</p>
          </div>
          <div className="text-center">
            <div className="text-3xl font-bold text-blue-600 mb-2">🔄</div>
            <h3 className="text-lg font-semibold mb-2">Cross-Source</h3>
            <p className="text-gray-600">Compare headlines, tone, and emphasis</p>
          </div>
          <div className="text-center">
            <div className="text-3xl font-bold text-blue-600 mb-2">🎙️</div>
            <h3 className="text-lg font-semibold mb-2">AI Debate</h3>
            <p className="text-gray-600">Multi-perspective discussion in English & Hindi</p>
          </div>
        </div>

        {/* Latest Stories placeholder */}
        <div>
          <h2 className="text-2xl font-bold mb-6">Latest Stories</h2>
          <div className="space-y-4">
            <div className="p-4 border border-gray-200 rounded-lg bg-gray-50">
              <p className="text-gray-600">Loading latest stories...</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
