'use client'

import Link from 'next/link'
import ConfidenceBadge from './ConfidenceBadge'

interface StoryCardProps {
  id: string
  title: string
  summary: string
  sourceCount: number
  confidence: string
  confidenceScore?: number
  category?: string
  lastUpdated: string
}

export default function StoryCard({
  id,
  title,
  summary,
  sourceCount,
  confidence,
  confidenceScore,
  category,
  lastUpdated,
}: StoryCardProps) {
  return (
    <Link href={`/stories/${id}`}>
      <div className="p-4 border border-gray-200 rounded-lg hover:shadow-md transition-shadow">
        <div className="flex justify-between items-start mb-2">
          <h3 className="text-lg font-semibold text-gray-900 flex-1">{title}</h3>
          <ConfidenceBadge level={confidence} score={confidenceScore} />
        </div>
        
        <p className="text-gray-600 text-sm mb-3 line-clamp-2">{summary}</p>
        
        <div className="flex justify-between items-center">
          <div className="flex gap-4 text-sm text-gray-500">
            {category && <span>{category}</span>}
            <span>{sourceCount} sources</span>
          </div>
          <span className="text-xs text-gray-400">{lastUpdated}</span>
        </div>
      </div>
    </Link>
  )
}
