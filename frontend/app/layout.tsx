import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'TruthLens AI',
  description: 'Multi-source news comparison with transparent confidence scoring',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className="bg-white">
        {children}
      </body>
    </html>
  )
}
