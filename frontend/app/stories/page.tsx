'use client'

export default function StoriesPage() {
  return (
    <div className="min-h-screen bg-white">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold mb-6">All Stories</h1>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
          <div className="border border-gray-200 rounded p-3">
            <label className="text-sm font-semibold">Category</label>
            <select className="w-full mt-2 p-2 border border-gray-200 rounded">
              <option>All Categories</option>
              <option>Politics</option>
              <option>Business</option>
              <option>Technology</option>
              <option>Sports</option>
            </select>
          </div>
          
          <div className="border border-gray-200 rounded p-3">
            <label className="text-sm font-semibold">Confidence</label>
            <select className="w-full mt-2 p-2 border border-gray-200 rounded">
              <option>All Levels</option>
              <option>High (78%+)</option>
              <option>Medium (50-77%)</option>
              <option>Low (&lt;50%)</option>
            </select>
          </div>

          <div className="border border-gray-200 rounded p-3">
            <label className="text-sm font-semibold">Sort By</label>
            <select className="w-full mt-2 p-2 border border-gray-200 rounded">
              <option>Most Recent</option>
              <option>Most Sources</option>
              <option>Highest Confidence</option>
            </select>
          </div>

          <div className="border border-gray-200 rounded p-3">
            <label className="text-sm font-semibold">Search</label>
            <input type="text" placeholder="Search stories..." className="w-full mt-2 p-2 border border-gray-200 rounded" />
          </div>
        </div>

        <div className="space-y-4">
          <div className="p-4 border border-gray-200 rounded bg-gray-50">
            <p className="text-gray-600">Loading stories...</p>
          </div>
        </div>
      </div>
    </div>
  )
}
