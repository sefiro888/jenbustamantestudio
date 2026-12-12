"""Comprime reels seleccionados a assets/video (mp4 H.264) + póster webp."""
import os, subprocess, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SEL = {  # nombre: (reel, inicio, duración, audio)
 'pestanas': ('DcyyMavjYhg_02', 0, 9, False), 'micro-cejas': ('Dd9knDKiL2q_03', 0, 9, False),
 'labios': ('DaxPvxLDSFN_03', 0, 9, False), 'hilo': ('DPlsD1liF8y_03', 0, 5, False),
 'laminado': ('DCCak8XNBTY_02', 0, 7, False), 'lifting': ('DDKHctBNNkx_01', 3, 12, False),
 'laminado-proceso': ('DEkKhi4N05R_01', 2, 12, False), 'facial': ('DZp_KlaNEsV_01', 0, 9, False),
 'powder': ('DHMa4tNx2WV_01', 2, 12, False), 'labios-dermapen': ('DTlTbhXjbML_01', 3, 12, False),
 'labios2': ('DSFYCaHCNcQ_02', 0, 10, False), 'micro-curacion': ('DZF8HnSN838_01', 0, 12, False),
 'pestanas2': ('C6WHyKstY1H_03', 0, 10, False), 'estudio': ('Db6LwHAtIfc_01', 0, 12, False),
 'extensiones3d': ('DSH9mg9CO1a_02', 0, 10, False), 'jen-presentacion': ('DQr_pr-iIqb_01', 0, 31, True),
 'jen-marca': ('DZskDV_t9Ls_01', 0, 12, True), 'gracias': ('DbqG6FvtdcI_01', 0, 19, True),
 'diseno-cejas': ('C9zX2xpthkh_01', 0, 9.7, False), 'powder2': ('DCV0yNzok3G_01', 0, 9.6, False),
}
os.makedirs(os.path.join(R, 'assets/video'), exist_ok=True)
for n, (src, ss, t, au) in SEL.items():
    i = os.path.join(R, 'assets/ig/reels', src + '.mp4'); o = os.path.join(R, 'assets/video', n + '.mp4')
    a = ['-c:a', 'aac', '-b:a', '96k'] if au else ['-an']
    subprocess.run([FF, '-loglevel', 'error', '-y', '-ss', str(ss), '-t', str(t), '-i', i, '-vf', "scale='min(720,iw)':-2,fps=30",
                    '-c:v', 'libx264', '-crf', '27', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', *a, o], check=True)
    subprocess.run([FF, '-loglevel', 'error', '-y', '-ss', '0.6', '-i', o, '-frames:v', '1', '-vf', 'scale=540:-2', '-q:v', '4', o[:-4] + '.jpg'], check=True)
    print(n, os.path.getsize(o) // 1024, 'KB')
