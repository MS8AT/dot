"""Deterministic offline sound synthesis. Not a physiological or voice-channel test."""
from pathlib import Path
import argparse
import json
import wave
import numpy as np

FS = 24000
PERIOD = 4.0
CYCLES = 2
SEED = 20261208
PEAK = 0.32
PHASES = [('inhale', 0.0, 1.5), ('pause', 1.5, 1.75),
          ('exhale', 1.75, 3.65), ('pause', 3.65, 4.0)]
MODELS = ['sine', 'six_tones', 'white_noise', 'equal_bands', 'asymmetric_bands']


def carrier(n, rng, model, phase):
    t = np.arange(n) / FS
    if model == 'sine':
        x = np.sin(2*np.pi*450*t)
    elif model == 'six_tones':
        freqs = [240, 370, 560, 830, 1220, 1900]
        x = sum(np.sin(2*np.pi*f*t + rng.uniform(0, 2*np.pi))/np.sqrt(f) for f in freqs)
    elif model == 'white_noise':
        x = rng.standard_normal(n)
    else:
        f = np.fft.rfftfreq(n, 1/FS)
        center, width = ((1200, 500) if phase == 'inhale' else (650, 350)) if model == 'asymmetric_bands' else (900, 450)
        weight = np.exp(-0.5*((f-center)/width)**2)
        weight *= (f >= 150) & (f <= 3000)
        x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*weight, n=n)
    return x / np.sqrt(np.mean(x*x))


def synthesize(model, seed=SEED):
    rng = np.random.default_rng(seed)
    y = np.zeros(round(FS*PERIOD*CYCLES))
    envelope = np.zeros_like(y)
    for cycle in range(CYCLES):
        for phase, start, stop in PHASES:
            if phase == 'pause':
                continue
            a,b = round((cycle*PERIOD+start)*FS), round((cycle*PERIOD+stop)*FS)
            n = b-a
            # Smooth zero-valued endpoints; inhalation and exhalation have independent carriers.
            env = np.sin(np.pi*np.arange(n)/(n-1))**2
            gain = 1.0 if phase == 'inhale' else 0.75
            envelope[a:b] = gain*env
            y[a:b] = gain*env*carrier(n,rng,model,phase)
    y *= PEAK/np.max(np.abs(y))
    pcm = np.rint(y*32767).astype('<i2')
    return pcm, envelope


def spectrum(x):
    x = x.astype(float)/32767
    power = np.abs(np.fft.rfft(x*np.hanning(len(x))))**2
    f = np.fft.rfftfreq(len(x),1/FS)
    return f,power


def measure(pcm):
    y = pcm.astype(float)/32767
    spectra={}
    pause_peak=0.0
    join_peak=0.0
    for phase,start,stop in PHASES:
        a,b=round(start*FS),round(stop*FS)
        for i in range(CYCLES):
            offset=round(i*PERIOD*FS)
            if phase=='pause':
                pause_peak=max(pause_peak,float(np.max(np.abs(y[offset+a:offset+b]))))
            for j in (offset+a,offset+b):
                if 0<j<len(y): join_peak=max(join_peak,abs(float(y[j]-y[j-1])))
        if phase!='pause':
            f,p=spectrum(pcm[a:b]); spectra[phase]=(f,p)
    def desc(pair):
        f,p=pair
        return dict(centroid_hz=float(np.sum(f*p)/np.sum(p)),band_share=float(np.sum(p[(f>=150)&(f<=3000)])/np.sum(p)),max_bin_share=float(np.max(p)/np.sum(p)))
    inhale,exhale=desc(spectra['inhale']),desc(spectra['exhale'])
    peak=float(np.max(np.abs(y)))
    metrics={'duration_s':len(pcm)/FS,'sample_count':len(pcm),'peak_full_scale':peak,'pause_peak':pause_peak,'join_jump_full_scale':join_peak,'inhale':inhale,'exhale':exhale}
    # Design criteria, not claims about the physiology of breathing.
    checks={
      'duration_and_safe_peak':len(pcm)==FS*8 and 0.30<=peak<=0.33 and not np.any(np.abs(pcm.astype(np.int32))>=32767),
      'silent_pauses_and_smooth_joins':pause_peak==0 and join_peak<=1/32767,
      'band_energy':min(inhale['band_share'],exhale['band_share'])>=0.95,
      'broadband_not_tonal':max(inhale['max_bin_share'],exhale['max_bin_share'])<=0.05,
      'distinct_inhale_exhale':inhale['centroid_hz']-exhale['centroid_hz']>=300,
    }
    metrics['checks']=checks
    metrics['score']=sum(bool(x) for x in checks.values())
    return metrics


def write_wav(path, pcm):
    with wave.open(str(path),'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(FS); w.writeframes(pcm.tobytes())
    with wave.open(str(path),'rb') as w:
        assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(1,2,FS,len(pcm))
        assert np.array_equal(np.frombuffer(w.readframes(w.getnframes()),dtype='<i2'),pcm)


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    results={}
    signals={}
    for model in MODELS:
        pcm,env=synthesize(model)
        assert np.array_equal(pcm,synthesize(model)[0]), 'not reproducible'
        results[model]=measure(pcm)
        signals[model]=(pcm,env)
    best=max(MODELS,key=lambda m:results[m]['score'])
    pcm,env=signals[best]
    assert results[best]['score']==5
    write_wav(out/'iskra_breath_v2.wav',pcm)
    write_wav(out/'iskra_breath_sine_reference.wav',signals['sine'][0])
    report={'scope':'synthetic design criteria; no perceptual test or direct voice playback','fs_hz':FS,'seed':SEED,'period_s':PERIOD,'phases':PHASES,'best_model':best,'results':results,'pcm_at_0_5_s':pcm[12000:12010].astype(int).tolist(),'wav_roundtrip_verified':True,'deterministic':True}
    (out/'iskra_breath_test_results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    # A measured RMS envelope, not an invented diagram.
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    n=FS//50
    data=pcm.astype(float)/32767
    rms=np.sqrt(np.mean(data.reshape(-1,n)**2,axis=1))
    t=(np.arange(len(rms))+0.5)*n/FS
    fig,ax=plt.subplots(figsize=(10,3.3),layout='constrained')
    ax.plot(t,rms,label='RMS, 20 ms',linewidth=1.4)
    for i in range(CYCLES):
        for phase,a,b in PHASES:
            if phase!='pause':
                ax.axvspan(a+i*PERIOD,b+i*PERIOD,alpha=.07)
                ax.text((a+b)/2+i*PERIOD,.96,'Вдох' if phase=='inhale' else 'Выдох',ha='center',va='top',transform=ax.get_xaxis_transform(),fontsize=10)
    ax.set(xlim=(0,8),ylim=(0,max(rms)*1.18),xlabel='Время, с',ylabel='Амплитуда RMS (доля шкалы)',title='Искорка — два синтетических цикла дыхания')
    ax.grid(alpha=.2);ax.legend(loc='upper right',fontsize=8);fig.savefig(out/'iskra_breath_waveform.png',dpi=160);plt.close(fig)
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent);args=p.parse_args();main(args.out)
