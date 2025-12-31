import { NextResponse } from 'next/server'

export async function GET() {
  return NextResponse.json({
    status: 'healthy',
    message: 'Next.js API routes are working!',
    timestamp: new Date().toISOString(),
    port: process.env.PORT || 3001,
  })
}
