document.addEventListener('DOMContentLoaded', () => {
    const waveformSelect = document.getElementById('waveform');
    const frequencySlider = document.getElementById('frequency');
    const frequencyDisplay = document.getElementById('frequency-display');
    const playStopBtn = document.getElementById('play-stop-btn');

    let audioCtx;
    let oscillator;
    let gainNode;
    let isPlaying = false;

    function initAudio() {
        if (!audioCtx) {
            audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            oscillator = audioCtx.createOscillator();
            gainNode = audioCtx.createGain();

            oscillator.type = waveformSelect.value;
            oscillator.frequency.setValueAtTime(frequencySlider.value, audioCtx.currentTime);

            oscillator.connect(gainNode);
            gainNode.connect(audioCtx.destination);
            gainNode.gain.setValueAtTime(0, audioCtx.currentTime); // Start silent
            oscillator.start();
        }
    }

    playStopBtn.addEventListener('click', () => {
        initAudio();

        if (isPlaying) {
            gainNode.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + 0.1);
            playStopBtn.textContent = 'Play';
        } else {
            gainNode.gain.exponentialRampToValueAtTime(1, audioCtx.currentTime + 0.1);
            playStopBtn.textContent = 'Stop';
        }
        isPlaying = !isPlaying;
    });

    frequencySlider.addEventListener('input', () => {
        const newFrequency = frequencySlider.value;
        frequencyDisplay.textContent = `${newFrequency} Hz`;
        if (oscillator) {
            oscillator.frequency.setValueAtTime(newFrequency, audioCtx.currentTime);
        }
    });

    waveformSelect.addEventListener('change', () => {
        if (oscillator) {
            oscillator.type = waveformSelect.value;
        }
    });
});
