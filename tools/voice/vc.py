import torch,json,os,time,sys,logging,warnings,soundfile as sf
warnings.filterwarnings('ignore');logging.disable(50);torch.set_num_threads(2)
from chatterbox.vc import ChatterboxVC
m=ChatterboxVC.from_pretrained('cpu');m.set_target_voice('ref_he.wav');T=time.time()
for f,o in json.load(open('vl.json')):
    o=f'vc/{o}.wav'
    if os.path.exists(o):continue
    if time.time()-T>float(sys.argv[1]):break
    torch.manual_seed(3);sf.write(o,m.generate(f).squeeze().numpy(),m.sr)
print(len(os.listdir('vc')))
