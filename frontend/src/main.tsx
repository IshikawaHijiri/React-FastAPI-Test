import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'
import FetchTest from './Fetch_test.tsx'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
    <FetchTest />
  </StrictMode>,
)
