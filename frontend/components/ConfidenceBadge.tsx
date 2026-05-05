'use client'

import clsx from 'clsx'

interface ConfidenceBadgeProps {
  level?: string
  score?: number
}

export default function ConfidenceBadge({ level = 'Medium', score }: ConfidenceBadgeProps) {
  const colors = {
    'High': 'bg-green-100 text-green-800',
    'Medium': 'bg-yellow-100 text-yellow-800',
    'Low': 'bg-red-100 text-red-800',
  }
  
  return (
    <div className={clsx('px-3 py-1 rounded-full text-sm font-medium', colors[level as keyof typeof colors])}>
      {level} Confidence
      {score && ` (${(score * 100).toFixed(0)}%)`}
    </div>
  )
}
