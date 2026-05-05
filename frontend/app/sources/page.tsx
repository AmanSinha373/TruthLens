'use client'

export default function SourcesPage() {
  return (
    <div className="min-h-screen bg-white">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold mb-2">News Sources</h1>
        <p className="text-gray-600 mb-6">
          TruthLens ingests news from these carefully selected sources with transparent credibility baselines.
        </p>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* Source Cards Placeholder */}
          <div className="border border-gray-200 rounded p-6">
            <div className="h-6 bg-gray-200 rounded mb-3 w-3/4"></div>
            <div className="h-4 bg-gray-100 rounded mb-4 w-1/2"></div>
            <div className="space-y-2">
              <div className="h-3 bg-gray-100 rounded"></div>
              <div className="h-3 bg-gray-100 rounded w-5/6"></div>
            </div>
          </div>
          {/* Loading more... */}
        </div>

        <div className="mt-12 bg-blue-50 border border-blue-200 rounded p-6">
          <h2 className="text-xl font-bold mb-3">How We Evaluate Sources</h2>
          <ul className="space-y-3 text-gray-700">
            <li><strong>Credibility Baseline:</strong> Admin-configured baseline trust level</li>
            <li><strong>Track Record:</strong> Historical accuracy and corrections</li>
            <li><strong>Attribution:</strong> Source regularly attributes claims</li>
            <li><strong>Transparency:</strong> Corrections and updates clearly marked</li>
            <li><strong>Editorial Standards:</strong> Clear editorial guidelines</li>
          </ul>
        </div>

        <div className="mt-8 bg-yellow-50 border border-yellow-200 rounded p-6">
          <h3 className="font-bold mb-2">⚠️ Important Note</h3>
          <p className="text-gray-700">
            Credibility baselines are estimates, not absolute truth assessments. 
            No source is 100% reliable, and all journalism involves editorial choices. 
            We recommend reading directly from sources to form your own conclusions.
          </p>
        </div>
      </div>
    </div>
  )
}
