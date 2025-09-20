import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
    const [imageFile, setImageFile] = useState(null);
    const [audioBlob, setAudioBlob] = useState(null);
    const [isRecording, setIsRecording] = useState(false);
    const [mediaRecorder, setMediaRecorder] = useState(null);
    const [isLoading, setIsLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState('');

    const handleImageChange = (event) => {
        setImageFile(event.target.files[0]);
    };

    const toggleRecording = () => {
        if (!isRecording) {
            navigator.mediaDevices.getUserMedia({ audio: true })
                .then(stream => {
                    const recorder = new MediaRecorder(stream);
                    setMediaRecorder(recorder);
                    recorder.start();
                    setIsRecording(true);

                    const audioChunks = [];
                    recorder.ondataavailable = event => {
                        audioChunks.push(event.data);
                    };

                    recorder.onstop = () => {
                        const audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
                        setAudioBlob(audioBlob);
                    };
                }).catch(err => {
                    console.error("Error accessing microphone:", err);
                    setError("Could not access microphone. Please check permissions.");
                });
        } else {
            mediaRecorder.stop();
            setIsRecording(false);
        }
    };
    
    const handleSubmit = async () => {
        if (!imageFile || !audioBlob) {
            alert("Please upload an image and record your voice first.");
            return;
        }
        setIsLoading(true);
        setResult(null);
        setError('');

        const formData = new FormData();
        formData.append('image', imageFile);
        formData.append('audio', audioBlob, 'recording.wav');

        try {
            const response = await axios.post("http://localhost:8000/create-video", formData);
            setResult(response.data);
        } catch (error) {
            console.error("Error uploading files:", error);
            setError("An error occurred while generating the video. Check the console.");
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="App">
            <header className="App-header">
                <h1>Artisan's Muse ✨</h1>
                <p>Transform your voice and a picture into a marketing video.</p>
                
                {error && <p className="error-message">{error}</p>}

                <div className="card">
                    <h3>1. Upload Your Product Picture</h3>
                    <input type="file" accept="image/*" onChange={handleImageChange} />
                </div>

                <div className="card">
                    <h3>2. Describe Your Product Out Loud</h3>
                    <button onClick={toggleRecording} className={`record-button ${isRecording ? 'recording' : ''}`}>
                        {isRecording ? 'Stop Recording' : 'Start Recording'}
                    </button>
                    {audioBlob && <p className="success-message">✅ Audio recorded!</p>}
                </div>
                
                <button 
                    className="generate-button" 
                    onClick={handleSubmit} 
                    disabled={isLoading || !imageFile || !audioBlob}
                >
                    {isLoading ? 'Generating...' : 'Generate Video'}
                </button>

                {isLoading && <div className="loader"></div>}

                {result && (
                    <div className="result-card">
                        <h3>Generation Complete!</h3>
                        <p><strong>Status:</strong> {result.status}</p>
                        <p>(The final video will appear here)</p>
                    </div>
                )}
            </header>
        </div>
    );
}

export default App;