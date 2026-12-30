# The voice: Kokoro

The narration is made by **Kokoro**, a small open text-to-speech model (82 million parameters), through the Python package **kokoro-onnx**. It runs on the computer's own processor. No graphics card, account, API key or internet is needed after the first download. It is not a plugin.

## Set up
`bash $SK/scripts/setup.sh` does all of this once:
1. makes a Python environment in `~/.cache/paper-video-venv`
2. `pip install kokoro-onnx soundfile numpy` (plus `cairocffi`, `pillow`, `num2words` for the pictures and the text)
3. downloads two files (about 355 MB together) from the project's GitHub releases, `github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/`:
   - `kokoro-v1.0.onnx`: the model, full size. Don't use the smaller 8-bit file (`int8`): it adds a slight hiss
   - `voices-v1.0.bin`: all the voices
4. records a test clip to listen to

The files are kept in `~/.cache/paper-video-voice`. Set `VOICE_DIR` to use a folder that already has them.

## What it does for a video
`scripts/tts.py` makes one sound file per narration line, `aud/<scene>_<line>.wav`, and writes every length to `dur.json`. The pictures take their timing from those lengths, so sound and picture stay together. It is, in short:

```python
from kokoro_onnx import Kokoro
import soundfile as sf
k = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin')
audio, rate = k.create('Hello.', voice='af_heart', speed=1.05, lang='en-us')   # rate is 24000
sf.write('line.wav', audio, rate)
```

- **Voice:** `af_heart` (American English, female), speed 1.05. Set `VOICE=...` for another, for example `am_michael` or `bf_emma`. Use one voice for the whole video. `bm_fable` and `am_puck` rush, so `SPEED` in `tts.py` slows them down.
- **Time:** very roughly half as long as the speech itself on two processor cores, up to as long as the speech when the computer is busy.
- **Loudness:** `mux.py` brings the joined sound to -16 LUFS, a normal level for online video, and compresses it once at 160 kbit/s. Every further compression adds noise, so make web copies with `-c:a copy`.

## Pronunciation
`build()` in `scripts/say.py` writes numbers out and spells short forms letter by letter. The caption on screen keeps the normal spelling. Plurals (RNNs, GPUs), years (1991) and decades (1990s) are handled there: don't add entries like `'GPUs':'G P Us'`, the voice reads "Us" as a word. GeLU (jell-oo), ReLU, SwiGLU and LLaMA are in the built-in list too. Give your own fixes in `script.py`:

```python
S = build([...], {'K3': 'K three', 'Kimi': 'kimmy', 'DAPO': 'dappo'})
```

## Pauses
- **Between sentences:** in `script.py`, write ` | ` (0.3 s) before a new thought and ` || ` (0.5 s) around a question. Leave out the mark where two sentences belong together. The marks don't show in the caption. `am_puck` and `bm_fable` need them, `af_heart` and `am_michael` pause well without.
- **First sentence of a slide:** don't start with a short answer ("It can.", "No."). Start with what is on the slide.
- **Words with two sounds:** the voice reads "lives" like the plural of "life", and "use" and "uses" like the noun. `say.py` corrects these, and plurals of short forms (LSTMs, GPUs). It reads a past "read" as "reed": put a phrase into the word list, such as `{'model read even':'model red even'}`. Never spell a plural by hand as `L S T Ms`.
- **The letter A:** a lone "A" is read as "uh". `say.py` writes it `eh` in spelled short forms (OpenAI: "open A I", AWQ) and where A is a name ("A beats B", "weight A", "prefer A"). Not covered: a sentence that starts with the name A and a verb other than beats or wins. Put that phrase into the word list, such as `{'A gets':'eh gets'}`. When a rule in `say.py` changes, delete the recordings of the lines it affects, otherwise the old sound stays.
- **After a line:** `PAUSE = {'s09_0': 1.5}` adds time to look at a full picture. A slide change already has about 2 seconds of silence without it.
- **Limit:** there is never more than 3 seconds of silence between two spoken lines. `render.py` shortens `PAUSE` by itself, and `mux.py` measures the finished sound and prints `FIX  silence of ...` if a gap is still too long. If a picture needs more time, show its parts earlier or say more about it; don't add silence. A video can set its own limit with `MAXGAP = ...` in `script.py`.

## Rules
- Never switch to eSpeak, pyttsx3, `say`, festival or gTTS: they sound robotic. If Kokoro fails, fix it or tell the person what failed. (Kokoro uses a bundled eSpeak library only to look up pronunciations. That's expected.)
- Nobody has heard the result until the person plays it. Say that when you deliver. Never write it in the video.
