'use client'

export default function AdminPage() {
  return (
    <div className="min-h-screen bg-white">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold mb-6">Admin Dashboard</h1>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
          <div className="bg-blue-50 p-4 rounded border border-blue-200">
            <h3 className="font-semibold text-gray-900 mb-2">Total Stories</h3>
            <p className="text-2xl font-bold text-blue-600">-</p>
          </div>
          <div className="bg-green-50 p-4 rounded border border-green-200">
            <h3 className="font-semibold text-gray-900 mb-2">Total Articles</h3>
            <p className="text-2xl font-bold text-green-600">-</p>
          </div>
          <div className="bg-yellow-50 p-4 rounded border border-yellow-200">
            <h3 className="font-semibold text-gray-900 mb-2">Active Sources</h3>
            <p className="text-2xl font-bold text-yellow-600">-</p>
          </div>
          <div className="bg-purple-50 p-4 rounded border border-purple-200">
            <h3 className="font-semibold text-gray-900 mb-2">Pending Review</h3>
            <p className="text-2xl font-bold text-purple-600">-</p>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <section>
            <h2 className="text-xl font-bold mb-4">Sources Management</h2>
            <div className="bg-gray-50 p-4 rounded border border-gray-200">
              <p className="text-gray-600">Loading sources...</p>
            </div>
          </section>

          <section>
            <h2 className="text-xl font-bold mb-4">Recent Jobs</h2>
            <div className="bg-gray-50 p-4 rounded border border-gray-200">
              <p className="text-gray-600">Loading jobs...</p>
            </div>
          </section>
        </div>
      </div>
    </div>
  )
}
