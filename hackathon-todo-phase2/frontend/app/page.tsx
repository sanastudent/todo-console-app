export default function Home() {
  return (
    <html>
      <head>
        <title>Todo App - Organize Your Tasks</title>
        <style>{`
          * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
          }
          body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
          }
          .container {
            background: #f8f9fa;
            padding: 60px 50px;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            text-align: center;
            max-width: 650px;
            width: 100%;
          }
          .logo {
            font-size: 72px;
            margin-bottom: 20px;
            animation: float 3s ease-in-out infinite;
          }
          @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
          }
          h1 {
            font-size: 42px;
            margin-bottom: 15px;
            color: #1a202c;
            font-weight: 700;
          }
          .subtitle {
            font-size: 20px;
            color: #4a5568;
            margin-bottom: 40px;
            line-height: 1.6;
          }
          .welcome-text {
            background: white;
            padding: 25px;
            border-radius: 12px;
            margin-bottom: 35px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
          }
          .welcome-text h2 {
            font-size: 24px;
            color: #2d3748;
            margin-bottom: 12px;
            font-weight: 600;
          }
          .welcome-text p {
            font-size: 16px;
            color: #718096;
            line-height: 1.6;
          }
          .buttons {
            display: flex;
            flex-direction: column;
            gap: 15px;
            margin-bottom: 25px;
          }
          .btn {
            padding: 16px 32px;
            font-size: 18px;
            font-weight: 600;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            text-decoration: none;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
          }
          .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.15);
          }
          .btn-dashboard {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
          }
          .btn-dashboard:hover {
            background: linear-gradient(135deg, #5568d3 0%, #653a8b 100%);
          }
          .btn-signin {
            background: #4299e1;
            color: white;
          }
          .btn-signin:hover {
            background: #3182ce;
          }
          .btn-register {
            background: #48bb78;
            color: white;
          }
          .btn-register:hover {
            background: #38a169;
          }
          .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-top: 30px;
          }
          .feature {
            background: white;
            padding: 20px 15px;
            border-radius: 10px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.05);
          }
          .feature-icon {
            font-size: 32px;
            margin-bottom: 8px;
          }
          .feature-text {
            font-size: 14px;
            color: #4a5568;
            font-weight: 500;
          }
          .footer {
            margin-top: 25px;
            padding-top: 20px;
            border-top: 2px solid #e2e8f0;
            color: #718096;
            font-size: 14px;
          }
        `}</style>
      </head>
      <body>
        <div className="container">
          <div className="logo">📋</div>
          <h1>Todo App</h1>
          <p className="subtitle">Organize your tasks, boost your productivity</p>

          <div className="welcome-text">
            <h2>Welcome!</h2>
            <p>Manage your daily tasks efficiently with our simple and powerful todo application. Create, organize, and track your tasks all in one place.</p>
          </div>

          <div className="buttons">
            <a href="/dashboard" className="btn btn-dashboard">
              <span>🚀</span>
              <span>Go to Dashboard</span>
            </a>
            <a href="/login" className="btn btn-signin">
              <span>🔐</span>
              <span>Sign In</span>
            </a>
            <a href="/register" className="btn btn-register">
              <span>✨</span>
              <span>Create Account</span>
            </a>
          </div>

          <div className="features">
            <div className="feature">
              <div className="feature-icon">✅</div>
              <div className="feature-text">Create Tasks</div>
            </div>
            <div className="feature">
              <div className="feature-icon">👁️</div>
              <div className="feature-text">View Tasks</div>
            </div>
            <div className="feature">
              <div className="feature-icon">✏️</div>
              <div className="feature-text">Edit Tasks</div>
            </div>
            <div className="feature">
              <div className="feature-icon">🗑️</div>
              <div className="feature-text">Delete Tasks</div>
            </div>
          </div>

          <div className="footer">
            <p>Simple. Fast. Efficient.</p>
          </div>
        </div>
      </body>
    </html>
  )
}
