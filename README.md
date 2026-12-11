# ElevenLabs Voice Design & Speech-to-Speech Conversion

This project uses the **ElevenLabs API** to generate a custom AI voice and convert existing speech audio to match that voice.

The script performs three main steps:

1. **Voice Design:** Generates a voice preview based on a text description.
2. **Voice Creation:** Creates a permanent ElevenLabs voice using the generated preview.
3. **Speech-to-Speech:** Converts an existing audio recording to the newly designed voice.


## Installation dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## API Key Configuration

This project requires an ElevenLabs API key to access its voice generation and conversion endpoints.

### Create a `.env` file and add your API key

In the root directory of the project, create a file named `.env` and add your API key.

```env
ELEVENLABS_API_KEY=your_elevenlabs_api_key
```


## Input Audio (for speech-to speech)

Before running the script, place your source audio file inside the `assets/` directory.

The input file must be named:

```text
assets/speech.mp3
```

This is the original speech recording that will be converted to the generated voice.

## Running the Script

Once the dependencies are installed, your API key is configured, and the input audio is in place, run:

```bash
python main.py
```

The script will automatically:

1. Generate a custom voice preview using the provided voice description.
2. Save the preview as `assets/voice_preview.mp3`.
3. Create a permanent ElevenLabs voice.
4. Print the generated Voice ID in the terminal.
5. Convert `assets/speech.mp3` to the newly created voice.
6. Save the converted recording as `assets/converted_speech.mp3`.

## Output Files

After successful execution, the `assets/` directory will contain:

| File | Description |
|---|---|
| `speech.mp3` | Original input recording |
| `voice_preview.mp3` | Preview of the AI-generated voice |
| `converted_speech.mp3` | Final speech converted to the generated voice |