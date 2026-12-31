import torch,time,sys,json,os,re,soundfile as sf,logging,warnings
warnings.filterwarnings('ignore');logging.disable(50)
torch.set_num_threads(2)
_l=torch.load
torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
import tqdm
T0=time.time();LIM=float(sys.argv[2]);out=sys.argv[3];seed=int(sys.argv[4]);Q=os.environ.get('Q');G=os.environ.get;REF=G('REF','ref_c.wav');CFG=float(G('CFG','.45'));TMP=float(G("TEMPR",'.6'));EX=float(G('EX','.6'))
os.makedirs(out,exist_ok=True)
L=json.load(open(sys.argv[1]));todo=[(k,t) for k,t in L if not os.path.exists(f'{out}/{k}.wav')]
print('todo',len(todo),flush=True)
if not todo: sys.exit()
m=C.from_pretrained(device=torch.device('cpu'))
if G('V3'):
    from safetensors.torch import load_file
    st=load_file('t3v3.safetensors');print(m.t3.load_state_dict(st,strict=False));del st
if Q: m.t3.tfmr=torch.ao.quantization.quantize_dynamic(m.t3.tfmr,{torch.nn.Linear},dtype=torch.qint8)
oi=m.t3.inference
def inf(*a,**k):
    k['max_new_tokens']=CAP;t=time.time();r=oi(*a,**k);global tt;tt=time.time()-t;return r
m.t3.inference=inf
m.DEC_COND_LEN=int(4*24000)
m.prepare_conditionals(REF,exaggeration=EX)
print('ready',round(time.time()-T0),flush=True)
sys.stderr=open('/dev/null','w')
for k,t in todo:
    if time.time()-T0>LIM:break
    s=time.time();n=len(re.sub('[^\u05d0-\u05eaa-z]','',t));CAP=int(25*(1.4+n*.155));torch.manual_seed(seed)
    w=m.generate(t,language_id=os.environ.get('LG','he'),exaggeration=EX,cfg_weight=CFG,temperature=TMP);a=w.squeeze().numpy();sf.write(f'{out}/{k}.wav',a,m.sr)
    if os.environ.get('V'):print(k,round(len(a)/m.sr,1),'t3',round(tt,1),'all',round(time.time()-s,1),flush=True)
print('left',sum(not os.path.exists(f'{out}/{k}.wav') for k,_ in L))
