'use client'

import { useParams } from 'next/navigation'

export default function StoryDetail() {
  const params = useParams()
  const storyId = params?.id as string

  return (
    <div className="min-h-screen bg-white">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="bg-gray-50 p-8 rounded-lg">
          <h1 className="text-3xl font-bold mb-2">Story Detail</h1>
          <p className="text-gray-600">Story ID: {storyId}</p>
          
          <div className="mt-8 space-y-4">
            <section>
              <h2 className="text-xl font-bold mb-3">Summary</h2>
              <p className="text-gray-700">Loading summary...</p>
            </section>

            <section>
              <h2 className="text-xl font-bold mb-3">Sources</h2>
              <div className="space-y-2 text-gray-700">
                <p>Loading sources...</p>
              </div>
            </section>

            <section>
              <h2 className="text-xl font-bold mb-3">AI Debate</h2>
              <div className="bg-white border border-gray-200 rounded p-4 text-gray-700">
                <p>Loading debate...</p>
              </div>
            </section>
          </div>
        </div>
      </div>
    </div>
  )
}
