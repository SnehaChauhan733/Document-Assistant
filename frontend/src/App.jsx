import { useState } from 'react';
import VideoPanel from './components/VideoPanel';
import ChatPanel from './components/ChatPanel';
import './index.css';

function App() {
    const [videoData, setVideoData] = useState(null);
    const [isProcessed, setIsProcessed] = useState(false);

    return (
        <div style={{ display: 'flex', height: '100vh', width: '100vw', overflow: 'hidden' }}>
            {/* Left Panel: Video & Controls (40%) */}
            <div style={{ width: '40%', minWidth: '350px', borderRight: '1px solid var(--border-color)', backgroundColor: 'var(--surface-color)' }}>
                <VideoPanel
                    setVideoData={setVideoData}
                    setIsProcessed={setIsProcessed}
                    videoData={videoData}
                    isProcessed={isProcessed}
                />
            </div>

            {/* Right Panel: Chat (60%) */}
            <div style={{ flex: 1, backgroundColor: 'var(--bg-color)', position: 'relative' }}>
                <ChatPanel
                    isProcessed={isProcessed}
                    videoData={videoData}
                />
            </div>
        </div>
    );
}

// Mobile responsive logic can be handled via CSS media queries or JS
// For this strict split, flex handles it well, but on mobile we might want stack.
// I'll add a media query style in index.css or inline logic if needed.

export default App;
