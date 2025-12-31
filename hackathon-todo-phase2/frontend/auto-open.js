#!/usr/bin/env node

/**
 * Auto-open browser script for Next.js dev server
 * Starts Next.js and automatically opens the browser
 */

const { spawn, exec } = require('child_process');
const http = require('http');

const PORT = 3003;
const URL = `http://localhost:${PORT}`;
const MAX_RETRIES = 30; // Wait up to 30 seconds
const RETRY_INTERVAL = 1000; // Check every 1 second

console.log('🚀 Starting Next.js development server...\n');

// Start Next.js dev server
const nextProcess = spawn('npm', ['run', 'dev'], {
  stdio: 'inherit',
  shell: true,
  env: { ...process.env, FORCE_COLOR: '1' }
});

let browserOpened = false;
let retryCount = 0;

// Function to check if server is ready
function checkServer() {
  const req = http.get(URL, (res) => {
    if (res.statusCode === 200 && !browserOpened) {
      browserOpened = true;
      console.log(`\n✅ Server is ready!`);
      console.log(`🌐 Opening browser at ${URL}\n`);
      openBrowser();
    }
  });

  req.on('error', () => {
    retryCount++;
    if (retryCount < MAX_RETRIES) {
      setTimeout(checkServer, RETRY_INTERVAL);
    } else {
      console.log(`\n⚠️  Server didn't respond after ${MAX_RETRIES} seconds`);
      console.log(`📌 Please manually open: ${URL}\n`);
      openBrowser(); // Try to open anyway
    }
  });

  req.end();
}

// Function to open browser based on OS
function openBrowser() {
  const platform = process.platform;
  let command;

  if (platform === 'win32') {
    command = `start ${URL}`;
  } else if (platform === 'darwin') {
    command = `open ${URL}`;
  } else {
    command = `xdg-open ${URL}`;
  }

  exec(command, (error) => {
    if (error) {
      console.log(`\n❌ Failed to open browser automatically`);
      console.log(`📌 Please manually open: ${URL}\n`);
    }
  });
}

// Start checking after 2 seconds
setTimeout(() => {
  console.log(`\n🔍 Waiting for server to be ready...`);
  checkServer();
}, 2000);

// Handle process termination
process.on('SIGINT', () => {
  console.log('\n\n👋 Shutting down...');
  nextProcess.kill();
  process.exit(0);
});

process.on('SIGTERM', () => {
  nextProcess.kill();
  process.exit(0);
});
