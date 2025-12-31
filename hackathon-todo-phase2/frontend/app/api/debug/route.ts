import { NextResponse } from 'next/server'

export async function GET() {
  return NextResponse.json({
    status: 'server-running',
    timestamp: new Date().toISOString(),
    port: 3001,
    message: 'If you see this, Next.js API routes work!',
    environment: process.env.NODE_ENV,
    urls: {
      home: 'http://localhost:3001/',
      health: 'http://localhost:3001/api/health',
      debug: 'http://localhost:3001/api/debug',
    }
  }, {
    headers: {
      'Cache-Control': 'no-store',
    }
  })
}
