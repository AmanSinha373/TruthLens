'use client'

export default function MethodologyPage() {
  return (
    <div className="min-h-screen bg-white">
      <div className="max-w-4xl mx-auto px-4 py-12">
        <h1 className="text-3xl font-bold mb-6">Our Methodology</h1>

        <div className="prose max-w-none space-y-6">
          <section className="border-l-4 border-blue-600 pl-4">
            <h2 className="text-2xl font-bold mb-3">What This Is NOT</h2>
            <p className="text-gray-700 mb-3">
              TruthLens AI does NOT:
            </p>
            <ul className="list-disc list-inside text-gray-700 space-y-2">
              <li>Determine absolute truth</li>
              <li>Make definitive fact verdicts</li>
              <li>Replace professional fact-checking</li>
              <li>Make political judgments</li>
              <li>Target individuals or groups</li>
            </ul>
          </section>

          <section>
            <h2 className="text-2xl font-bold mb-3">What This Is</h2>
            <p className="text-gray-700 mb-3">
              TruthLens AI provides:
            </p>
            <ul className="list-disc list-inside text-gray-700 space-y-2">
              <li>Multi-source news comparison</li>
              <li>Evidence-backed summaries</li>
              <li>Transparent confidence scoring</li>
              <li>Framing and bias analysis</li>
              <li>AI-generated discussion perspectives</li>
            </ul>
          </section>

          <section>
            <h2 className="text-2xl font-bold mb-3">How Confidence Scoring Works</h2>
            <p className="text-gray-700 mb-3">
              Our confidence estimates are based on:
            </p>
            <ul className="list-disc list-inside text-gray-700 space-y-2">
              <li><strong>Source Credibility (25%):</strong> Publisher baseline assessment</li>
              <li><strong>Article Evidence (25%):</strong> Attribution, data, quotes present</li>
              <li><strong>Cross-Source Agreement (35%):</strong> Multiple sources confirming</li>
              <li><strong>Framing Risk (15%):</strong> Loaded language, one-sidedness</li>
            </ul>
          </section>

          <section>
            <h2 className="text-2xl font-bold mb-3">Data Sources</h2>
            <p className="text-gray-700">
              We ingest news from curated RSS feeds of established Indian news organizations.
              We respect robots.txt and do not bypass paywalls or authentication systems.
            </p>
          </section>

          <section className="bg-blue-50 p-4 rounded border border-blue-200">
            <h3 className="font-bold mb-2">✓ Our Commitment</h3>
            <p className="text-gray-700">
              We are committed to transparent analysis that shows our reasoning, 
              acknowledges uncertainty, and respects the complexity of news reporting.
            </p>
          </section>
        </div>
      </div>
    </div>
  )
}
