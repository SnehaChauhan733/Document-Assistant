import { useState } from 'react';
import client from '../api/client';
import { Play, Loader2, CheckCircle2 } from 'lucide-react';

function VideoPanel({ setVideoData, setIsProcessed, videoData, isProcessed }) {
    const [url, setUrl] = useState('');
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const extractVideoId = (link) => {
        const regExp = /^.*(youtu.be\/|v\/|u\/\w\/|embed\/|watch\?v=|&v=)([^#&?]*).*/;
        const match = link.match(regExp);
        return (match && match[2].length === 11) ? match[2] : null;
    };

    const handleProcess = async () => {
        if (!url) return;
        setError(null);
        setLoading(true);

        // Optimistic update for video player if ID is valid
        const videoId = extractVideoId(url);
        if (videoId) {
            // We can temporarily show video, but processing is key
        } else {
            setError("Invalid YouTube URL");
            setLoading(false);
            return;
        }

        try {
            const response = await client.post('/process', { url });
            setVideoData({ ...response.data, videoId });
            setIsProcessed(true);
        } catch (err) {
            console.error(err);
            setError(err.response?.data?.detail || "Failed to process video");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{ display: 'flex', flexDirection: 'column', height: '100%', padding: '24px', overflowY: 'auto' }}>
            <h1 style={{ fontSize: '1.5rem', fontWeight: '600', marginBottom: '20px', display: 'flex', alignItems: 'center', gap: '10px' }}>
                <Play fill="var(--primary-color)" stroke="none" /> YouTube Video Q&A Assistant
            </h1>

            {/* Video Player */}
            <div style={{
                position: 'relative',
                paddingBottom: '56.25%',
                backgroundColor: '#000',
                borderRadius: 'var(--radius)',
                overflow: 'hidden',
                marginBottom: '24px',
                boxShadow: 'var(--shadow-md)'
            }}>
                {videoData?.videoId ? (
                    <iframe
                        src={`https://www.youtube.com/embed/${videoData.videoId}`}
                        style={{ position: 'absolute', top: 0, left: 0, width: '100%', height: '100%', border: 0 }}
                        allowFullScreen
                    />
                ) : (
                    <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#666' }}>
                        <span style={{ fontSize: '0.9rem' }}>Enter URL to load video</span>
                    </div>
                )}
            </div>

            {/* Info & Status */}
            {videoData && (
                <div style={{ marginBottom: '24px' }}>
                    <h2 style={{ fontSize: '1.25rem', fontWeight: '600', marginBottom: '8px' }}>{videoData.video_title}</h2>
                    {isProcessed && (
                        <div style={{ display: 'inline-flex', alignItems: 'center', gap: '6px', padding: '6px 12px', background: '#dcfce7', color: '#166534', borderRadius: '20px', fontSize: '0.85rem', fontWeight: '500' }}>
                            <CheckCircle2 size={16} /> Processed successfully
                        </div>
                    )}
                </div>
            )}

            {/* Controls */}
            <div style={{ marginTop: 'auto', paddingTop: '20px', borderTop: '1px solid var(--border-color)' }}>
                <p style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', marginBottom: '8px' }}>Paste YouTube Link:</p>
                <div style={{ display: 'flex', gap: '10px' }}>
                    <input
                        type="text"
                        value={url}
                        onChange={(e) => setUrl(e.target.value)}
                        placeholder="https://youtube.com/watch?v=..."
                        style={{
                            flex: 1,
                            padding: '12px 16px',
                            borderRadius: 'var(--radius)',
                            border: '1px solid var(--border-color)',
                            outline: 'none',
                            fontSize: '0.95rem'
                        }}
                    />
                    <button
                        onClick={handleProcess}
                        disabled={loading || !url}
                        style={{
                            backgroundColor: 'var(--primary-color)',
                            color: 'white',
                            border: 'none',
                            borderRadius: 'var(--radius)',
                            padding: '0 20px',
                            fontWeight: '600',
                            opacity: loading ? 0.7 : 1,
                            display: 'flex',
                            alignItems: 'center',
                            gap: '8px'
                        }}
                    >
                        {loading ? <Loader2 className="animate-spin" size={20} /> : 'Process'}
                    </button>
                </div>
                {error && <p style={{ color: 'var(--error-color)', fontSize: '0.9rem', marginTop: '10px' }}>{error}</p>}
            </div>
        </div>
    );
}

export default VideoPanel;
