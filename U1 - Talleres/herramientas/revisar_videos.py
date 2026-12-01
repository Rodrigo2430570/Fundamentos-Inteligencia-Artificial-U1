from pathlib import Path
import json
import subprocess
import sys
import numpy as np
import imageio_ffmpeg
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]

def fotogramas(video):
    dest = video.parent / (video.stem + '_revision')
    dest.mkdir(exist_ok=True)
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-i', str(video), '-vf', 'fps=1/60,scale=640:-1', str(dest / 'minuto_%03d.jpg')], check=True)
    frames = sorted(dest.glob('minuto_*.jpg'))
    sheet = Image.new('RGB', (1280, ((len(frames)+1)//2)*390), 'white')
    draw = ImageDraw.Draw(sheet)
    for i, f in enumerate(frames):
        im = Image.open(f)
        x,y = (i%2)*640, (i//2)*390
        sheet.paste(im, (x,y))
        draw.text((x+10,y+363), f'Minuto {i}:30 aprox.', fill='black')
    sheet.save(dest/'contacto.jpg')
    return dest

if __name__ == '__main__':
    from faster_whisper import WhisperModel
    model = WhisperModel('base', device='cpu', compute_type='int8', cpu_threads=4, download_root=str(ROOT/'herramientas'/'cache_modelos'))
    for argument in sys.argv[1:]:
        video = ROOT / argument
        dest = fotogramas(video)
        decoded = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v','error','-i',str(video),'-f','f32le','-ac','1','-ar','16000','pipe:1'],check=True,capture_output=True)
        audio=np.frombuffer(decoded.stdout,dtype=np.float32).copy()
        segments, info = model.transcribe(audio, language='es', beam_size=3, vad_filter=True)
        rows=[]
        with (dest/'transcripcion_automatica.txt').open('w',encoding='utf8') as out:
            out.write('Transcripción automática de apoyo; puede contener errores.\n')
            for seg in segments:
                row={'inicio':round(seg.start,2),'fin':round(seg.end,2),'texto':seg.text.strip()}
                rows.append(row)
                out.write(f'[{seg.start:07.2f}-{seg.end:07.2f}] {seg.text.strip()}\n')
                out.flush()
        (dest/'segmentos.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
        print('Revisado:', video, flush=True)
