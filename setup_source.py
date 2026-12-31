"""Write the ICU assessment source tree and a matching ZIP using standard Python."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo


def write_source(files):
    folder = Path("src")
    archive = Path("src.zip")
    if folder.exists() or archive.exists():
        raise FileExistsError("Run in an empty working directory without src or src.zip.")
    contents = {key: value.encode("utf-8") for key, value in files.items()}
    for row in files["SHA256SUMS"].splitlines():
        expected, key = row.split("  ", 1)
        if sha256(contents[key]).hexdigest() != expected:
            raise ValueError("Source checksum mismatch for " + key)
    for key in contents:
        path = Path(key)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError("Invalid path")
    folder.mkdir()
    with ZipFile(archive, "x") as z:
        for name, data in sorted(contents.items()):
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(data)
            info = ZipInfo("src/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    print(len(contents), "files written to src and src.zip")
    print("SHA-256", sha256(archive.read_bytes()).hexdigest())


FILES = {}

FILES['SHA256SUMS'] = r'''|e5a5ca91f067bc48215172ecb24288d66dbe5d026cb612075a7faef385a4d3f7  analysis/analysis.py
a69475764bb513381b210c99917bd213be36492e79cdcd432c022ff475055125  analysis/clinical.sql
586386a1fa5014afdb6b1e04c8011643518b6078fcc64c8ac05d8c8e30558cb0  analysis/core/eicu/cohort.sql
ae006a4651f1f25dbbb35e55d286da8b9eb97bf43786f2a18b02fddd53971606  analysis/core/eicu/endpoints.sql
60c633a46ee239f8d504e778b397a7ac1d3b8a7b289adf3f81e295b024887353  analysis/core/eicu/recompute.py
933faf1c84544947b08e4d297699890741d3ce99e74d1943ae64874e8fc9dc26  analysis/core/eicu/synthetic_test.py
4ac79787536f6201cf884160c1608447696c3bf421bf45c34404fc98e0564cb9  analysis/core/main/census.py
d0d133af163b7723b79f70b71cbd6930cd62f4a5171fdfaaa00d0c66b02e1674  analysis/core/main/derive.sql
81f4a94e3c4c3bf11672eaf95f0ae9b94c6c047a8c5527c13afa11881ea06f58  analysis/core/main/fitting.py
5b079d0e4a923bdcd0a9b778edbf0bae948b68e3d2340d97fe1bc0c4312c3b15  analysis/core/main/followup.sql
429038b680f7de3f6f161d84ec4ea4b3c2c3ae38fa18b53fd00e8d3b2cd25171  analysis/core/main/model.py
b893e9f289de5712249d9f88c5149799e024e01a991fa085a18b7d3a5bc780e9  analysis/core/main/scan.py
8e53157cd262b400e5e12e90e5863f65d3e865344165e23292668602d74fdc86  analysis/core/main/source.sql
9b9526c46460ea513dc17840e931ff8a26be68aa2b6ab3e36b1fc07353d367c5  analysis/core/main/stress.py
34eedf10897c06d5040e53179383e0db5467ed9aed6f0481637bd5c4ffdaeff6  analysis/core/main/synthetic_test.py
a393ed91d52bbbc7ba9ecb998fe0e3599616b28d1ffb829aaf5816334b0ed2cc  analysis/core/med/medication.sql
14d23e34be8020a8f24400eda18c4a3ad7f9e45b25243ed720760a6972cb4939  analysis/core/med/synthetic_test.py
de5d181d5860e1fc40387348b354a29cc4234a9dcc97bc09923deae9c5404d59  analysis/derived/build_cache.py
5831e7b03682de2bef97082b279ca396df9bf7194b473f9f4e0204f365ae88d3  analysis/derived/scores.py
fa5b4187cc5da20dc4f27d76d59c8507d1389a76559b5f56ab48a222d1eb3bb5  analysis/derived/sql/LICENSE.txt
39666414728a21c9ed3efc4407ac2afe29b184847178895c55202ec9735baa27  analysis/derived/sql/age.sql
1b2f97d6069ceb650690ce64b3e88371ac8274e296f8785f36f77d1faf084034  analysis/derived/sql/antibiotic.sql
b6a31eed363582f20580de13406494699a1b4c68edc1bc3e45c2f421037a17f8  analysis/derived/sql/apsiii.sql
4b577c08f5c7d72d45da08a5ef16c7aa07fba4b13af5af14e665be6ae2511f52  analysis/derived/sql/bg.sql
72e141d2e5504c06eaeaeedf3a6e5e63df80e1b17e1b41ab23a5a9b9c78fb029  analysis/derived/sql/charlson.sql
b3702e5b85ec1116e0013e0ba646291ae7d9e5a95e94125ef407c80895d0a513  analysis/derived/sql/chemistry.sql
d5de5c0f8df5d58a726526811240bb13bf775f1319acf1da24df14368995001a  analysis/derived/sql/complete_blood_count.sql
f514b7e2ade37032e98c51ba82bf592244d1f1d5384b63b541d455f957b33df0  analysis/derived/sql/dobutamine.sql
75284fe0209c7a19b0c859d11d2658e56385430bad38c9aaa75174667ea861ec  analysis/derived/sql/dopamine.sql
19372275662b2330963902cc19dd96b295d61d4db7145de52f7ee36ac9fdd927  analysis/derived/sql/enzyme.sql
b021cd639961440438faa0e0573363b35be10f3c2b9c8da041b79e1431d470a0  analysis/derived/sql/epinephrine.sql
43810b889deeaa4104e7958bc2042bfe6a195954d2fdd889556b0c22d6e7ec07  analysis/derived/sql/first_day_gcs.sql
1166d567e3773389136bf95bb2951a6cdce8a65f69adc7260ae2b2d9098561d0  analysis/derived/sql/first_day_lab.sql
81b5afffa2634d99000819cab717979b003e070d10b7d68ac3106d10fbc813fb  analysis/derived/sql/first_day_sofa.sql
6d46386e04fa44683e76c15c5696198ddc64100e7103222eea99d69fdcee0f95  analysis/derived/sql/first_day_urine_output.sql
432b55a76286843cdcccc50efbf18e6af2f40bdc8ea49f293ec36f0f4b18f46e  analysis/derived/sql/first_day_vitalsign.sql
ebea0def4a33a76ce18ea172a2187e0f25a97dac47f65c744d0e8c8672e72c34  analysis/derived/sql/gcs.sql
81455a58f9a4b9abfee9bdeaa0b4bd5f8fbd9169e646027301d884ac29688df4  analysis/derived/sql/icustay_hourly.sql
8d13e38fac6cd0b106e025b0bedadd1069b2c6728b4b919e4a2ae8a21e783451  analysis/derived/sql/icustay_times.sql
4085001f87dcdeeccde5877eb0dd3cc9718c7a8aab2bb57c2a6ab41c063ffabd  analysis/derived/sql/norepinephrine.sql
67dd3c13b6c75ee3b3566bbf60fac30f89d332d5a10418d7d63b43421210a646  analysis/derived/sql/oasis.sql
1711e59b7feebfab31647667cf79c4383fafaee02eaa6153ad8578cd54068165  analysis/derived/sql/oxygen_delivery.sql
af07e7d0ea85d0b4e3ad4620e03ed15a90638d7d09f507f7d8c1d15954b5c9e9  analysis/derived/sql/sapsii.sql
3ba6b0f7008faab62fddb2f4b2a73b818330ed7afa268b4e6480ab03335882cd  analysis/derived/sql/sepsis3.sql
35543af4d55720e15e9da6e410f33fb1208a10b9c11879fc7e2a18f1f38af6f5  analysis/derived/sql/sofa.sql
4f0990791396624b4f6e70eaf1c59f1cf8ed194c3839cd3472c12d419cc97088  analysis/derived/sql/suspicion_of_infection.sql
98966304c25c8b57767251153a7da093494c0d9a2b6050386569137e155714da  analysis/derived/sql/upstream.json
9b9c5fd0fa1ae9cf676868bd7f1c6b248c57613e9874dc38dc2951f7db94231a  analysis/derived/sql/urine_output.sql
70a70f6014ef701feed8e474ecae39e344511dcac621044daf3d8999febdb100  analysis/derived/sql/urine_output_rate.sql
2100128a7e2613102ba8ef6dc628c4f52669911550327f378fc33cb169de3a9d  analysis/derived/sql/ventilation.sql
9528bc6180a9ef2a559298eb3be7b1e485db874711eafa5f25380d484b2e51a7  analysis/derived/sql/ventilator_setting.sql
0d28672f3a1081cd81a5e7f1a7d0413fc8e4ecc8cac9146e93222789ef0d8900  analysis/derived/sql/vitalsign.sql
b9c4cf351b3b8e7e671ffab70c3b163ffb6e23bee1ec45b252ac177c85812205  analysis/derived/sql/weight_durations.sql
84a122a14b6423e1ea4c7abdc046abdfc112812c3d1be2c0983dd7561bd35e98  analysis/external/analysis.py
bcc154bbfcaefed3239cad7e0b6e6f5c440641ee0ddf45db41ad8692913b33f1  analysis/external/features.sql
6a971d23212dea13698886465140efcd26332830df1c518c3f4c637149909952  analysis/external/scan.py
160c31c64e0ebb854fdbb320bd6d80e38bdc6d97e6ee8802bb75681c45c878fa  analysis/external/synthetic_test.py
8a729177465db9184c905aeb1cdb8bdc2749429926eaae70e950c0f8943e607c  analysis/extract.py
5faf4bf42a7e885e009bb09abe724def46c0c19ed3045d71ee602548aae8608f  analysis/prepare_features.py
a20b2650f83439f9ca00c18bef47d780205cabc400f0920e8332835de08b8f57  analysis/recorded.py
90acdc675f3aab48f63389f5198b177be43444b48b4f1b43bf6dddd0c5b0222b  analysis/requirements.txt
e521e8e75eed190185302b3e0b1e8fb69b75cd625293ac2827bb63fbc251130e  analysis/unit_check.py
3a48914f5a9e064cb72412ee34ca23e651fee904f2db772ab5a40e3c60839ea0  curves.py
ab60d233559a74a9125cd1fa17287b15eb28e9de7de3ea167c394d77a26140a8  verify_all.py
|'''[1:-1]

FILES['analysis/analysis.py'] = r'''|"""Estimate aggregate risks using authorised local extracts."""
import argparse,sys,json,math,os
from pathlib import Path
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import numpy as np,pandas as pd,duckdb
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H/'core/main'))
import model as M, census
from scipy.special import expit
def load(p):return json.loads((H/p).read_text(encoding='utf-8-sig'))
def native(z):
    if isinstance(z,np.generic):return z.item()
    raise TypeError(type(z).__name__)
def save(f,data):
    f.write_text(json.dumps(data,ensure_ascii=False,indent=1,default=native,allow_nan=False),encoding='utf8')
orig=M.baseline
def baseline(d,drugs='full',interaction='',kind='new'):
    X,names=orig(d,drugs,interaction)
    if kind=='old':return X,names
    v={}
    def add(key,s):
        a=s.astype(float)
        if a.isna().all():return
        if a.isna().any():v[key+'_missing']=a.isna().astype(float)
        v[key]=a.fillna(a.median())
    for k in ('elective','non_elective','unknown'):add('service_'+k,d.svc==k)
    add('priorCCI',d.cci_prior/3);add('prior_coding',d.prior_dx)
    for k in ['srsp','splt','sliv','scv','sren']:
        add(k,d[k])
    add('vasopressor',d.vasovis if kind=='visible' else d.vaso)
    add('fio2',(d.fiohigh-40)/20)
    add('peep',(d.peephigh-5)/5)
    if kind=='cns':add('cns',d.scns)
    if kind in ('oasis_pre','sofa_pre','apsiii_pre','sapsii_pre'):
        add(kind,d[kind]/10)
    if kind=='continuous':
        for k,scale in [('crhigh',2),('pltlow',100),('bili',3),('pfmin',100),('maplow',20)]:
            add(k,(d[k]-d[k].median())/scale)
    for k,a in v.items():
        if np.ptp(np.asarray(a))>0:
            X=np.column_stack((X,np.asarray(a)));names.append(k)
    assert np.isfinite(X).all()
    return X,names
def evalue(r):
    a=max(r,1/r)
    return a+math.sqrt(a*(a-1))
def fit(d,kind,ep='a',step=2):
    """Same ordered-event multinomial likelihood. Joint log risk ratio contrasts."""
    d=d.reset_index(drop=True)
    X,names=baseline(d,kind=kind)
    n=len(d);nt=12//step
    end=d['h'+ep].fillna(12).to_numpy()
    obs,k=np.where(end[:,None]>np.arange(0,12,step))
    a=M.interval(X[obs],k,nt)
    first=d['e'+ep].to_numpy()
    y=np.column_stack([(first[obs]==c)&(end[obs]<=(k+1)*step) for c in M.CAUSE]).astype(float)
    assert int(y.sum())==np.isin(first,M.CAUSE).sum()
    b,h,res,diag=M.train(a,y)
    z=[]
    for level in (1,0):
        p,g,_=M.pred(M.set_depth(X,names,level),b,nt)
        mean=p.mean(0)
        phi=M.influence(a,h,res,g,obs,n)+(p-mean)/n
        z.append((mean,M.cluster(d,phi)))
    p,pi=z[0];q,qi=z[1]
    out={}
    for j,label in enumerate(('valid',*M.CAUSE)):
        rd=M.ci(p[j]-q[j],pi[j]-qi[j])
        lr,se,lo,hi=M.ci(math.log(p[j]/q[j]),pi[j]/p[j]-qi[j]/q[j])
        rr,L,U=map(math.exp,(lr,lo,hi))
        out[label]=[p[j],q[j],*rd,rr,L,U,evalue(rr),1. if L<=1<=U else evalue(L if L>1 else U)]
    return dict(n=n,n3=int((d.score==-3).sum()),diagnostics=diag,terms=names,est=out)
def conditional(d,v,kind):
    census.baseline=lambda g:baseline(g,kind=kind)
    try:return census.conditional(d,v)
    finally:census.baseline=orig
def era(d,target):
    """Standardize the three eras to one common observed population."""
    periods=['2014-16','2017-19','2020+']
    y=d[target].astype(int).to_numpy()[:,None]
    out={}
    for kind in ['raw','old','new']:
        if kind=='raw':
            rates=[float(d.loc[d.band==v,target].mean()) for v in periods]
            out['n']=[int(sum(d.band==v)) for v in periods]
            out['counts']=[int(sum(d.loc[d.band==v,target])) for v in periods]
            out[kind]=rates+[rates[2]-rates[0]]
            continue
        x,lab=baseline(d,kind=kind)
        b,h,r,diag=M.train(x,y)
        rates=[];ff=[]
        for era in periods:
            a=x.copy()
            for j,k in enumerate(lab):
                if k.startswith('era_'):a[:,j]=float(k[4:]==era)
            p=expit(a@b.T)[:,0]
            g=(p*(1-p))@a/len(d)
            phi=M.influence(x,h,r,g[None,:],np.arange(len(d)),len(d))[:,0]+(p-p.mean())/len(d)
            rates.append(float(p.mean()));ff.append(phi)
        out[kind]=rates+M.ci(rates[2]-rates[0],M.cluster(d,(ff[2]-ff[0])[:,None])[0])
    return out
def quant(v):
    good=v.dropna()
    if len(good)<11:return None
    return [float(k) for k in np.quantile(good.astype(float),[.25,.5,.75])]
def safe(n):return '<11' if 0<n<11 else int(n)
def desc(d):
    continuous='age icu_hours cci_prior cci_full cci_full_noage oasis apsiii sapsii sofa oasis_pre apsiii_pre sapsii_pre sofa_pre pfmin pflast peephigh peepend fiohigh fioend maplow maplast crhigh crlast pltlow pltlast bili bililast urine gcsmin gcslast srsp splt sliv scv sren scns five six'.split()
    flags='cci_pos cvicu prop_on dex_on benzo_on opioid_on nmba_on prior_dx has_prior day1_eligible sepsis3 sepsis3_before medical elective non_elective unknown vaso vasovis mv_final full5'.split()
    a={'n':len(d)}
    for k in continuous+flags:
        if k not in d:continue
        s=d[k];m=int(s.isna().sum())
        a[k]=[safe(m),quant(s) if k in continuous else safe(s.fillna(0).astype(int).sum())]
    return a
def groups(d):return [('all',d),('minus3',d[d.score==-3]),('lighter',d[d.score>=-2])]
def audit(d):
    rows={}
    for k,z in groups(d):
        count=lambda t:safe(t.sum())
        nov=~z.any12
        valid=z.ea.isin(['positive','negative'])
        first3=(z.ea=='positive')&(z.r_at_a==-3)
        rows[k]=dict(n=len(z),broad=count(z.any12),strict=count(z.anystrict),A=count(valid),AN=count(z.ea=='negative'),BN=count(z.eb=='negative'),BP=count(z.eb=='positive'),BD=count(z.eb=='deep'),B=count(z.eb.isin(['positive','negative'])),
          lost=count(z.any12&~z.anystrict),lost3=count(z.any12&~z.anystrict&valid&(z.r_at_a==-3)),first3=count(first3),firstpos=count(z.ea=='positive'),
          no_result=count(nov),no_opp=count(nov&(z.eligible==0)),deep_no_result=count(nov&(z.ea=='deep')),
          no_opp_deep=count(nov&(z.eligible==0)&(z.ea=='deep')),other_comp=count(nov&z.ea.isin(['death','exit'])),
          uta=count(z.ea=='uta'),blank=count(z.ea=='blank'),return_first=count(z.ea=='deep'),
          checks=int(z.eligible.sum()),paired=int(z.paired.sum()),boundary=int(z.boundary.sum()),unassessable=int(z.unable.sum()),
          empty=int((z.eligible-z.paired-z.unable).sum()),eligible_stays=count(z.eligible>0))
    return rows
def downstream(d):
    out={}
    for k in ['all','negative','positive','deep','uta','blank','death','exit']:
        z=d if k=='all' else d[d.ea==k]
        at12=z[(z.exit_icu>z.t0+pd.Timedelta(hours=12))&((z.died48.isna())|(z.died48>z.t0+pd.Timedelta(hours=12)))]
        out[k]=dict(n=len(z),los=quant((z.exit_icu-z.admit).dt.total_seconds()/86400),remaining=quant((z.exit_icu-z.t0).dt.total_seconds()/86400),mv=quant(z.vm),n12=safe(len(at12)),mv12=quant(at12.vm12),icu=safe(z.icudeath.sum()),hosp=safe(z.hospdeath.sum()))
    return out
def run():
    ap=argparse.ArgumentParser()
    ap.add_argument('--private',required=True,type=Path);ap.add_argument('--out',type=Path,default=H/'primary.json')
    args=ap.parse_args();loc=args.private.resolve();out=args.out
    db=duckdb.connect(config={'threads':2,'memory_limit':'1GB'})
    def get(k):
        return db.execute("select * from read_parquet(?) order by id",[(loc/(k+'.parquet')).as_posix()]).df()
    t=get('index')
    for key in ('derived','organs','audit','allmeds'):
        o=get(key)
        assert set(t.columns).intersection(o.columns)=={'id'},(key,set(t.columns).intersection(o.columns))
        t=t.merge(o,on='id',validate='1:1')
    v=get('visits').sort_values(['id','h'])
    d0=get('risk')
    db.close()
    for k in ['any12','anystrict','anyuta']:t[k]=t[k].fillna(False)
    for label in ['medical','elective','non_elective','unknown']:t[label]=(t.svc==label)
    t['cci_pos']=t.cci_prior>0
    t['cvicu']=t.unit.str.contains('CVICU',regex=False)
    components=t[['srsp','splt','sliv','scv','sren']]
    t['five']=components.fillna(0).sum(axis=1)
    t['six']=t.five+t.scns.fillna(0)
    t['full5']=components.notna().all(axis=1)
    t['av']=t.ea.isin(['positive','negative'])
    t['noentry']=~(t.any12|t.anyuta)
    t['inclusive']=t.av|~t.lm
    d=t[t.lm].reset_index(drop=True)
    assert 0 < d.s.nunique() <= len(d) <= len(t) and d.id.is_unique
    assert np.array_equal(d.id,d0.id)
    assert np.array_equal(orig(d)[0],orig(d0)[0])
    assert 0 <= d.av.sum() <= len(d) and (d.eligible>=0).all()
    assert (t.day1_eligible.astype(bool)==(t.icu_hours>=24)).all()
    assert (t.vm>=0).all() and (t.vm<=((t.exit_icu-t.t0).dt.total_seconds()/3600)+.001).all()
    res={'baseline':{coh:{k:desc(sub) for k,sub in groups(z)} for coh,z in [('all',t),('risk',d)]},'audit':audit(d),'outcomes':downstream(d),
    'period':{k:era(dt,f) for k,dt,f in [('total_any',t,'any12'),('total_first',t,'inclusive'),('total_blank',t,'noentry'),('risk_first',d,'av'),('risk_any',d,'any12')]},'models':{},'checks':{}}
    if os.environ.get('ICU_RESUME')=='1' and out.exists():
        r0=json.loads(out.read_text(encoding='utf8'))
        assert res['baseline']==r0['baseline'] and res['audit']==r0['audit']
        res=r0
    save(out,res)
    for tag,kind,g,step in [('old','old',d,2),('new','new',d,2),('cns','cns',d,2),('visible','visible',d,2),('continuous','continuous',d,2),
                             ('hour1','new',d,1),('hour4','new',d,4),('firststay','new',d.sort_values(['admit','t0','id']).drop_duplicates('s'),2),
                             ('dropflags','new',d[~(d.neuro|d.aph24|d.nmb6)],2),
                             ('prior','new',d[d.prior_dx],2),('no_uta','new',d[d.z=='blank'],2),('late','new',d[d.icu_hours>=24],2)]+[(k,k,d[d.icu_hours>=24],2) for k in ['oasis_pre','sofa_pre','apsiii_pre','sapsii_pre'] if k in d]:
        if tag in res['models']:continue
        res['models'][tag]={}
        for ep in ('A','B'):
            est=fit(g,kind,ep.lower(),step)
            res['models'][tag][ep]=est
        if tag in ('old','new','cns','late','apsiii_pre'):
            check=conditional(g,v,kind)
            res['checks'][tag]=check
        save(out,res);print('Verified',tag,len(g),flush=True)
    M.baseline=lambda d,drugs='full',interaction='':baseline(d,drugs,interaction,'new')
    try:
        res['new_epoch']={e:M.fit(d,e.lower(),interaction='era')[0] for e in ('A','B')}
        res['components']=M.fit(d,split=True)[0]['overall']['estimates']
        res['early']={h:M.fit(d,through=h)[0]['overall']['estimates'] for h in [2,4]}
        import stress
        stress.baseline=M.baseline
        res['rechecks']=stress.reassessment(d,v)
    finally:M.baseline=orig
    save(out,res);print('Completed',flush=True)
if __name__=='__main__':run()
|'''[1:-1]

FILES['analysis/clinical.sql'] = r'''|-- All analysis times use chart events up to the index, with strict availability
-- guards on new physiological and laboratory values. Only outcome fields use later data.
create temp table adm as
select a.id,a.admit,a.t0,a.exit_icu,h.hadm_id::int as hadm,a.s,h.admittime::timestamp as hosp_time,
h.admission_type, h.hospital_expire_flag::int as hospdeath,
case when h.deathtime::timestamp between a.admit and a.exit_icu then 1 else 0 end as icudeath
from idx a join m_icustays k on k.stay_id::int=a.id join m_admissions h on h.hadm_id=k.hadm_id;
create temp table surgery as
select a.id, case when regexp_matches(upper(arg_max(curr_service,transfertime::timestamp)),'SURG|^ORTHO$')
then case when first(a.admission_type) in ('ELECTIVE','SURGICAL SAME DAY ADMISSION') then 'elective' else 'non_elective' end
when count(curr_service)>0 then 'medical' else 'unknown' end as svc
from adm a left join m_services s on s.hadm_id::int=a.hadm and s.transfertime::timestamp<=a.admit
group by a.id;
create temp table f as
select a.id,p.t,p.i,p.n,case when p.i=223835 then
 case when p.n between 0.2 and 1 then 100*p.n when p.n between 20 and 100 then p.n end end as fio
from phys p join idx a on a.id=p.id
where p.i in(220181,220052,225312,223835,220339,224700,220224,220277,223901,223900,220739,226732)
and p.t>=greatest(a.admit,a.t0-interval 24 hour) and p.t<a.t0 and p.entered<=a.t0;
create temp table obs as
select id, min(n) filter(i in(220181,220052,225312) and n between 15 and 250) as maplow,
arg_max(n,t) filter(i in(220181,220052,225312) and n between 15 and 250) as maplast,
max(fio) as fiohigh,arg_max(fio,t) as fioend,
max(n) filter(i in(220339,224700) and n between 0 and 50) as peephigh,
arg_max(n,t) filter(i in(220339,224700) and n between 0 and 50) as peepend,
min(n) filter(i=220277 and n between 50 and 100) as spmin
from f group by id;
create temp table gcs as with comp as (
select id,t,max(n) filter(i=220739 and n between 1 and 4) as eye,
max(n) filter(i=223901 and n between 1 and 6) as motor,
max(n) filter(i=223900 and n between 1 and 5) as verbal
from f where i in (220739,223900,223901) group by id,t)
select id,min(eye+motor+verbal) as gcsmin, arg_max(eye+motor+verbal,t) as gcslast from comp group by id;
create temp table li as
select a.id,l.t,l.i,l.n,l.specimen,l.specimen_id
from labs l join adm a on l.s=a.s and (l.hadm=a.hadm or l.hadm is null)
where i in (50912,51265,50885,50821,50816,52033) and l.t>=greatest(a.hosp_time,a.t0-interval 24 hour)
and l.t<a.t0 and l.entered<=a.t0;
create temp table blood as
select id,max(n) filter(i=50912 and n>0 and n<=80) as crhigh,
min(n) filter(i=51265 and n>=0 and n<=3000) as pltlow,max(n) filter(i=50885 and n>=0 and n<=150) as bili,
arg_max(n,t) filter(i=50912 and n>0 and n<=80) as crlast,
arg_max(n,t) filter(i=51265 and n>=0 and n<=3000) as pltlast,arg_max(n,t) filter(i=50885 and n>=0 and n<=150) as bililast
from li group by id;
create temp table gas as
with art as (
select id,t,specimen_id,max(n) filter(i=50821 and n between 10 and 800) as po,
max(case when n between 0.2 and 1 then n*100 when n between 20 and 100 then n end) filter(i=50816) as labfio
from li where i in (52033,50816,50821)
group by id,t,specimen_id having bool_or(i=52033 and upper(trim(specimen)) in ('ART.','ART','ARTERIAL')) and po is not null),
match as (select a.id,a.t,a.po,coalesce(a.labfio,arg_max(b.fio,b.t)) as fi
from art a left join f b on a.id=b.id and b.fio is not null and b.t between a.t-interval 2 hour and a.t
group by a.id,a.t,a.po,a.labfio)
select m.id,m.t,m.po*100/m.fi as pf, exists(select 1 from vent v where v.id=m.id and m.t>=v.start_mv and m.t<v.stop_mv) as invasive
from match m;
create temp table resp as
select id,min(pf) as pfmin,arg_max(pf,t) as pflast,min(pf) filter(invasive) as pfinv, count(*) as gases
from gas group by id;
create temp table renal as
select u.id,case when count(distinct date_trunc('hour',u.t))>=12 and min(u.t)<=max(a.t0)-interval 20 hour and max(u.t)>=max(a.t0)-interval 4 hour
then greatest(sum(case when u.i=227488 and u.n>0 then -u.n else u.n end),0) end as urine
from outputs u join idx a using(id)
where u.i in(226559,226560,226561,226584,226563,226564,226565,226567,226557,226558,227488,227489)
and u.t>=a.t0-interval 24 hour and u.t<a.t0 and u.entered<=a.t0 and u.t>=a.admit and a.t0>=a.admit+interval 24 hour
and u.n is not null group by u.id;
create temp table active as
select p.id, bool_or(p.i<>221653 and p.st<=a.t0 and p.en>a.t0) as pressor,
bool_or(p.i<>221653 and p.st<=a.t0 and p.en>a.t0 and p.entered<=a.t0) as pressor_seen,
max(rate) filter(i=221662 and rateuom='mcg/kg/min' and p.st<a.t0) as dopamine,
max(rate) filter(i in(221289,221906) and rateuom='mcg/kg/min' and p.st<a.t0) as adr,
max(rate) filter(i=221653 and p.st<a.t0) as dobu
from press p join idx a using(id)
where p.i in (221906,221289,222315,221749,221662,221653) and p.cat='Continuous Med'
and rate>0 and isfinite(rate) and amount>0 and isfinite(amount) and p.status not in ('Rewritten','Bolus')
and p.st<=a.t0 and p.en>greatest(a.admit,a.t0-interval 24 hour) and p.st<p.en group by p.id;
-- Merge overlapping ventilation records before calculating observed duration after the index and after hour 12.
create temp table ventilation_time as
with vv as (
select v.id,greatest(v.start_mv,a.t0) as st,least(v.stop_mv,a.exit_icu) as en,a.t0
from vent v join idx a on v.id=a.id where v.stop_mv>a.t0 and v.start_mv<a.exit_icu and v.stop_mv>v.start_mv
), step as (
select *,max(en) over(partition by id order by st,en rows between unbounded preceding and 1 preceding) prior_end from vv)
select id,sum(greatest(0,epoch(en-greatest(st,prior_end))/3600)) as vm,
sum(greatest(0,epoch(en-greatest(st,prior_end,t0+interval 12 hour))/3600)) as vm12 from step group by id;
create temp table features as
select a.id,a.svc,icudeath,hospdeath,coalesce(vm,0) vm,coalesce(vm12,0) vm12,
o.* exclude(id),b.* exclude(id),r.* exclude(id),g.* exclude(id),urine,
coalesce(pressor,false)::int as vaso,coalesce(pressor_seen,false)::int as vasovis,
case when pfinv<100 then 4 when pfinv<200 then 3 when pfmin<300 then 2 when pfmin<400 then 1 when pfmin is not null then 0 end as srsp,
case when pltlow<20 then 4 when pltlow<50 then 3 when pltlow<100 then 2 when pltlow<150 then 1 when pltlow is not null then 0 end as splt,
case when bili>=12 then 4 when bili>=6 then 3 when bili>=2 then 2 when bili>=1.2 then 1 when bili is not null then 0 end as sliv,
case when dopamine>15 or adr>.1 then 4 when dopamine>5 or adr>0 then 3 when dopamine>0 or dobu>0 then 2 when maplow<70 then 1 when maplow is not null then 0 end as scv,
case when crhigh>=5 or urine<200 then 4 when crhigh>=3.5 or urine<500 then 3 when crhigh>=2 then 2 when crhigh>=1.2 then 1 when crhigh is not null or urine is not null then 0 end as sren,
case when gcsmin<6 then 4 when gcsmin<10 then 3 when gcsmin<13 then 2 when gcsmin<15 then 1 when gcsmin=15 then 0 end as scns
from surgery a join adm using(id) left join obs o using(id) left join blood b using(id) left join resp r using(id) left join gcs g using(id)
left join renal using(id) left join active using(id) left join ventilation_time using(id);
|'''[1:-1]

FILES['analysis/core/eicu/cohort.sql'] = r'''|-- Adult stays and unit discharge, with no inference from later hospital deaths.
CREATE TEMP TABLE ep AS
SELECT patientunitstayid::INTEGER AS sid, hospitalid::INTEGER AS h,
       unitdischargeoffset::INTEGER AS stop_min,
       unitdischargestatus AS final_status
FROM e_patient
WHERE CASE WHEN age='> 89' THEN 90 ELSE try_cast(age AS INTEGER) END >= 18;

-- Use only the mapped fields and additional named delirium entries.
CREATE TEMP TABLE chart AS
SELECT patientunitstayid::INTEGER AS sid, nursingchartoffset::INTEGER AS t,
       nursingchartcelltypevallabel AS lbl, nursingchartcelltypevalname AS att,
       nursingchartvalue AS val
FROM e_nurseCharting
WHERE nursingchartcelltypevalname IN ('Sedation Scale','Sedation Score','Delirium Scale','Delirium Score')
   OR (nursingchartcelltypevallabel='RASS' AND nursingchartcelltypevalname='Value')
   OR regexp_matches(nursingchartcelltypevallabel,'(cam|deliri)','i')
   OR regexp_matches(nursingchartcelltypevalname,'(cam|deliri)','i');

-- Retain historical scale-first mapping. Audit ambiguous chart minutes separately.
CREATE TEMP TABLE mapped AS
WITH f AS (
 SELECT sid,t,
 bool_or(att='Sedation Scale' AND val='RASS') AS rass_scale,
 min(try_cast(val AS INTEGER)) FILTER(att='Sedation Score') AS low_score,
 max(try_cast(val AS INTEGER)) FILTER(att='Sedation Score') AS high_score,
 min(try_cast(val AS INTEGER)) FILTER(lbl='RASS' AND att='Value') AS direct_low,
 max(try_cast(val AS INTEGER)) FILTER(lbl='RASS' AND att='Value') AS direct_high,
 bool_or(att='Delirium Scale' AND val='CAM-ICU') AS cam_scale,
 bool_or(att='Delirium Score' AND val='Yes') AS pos,
 bool_or(att='Delirium Score' AND val='No') AS neg,
 bool_or(att='Delirium Score' AND val='N/A') AS na,
 bool_or(regexp_matches(lbl||' '||att,'(cam|deliri)','i')) AS named
 FROM chart JOIN ep USING(sid) WHERE t BETWEEN 0 AND stop_min GROUP BY 1,2
)
SELECT sid,t,
 CASE WHEN rass_scale AND low_score=high_score THEN low_score
      WHEN direct_low=direct_high THEN direct_low END AS score,
 coalesce(rass_scale AND (low_score!=high_score OR low_score!=direct_low),false) OR
       coalesce(direct_low!=direct_high,false) AS rass_conflict,
 coalesce(cam_scale,false) AS cam,
 coalesce(cam_scale AND pos AND neg,false) AS cam_conflict,
 coalesce(cam_scale AND pos AND NOT neg,false) AS yes_cam,
 coalesce(cam_scale AND neg AND NOT pos,false) AS no_cam,
 coalesce(cam_scale AND na,false) AS unable,
 coalesce(named,false) AS named
FROM f;

DROP TABLE chart;

-- Eligibility is determined among all adult stays before assessing transitions.
CREATE TEMP TABLE sites AS
SELECT h FROM mapped JOIN ep USING(sid)
WHERE yes_cam OR no_cam GROUP BY h HAVING count(DISTINCT sid)>=50;

CREATE TEMP TABLE first_rise AS
WITH x AS (
 SELECT sid,t,score,lag(t) OVER w AS prev,lag(score) OVER w AS last_score
 FROM mapped WHERE score BETWEEN -5 AND 4
 WINDOW w AS (PARTITION BY sid ORDER BY t)
), y AS (
 SELECT sid,t AS t0,score
 FROM x WHERE score>=-3 AND last_score<=-4 AND t-prev<=360
 QUALIFY row_number() OVER(PARTITION BY sid ORDER BY t)=1
)
SELECT y.*,h,stop_min,final_status,stop_min-t0 AS followup,
 CASE WHEN score=-3 THEN 'minus3' ELSE 'higher' END AS depth
FROM y JOIN ep USING(sid) JOIN sites USING(h);

-- Restrict hospitals, not stays, to those with at least one complete transition.
CREATE TEMP TABLE active_sites AS
SELECT DISTINCT h FROM first_rise WHERE followup>=720;

|'''[1:-1]

FILES['analysis/core/eicu/endpoints.sql'] = r'''|-- The index-minute split and the competing-event times are common to both endpoints.
CREATE TEMP TABLE observed AS
SELECT a.*,
       bool_or(t=t0 AND yes_cam) AS at_yes,
       bool_or(t=t0 AND no_cam) AS at_no,
       bool_or(t=t0 AND unable) AS at_na,
       bool_or(t=t0 AND named) AS at_named,
       bool_or(named) AS any_named,
       bool_or(cam_conflict) AS any_conflict,
       bool_or((yes_cam OR no_cam) AND unable) AS valid_and_na,
       bool_or(rass_conflict) AS any_rass_conflict,
       min(t-t0) FILTER (t>t0 AND yes_cam) AS a_pos,
       min(t-t0) FILTER (t>t0 AND no_cam) AS a_neg,
       min(t-t0) FILTER (t>t0 AND yes_cam AND b.score BETWEEN -2 AND 4) AS b_pos,
       min(t-t0) FILTER (t>t0 AND no_cam AND b.score BETWEEN -2 AND 4) AS b_neg,
       min(t-t0) FILTER (t>t0 AND unable) AS na_time,
       min(t-t0) FILTER (t>t0 AND b.score BETWEEN -5 AND -4) AS deep_time
FROM first_rise a JOIN active_sites USING(h) JOIN mapped b USING(sid)
WHERE b.t BETWEEN a.t0 AND a.t0+720
GROUP BY ALL;

CREATE TEMP TABLE paths AS
WITH times AS (
 SELECT *,
        CASE WHEN at_yes THEN 'yes' WHEN at_no THEN 'no'
             WHEN at_na THEN 'na' ELSE 'absent' END AS origin,
        least(a_pos,a_neg) AS valid_a,
        least(b_pos,b_neg) AS valid_b,
        CASE WHEN final_status='Expired' AND followup<=720 THEN followup END AS death_time,
        CASE WHEN final_status IS DISTINCT FROM 'Expired' AND followup<720 THEN followup END AS exit_time
 FROM observed
), first_times AS (
 SELECT *,
        least(death_time,exit_time,deep_time,valid_a) AS minute_a,
        least(death_time,exit_time,deep_time,valid_b) AS minute_b
 FROM times
)
SELECT *,
       origin IN ('na','absent') AND followup>0 AS landmark,
       CASE WHEN death_time=minute_a THEN 'death'
            WHEN exit_time=minute_a THEN 'transfer'
            WHEN deep_time=minute_a THEN 'deeper'
            WHEN a_pos=minute_a THEN 'positive'
            WHEN a_neg=minute_a THEN 'negative'
            WHEN at_na OR na_time IS NOT NULL THEN 'uta_only'
            ELSE 'unmapped' END AS outcome_a,
       CASE WHEN death_time=minute_b THEN 'death'
            WHEN exit_time=minute_b THEN 'transfer'
            WHEN deep_time=minute_b THEN 'deeper'
            WHEN b_pos=minute_b THEN 'positive'
            WHEN b_neg=minute_b THEN 'negative'
            WHEN valid_a IS NOT NULL THEN 'unqualified'
            WHEN at_na OR na_time IS NOT NULL THEN 'uta_only'
            ELSE 'unmapped' END AS outcome_b
FROM first_times;
|'''[1:-1]

FILES['analysis/core/eicu/recompute.py'] = r'''|"""Summarize two post-transition CAM-ICU definitions in eICU-CRD 2.0."""
import argparse
import hashlib
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent
MASK = "suppressed"


def verify_inputs(directory):
    """Compare the two compressed sources to the local distribution manifest."""
    manifest = (directory / "SHA256SUMS.txt").read_text(encoding="utf-8-sig")
    required = ("patient.csv.gz", "nurseCharting.csv.gz")
    for file in required:
        digest = hashlib.sha256()
        with (directory / file).open("rb") as source:
            for block in iter(lambda: source.read(1048576), b""):
                digest.update(block)
        if [digest.hexdigest(), file] not in [line.split() for line in manifest.splitlines()]:
            raise ValueError("Input checksum mismatch for " + file)
    print("Verified both eICU source checksums")


def connect(memory="1.5GB", threads=3):
    import duckdb
    db = duckdb.connect(":memory:", config={
        "threads": threads, "memory_limit": memory, "temp_directory": "",
        "preserve_insertion_order": False})
    db.execute("SET enable_progress_bar=false")
    return db


def load(db, directory):
    for table in ("patient", "nurseCharting"):
        src = directory / (table + ".csv.gz")
        if not src.is_file():
            raise FileNotFoundError("Missing " + src.name)
        path = src.resolve().as_posix().replace("'", "''")
        db.execute(f"""CREATE VIEW e_{table} AS
            SELECT * FROM read_csv('{path}', all_varchar=true, header=true, sample_size=1000)""")


def prepare(db):
    for name in ("cohort.sql", "endpoints.sql"):
        db.execute((HERE / name).read_text(encoding="utf-8-sig"))


def rows(db, statement):
    cur = db.execute(statement)
    cols = [col[0] for col in cur.description]
    if len(cols) != len(set(cols)):
        raise ValueError("Duplicate column names")
    return [dict(zip(cols, values)) for values in cur.fetchall()]


def suppress(row):
    return {k: MASK if type(v) is int and 0 < v < 11 else v for k, v in row.items()}


def summarize(db):
    out = {}
    selection = rows(db, """
    WITH valid AS (
        SELECT DISTINCT h, sid FROM ep JOIN mapped USING(sid) WHERE yes_cam OR no_cam
    )
    SELECT (SELECT count(DISTINCT h) FROM ep) AS adult_sites,
           (SELECT count(*) FROM ep) AS adult_stays,
           (SELECT count(DISTINCT h) FROM valid) AS mapped_sites,
           (SELECT count(*) FROM valid) AS mapped_stays,
           (SELECT count(*) FROM sites) AS threshold_sites,
           (SELECT count(*) FROM valid JOIN sites USING(h)) AS threshold_mapped_stays,
           (SELECT count(*) FROM active_sites) AS contributing,
           (SELECT count(*) FROM paths WHERE followup>=720) AS complete,
           (SELECT count(*) FROM paths) AS transitions,
           (SELECT count(*) FROM paths WHERE landmark) AS at_risk
    """)[0]
    out["selection"] = suppress(selection)
    by_depth = "(SELECT *, unnest(['all', depth]) AS stratum FROM paths)"
    origin = rows(db, f"""
    SELECT stratum, count(*) AS n, count(DISTINCT h) AS sites,
           countif(origin IN ('yes','no')) AS valid,
           countif(origin='yes') AS positive, countif(origin='no') AS negative,
           countif(origin='na') AS uta, countif(origin='absent') AS unmapped,
           countif(followup=0 AND origin IN ('na','absent')) AS end_at_zero,
           countif(landmark) AS landmark
    FROM {by_depth} GROUP BY 1 ORDER BY 1""")
    out["origin"] = [suppress(r) for r in origin]
    for endpoint in ("A", "B"):
        col = "outcome_" + endpoint.lower()
        result = rows(db, f"""
        SELECT stratum, count(*) AS n, count(DISTINCT h) AS sites,
               countif({col} IN ('positive','negative')) AS valid,
               countif({col}='positive') AS positive,
               countif({col}='negative') AS negative,
               countif({col}='deeper') AS deeper,
               countif({col}='death') AS death,
               countif({col}='transfer') AS transfer,
               countif({col}='uta_only') AS uta_only,
               countif({col}='unmapped') AS unmapped,
               countif({col}='unqualified') AS unqualified
        FROM {by_depth} WHERE landmark GROUP BY 1 ORDER BY 1""")
        out[endpoint] = [suppress(r) for r in result]
    qc = rows(db, """
    SELECT countif(any_conflict) AS discordant_cam,
           countif(valid_and_na) AS concurrent_uta,
           countif(any_rass_conflict) AS discordant_rass,
           countif(final_status IS NULL AND followup<720) AS uncertain_exit,
           countif(origin='absent' AND at_named) AS zero_unmapped_named,
           countif(landmark AND valid_a=deep_time) AS a_deep_tie,
           countif(landmark AND valid_b=deep_time) AS b_deep_tie,
           countif(landmark AND outcome_a='unmapped' AND any_named) AS unmapped_named,
           countif(landmark AND outcome_b IN ('positive','negative')
                   AND valid_b>valid_a) AS qualified_later,
           countif(landmark AND outcome_b IN ('positive','negative')
                   AND outcome_a NOT IN ('positive','negative')) AS inconsistent_valid,
           countif(landmark AND outcome_a IN ('uta_only','unmapped')
                   AND outcome_a<>outcome_b) AS inconsistent_missing
    FROM paths""")[0]
    out["quality"] = suppress(qc)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", required=True, type=Path,
                    help="Licensed eICU-CRD 2.0 directory")
    ap.add_argument("--output", required=True, type=Path,
                    help="New aggregate JSON destination")
    ap.add_argument("--memory", default="1.5GB")
    ap.add_argument("--threads", type=int, default=3)
    ap.add_argument("--verify-inputs", action="store_true",
                    help="Check the two source files against the local SHA256SUMS.txt")
    args = ap.parse_args()
    if args.output.exists():
        raise FileExistsError("Use a new output path")
    started = time.monotonic()
    if args.verify_inputs:
        verify_inputs(args.data)
    db = connect(args.memory, args.threads)
    try:
        load(db, args.data)
        prepare(db)
        results = summarize(db)
    finally:
        db.close()
    with args.output.open("x", encoding="utf8", newline="\n") as f:
        json.dump(results, f, indent=2, sort_keys=True)
        f.write("\n")
    print(f"Aggregate tables saved in {time.monotonic()-started:.1f} seconds")


if __name__ == "__main__":
    main()
|'''[1:-1]

FILES['analysis/core/eicu/synthetic_test.py'] = r'''|"""Synthetic first-event tests. Use --sql for the full DuckDB mapping test."""
import argparse


# follow-up, unit death, same-minute records (offset, RASS, CAM), expected A and B
CASES = [
    (900, False, [(0, -3, "Yes"), (1, 0, "No")], "excluded", "excluded"),
    (900, False, [(0, 0, "No")], "excluded", "excluded"),
    (900, False, [(0, -3, "N/A")], "uta_only", "uta_only"),
    (900, False, [(0, -3, None)], "unmapped", "unmapped"),
    (900, False, [(5, -3, "Yes"), (10, -2, "No")], "positive", "negative"),
    (900, False, [(60, None, "No")], "negative", "unqualified"),
    (900, False, [(15, -3, "Yes"), (19, -4, None)], "positive", "deeper"),
    (900, False, [(1, -5, "Yes"), (2, -2, "Yes")], "deeper", "deeper"),
    (13, True, [(13, -4, "Yes")], "death", "death"),
    (13, False, [(13, -4, "No")], "transfer", "transfer"),
    (720, True, [(720, -2, "No")], "death", "death"),
    (720, False, [(720, 4, "Yes")], "positive", "positive"),
    (721, False, [(721, -2, "Yes")], "unmapped", "unmapped"),
    (0, False, [(0, -2, "N/A")], "excluded", "excluded"),
    (137, False, [(1, -3, "No"), (137, -2, "Yes")], "negative", "transfer"),
    (888, True, [(1, None, "N/A"), (2, -2, "No")], "negative", "negative"),
    (720, False, [(7, -3, "Yes"), (50, -1, "N/A")], "positive", "unqualified"),
    (888, True, [(2, None, "N/A"), (222, -4, None)], "deeper", "deeper"),
]


def require(test, reason):
    if not test:
        raise ValueError(reason)


def reference(stop, death, records, strict):
    if stop <= 0 or any(t == 0 and value in ("Yes", "No") for t, _, value in records):
        return "excluded"
    unqualified = False
    na = False
    calendar = {minute: (score, result) for minute, score, result in records}
    for t in range(min(stop, 720) + 1):
        if t == stop and (death or stop < 720):
            return "death" if death else "transfer"
        score, result = calendar.get(t, (None, None))
        if t and score in (-5, -4):
            return "deeper"
        if t and result in ("Yes", "No"):
            if not strict or (score is not None and -2 <= score <= 4):
                return "positive" if result == "Yes" else "negative"
            unqualified = True
        na |= result == "N/A"
    if unqualified:
        return "unqualified"
    return "uta_only" if na else "unmapped"


def test_reference():
    for number, (stop, death, records, a, b) in enumerate(CASES):
        pair = tuple(reference(stop, death, records, strict) for strict in (False, True))
        require(pair == (a, b), f"Synthetic reference case {number}")
    print(f"PASS  {len(CASES)} synthetic reference cases")


def test_sql():
    from recompute import connect, prepare, summarize, suppress
    db = connect(threads=1)
    db.execute("""CREATE TABLE e_patient(patientunitstayid INTEGER, hospitalid INTEGER,
                unitdischargeoffset INTEGER, unitdischargestatus VARCHAR, age VARCHAR);
                CREATE TABLE e_nurseCharting(patientunitstayid INTEGER, nursingchartoffset INTEGER,
                nursingchartcelltypevallabel VARCHAR, nursingchartcelltypevalname VARCHAR,
                nursingchartvalue VARCHAR)""")
    stays = []
    chart = []

    def add(sid, t, score, value):
        if score is not None:
            if sid % 2:
                chart.append((sid, t, "RASS", "Value", str(score)))
            else:
                chart.extend([(sid, t, "Sedation", "Sedation Scale", "RASS"),
                              (sid, t, "Sedation", "Sedation Score", str(score))])
        if value is not None:
            chart.extend([(sid, t, "Delirium", "Delirium Scale", "CAM-ICU"),
                          (sid, t, "Delirium", "Delirium Score", value)])

    for sid, (stop, death, records, a, b) in enumerate(CASES):
        stays.append((sid, 1, 400 + stop, "Expired" if death else "Alive", "> 89"))
        add(sid, 40, -4, None)
        if not any(t == 0 for t, _, _ in records):
            add(sid, 400, -2, None)
        for t, score, value in records:
            add(sid, 400 + t, score, value)
    for h, count in [(1, 50), (2, 49), (3, 50)]:
        for index in range(count):
            sid = 100*h + index
            stays.append((sid, h, 1000, "Alive", "18"))
            add(sid, 0, None, "No")
            add(sid, 10, None, "No")
            if h == 2 or (h == 3 and index == 0):
                add(sid, 0, -4, None)
                add(sid, 350, -3, None)
    for sid, age, initial in [(400, "17", 40), (401, "87", 39)]:
        stays.append((sid, 1, 2000, "Alive", age))
        add(sid, initial, -4, None)
        add(sid, 400, -3, None)
    # An unpaired score must not turn the 49-stay site into a qualifying site.
    stays.append((402, 2, 2000, "Alive", "22"))
    chart.append((402, 10, "Delirium", "Delirium Score", "Yes"))
    chart.append((402, 11, "Delirium", "Delirium Scale", "CAM-ICU"))
    db.executemany("INSERT INTO e_patient VALUES (?,?,?,?,?)", stays)
    db.executemany("INSERT INTO e_nurseCharting VALUES (?,?,?,?,?)", chart)
    prepare(db)
    require(db.execute("SELECT count(*) FROM sites").fetchone()[0] == 2, "Site threshold")
    require(db.execute("SELECT count(*) FROM active_sites").fetchone()[0] == 1, "Site frame")
    pairs = db.execute("""SELECT CASE WHEN landmark THEN outcome_a ELSE 'excluded' END,
                         CASE WHEN landmark THEN outcome_b ELSE 'excluded' END
                         FROM paths ORDER BY sid""").fetchall()
    require(pairs == [case[-2:] for case in CASES], "Synthetic SQL outcomes")
    require(summarize(db)["selection"]["transitions"] == len(CASES), "Synthetic stays")
    require(suppress({"a": 0, "b": 10, "c": 11}) == {"a": 0, "b": "suppressed", "c": 11},
            "Small-cell suppression")
    db.close()
    print("PASS  DuckDB cohort, paired fields, site thresholds, ties and endpoints")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sql", action="store_true")
    args = parser.parse_args()
    test_reference()
    if args.sql:
        test_sql()
|'''[1:-1]

FILES['analysis/core/main/census.py'] = r'''|"""Compute aggregate cohort, medication, check and follow-up evidence."""
import numpy as np
import pandas as pd
from fitting import data,write
from model import CAUSE,DRUGS,GROUPS,baseline,train,influence,cluster,set_depth,prob,ci

def hide(n):return '<11' if 0<n<11 else int(n)
def counts(*nums):return [hide(x) for x in nums]
def groups(d):
    return [('both',d),('minus3',d[d.score==-3]),('lighter',d[d.score>=-2])]
def quant(x):
    return [float(y) for y in np.quantile(x.dropna().values,[.25,.5,.75])] if x.notna().sum()>=11 else []
def summary(x):
    return [float(x.mean()),float(x.std()),*quant(x)]
def aj(g,en):
    when=g['h'+en].fillna(np.inf).values
    status=g['e'+en].values
    event=when<=12
    vals,idx=np.unique(when[event],return_inverse=True)
    table=np.column_stack([np.bincount(idx,weights=(status[event]==c).astype(int)) for c in CAUSE])
    num=len(g)
    before=num-np.r_[0,table.sum(1).cumsum()[:-1]]
    survival=np.cumprod(1-table.sum(1)/before)
    cif=np.cumsum(np.r_[1,survival[:-1]][:,None]*table/before[:,None],axis=0)
    values=np.round(cif*num).astype(int)
    if not np.allclose(values,table.cumsum(0)):raise ArithmeticError('AJ check')
    out=[]
    for hour in np.arange(13):
        j=np.searchsorted(vals,hour,'right')
        p,n,r,d,x=values[j-1] if j else np.zeros(5,dtype=int)
        out.append([int(hour),*counts(num,(when>=hour).sum(),p+n,p,n,r,d,x,(when>hour).sum())])
    return out

def medication(d):
    out={}
    for label,g in groups(d):
        rows=[]
        for k in [*DRUGS,'midaz','loraz','fent','hydro','morph','cis','vec','roc','anymed','extra']:
            on=g[k+'_on'].astype(bool);end=g[k+'_stop2'].astype(bool);push=g[k+'_noncont2'].astype(bool)
            both=g[k+'_inf2'].astype(bool)
            if not (both==(on|end)).all():raise ValueError('Inconsistent medication class')
            rows.append([k,*counts(len(g),on.sum(),(end&~on).sum(),end.sum(),both.sum(),push.sum(),(push&~both).sum(),(push|both).sum())])
        out[label]=rows
    return out

def follow(g,when,hbase):
    # ICU death wins ties. Exact administrative boundary without death is complete.
    hdeath=g.hd.fillna(1e6)
    discharge=g.he
    x=when.fillna(1e6)
    valid=(x<hdeath)&((x<discharge)|((x==discharge)&(x==48)))&(x<=48)
    hit=x[valid]
    ok=[int((hit<=end).sum()) for end in (12,24,36,48)]
    death=((hdeath<=discharge)&(hdeath<=48)&~valid).sum()
    exit=((discharge<hdeath)&(discharge<48)&~valid).sum()
    notyet=len(g)-death-exit-valid.sum()
    half=int(np.ceil(len(g)/2))
    return {'sizes':counts(len(g),*ok,death,exit,notyet),'among_observed':quant(hit),
            'delay':quant((x-hbase)[valid]),'cif50':float(hit.sort_values().iloc[half-1]) if len(hit)>=half else 'NR'}

def extension(d):
    results={}
    for origin in ['deep','blank']:
        for key,g in groups(d[d.ea==origin]):
            early=((g.h48<=12)&(g.h48<g.he)&(g.hd.isna()|(g.h48<g.hd)))
            post=g[(~early)&(g.he>12)&(g.hd.isna()|(g.hd>12))]
            still=g[(g.he>12)&(g.hd.isna()|(g.hd>12))]
            results[origin+'_'+key]={
                'initial':follow(g,g.h48,0),
                'after_return':follow(g,g.hpost,g.hdeep.fillna(0)),
                'post12_any':follow(g,g.hnext,12),
                'post12_inicu':follow(still,still.hnext,12),
                'post12_unresolved':follow(post,post.hnext,12),
                'B_all':follow(g,g.hb48,0),
                'ties_and_earlies':counts((g.h48==g.hdeep).sum(),early.sum(),len(g)-early.sum()-len(post),len(post))}
    return results

def conditional(d,v):
    # Standardize to the population of observed, eligible visits. No latent visit imputation.
    g=v.loc[v.observed&v.before_departure&(v.current_score>=-3)].merge(d,on='id',validate='many_to_one')
    x,labels=baseline(g)
    variables=[x]
    for a in [np.ceil(g.h/2).clip(1,6),g.num.clip(1,4)]:
        variables.append(pd.get_dummies(a,drop_first=True,dtype=float).values)
    y=np.column_stack([g.val==s for s in ('Positive','Negative','UTA')]).astype(float)
    res={}
    for tag in ('time','current'):
        if tag=='current':
            variables.append(pd.get_dummies(g.current_score.clip(-3,1),drop_first=True,dtype=float).values)
        z=np.column_stack(variables)
        b,h,r,diag=train(z,y)
        contrasts=np.array([[1,1,0],[1,0,0],[0,1,0],[0,0,1],[-1,-1,-1]])
        def pred(depth):
            zz=set_depth(z,labels,depth)
            p=prob(zz,b)[:,:3]
            pv=p@contrasts.T
            grad=np.vstack([(((row-pv[:,j:j+1])*p).T@zz).ravel()/len(z) for j,row in enumerate(contrasts)])
            pv[:,-1]+=1
            return pv,grad
        p1,g1=pred(1)
        p0,g0=pred(0)
        diff=p1-p0
        phi=influence(z,h,r,g1-g0,np.arange(len(g)),len(g))+(diff-diff.mean(0))/len(g)
        f=cluster(g,phi)
        res[tag]=dict(diagnostics=diag,estimates={k:[float(p1[:,j].mean()),float(p0[:,j].mean()),*ci(diff[:,j].mean(),f[j])] for j,k in enumerate(('valid','positive','negative','uta','blank'))})
    return res

def observation(d,v):
    out={'density':[],'condition':[],'weighted':[],'timebins':[]}
    for label,sub in groups(d):
        for win in ['risk','whole']:
            g=v[v.id.isin(sub.id)&v.before_departure]
            if win=='risk':g=g[g.observed]
            num=g.groupby('id').size().reindex(sub.id,fill_value=0)
            t=g.groupby('id').h.min()
            obs=sub.ha.fillna(12) if win=='risk' else sub[['he','hd']].min(axis=1).clip(upper=12)
            out['density'].append(dict(depth=label,window=win,sizes=counts(len(sub),len(g),len(t),*((num==k).sum() for k in range(5)),(num>=5).sum()),
              obs_hours=float(obs.sum()),per12=float(len(g)/obs.sum()*12),n_quant=quant(num),first=quant(t),
              median_cif=float(t.sort_values().iloc[int(np.ceil(len(sub)/2))-1]) if len(t)>=np.ceil(len(sub)/2) else 'NR'))
            good=g[g.before_departure&(g.current_score>=-3)]
            def row(w):
                return counts(w.id.nunique(),len(w),*(int((w.val==a).sum()) for a in ('Positive','Negative','UTA','blank')),
                       int(w.val.isin(['Positive','Negative']).sum()))
            for k,w in [('all',good),('current_minus3',good[good.current_score==-3]),('current_lighter',good[good.current_score>=-2]),
                      ('first_available',good[good.num==1]),('first_four',good[good.h<=4])]:
                out['condition'].append([label,win,k,*row(w)])
            for j in range(1,7):
                active=good[(good.h>2*(j-1))&(good.h<=j*2)]
                out['timebins'].append([label,win,j*2,*row(active)])
            equal=good.assign(ok=good.val.isin(['Positive','Negative'])).groupby('id').ok.mean()
            out['weighted'].append([label,win,len(equal),float(equal.mean())])
    out['adjusted']=conditional(d,v)
    return out

def run(db,out):
    df,d=data(db)
    base=db.execute('select * from cm where lo<=2022 order by id').df()
    visits=db.execute('select * from visits order by id,h').df()
    if not len(base) or db.execute("select count(*) from cam where nvalues<>1 or val not in ('Positive','Negative','UTA')").fetchone()[0]:raise ValueError('Conflict or cohort error')
    m={'flow':[],'baseline':{},'outcomes':{},'AJ':{},'reclass':{},'pairs':[], 'meds':medication(d),'drug_counts':[]}
    m['eligible']=list(db.execute("""select (select count(*) from stay),(select count(*) from recovery),
        count(*),countif(lo>2022), countif(lo>2022 and lm),countif(lo<=2022),countif(lo<=2022 and lm) from cm""").fetchone())
    m['eligible'][3:5]=counts(*m['eligible'][3:5])
    for k,g in groups(base):
        m['flow'].append([k,*counts(len(g),g.s.nunique(),(g.z=='Positive').sum(),(g.z=='Negative').sum(),(g.z=='UTA').sum(),(g.z=='blank').sum(),g.lm.sum())])
    for k,g in groups(d):
        counts1={'stays':len(g),'people':g.s.nunique(),'female':(g.gender=='F').sum(),'prev5':(g.prev_score==-5).sum(),
              'mv':g.mv_final.sum(),'uta0':(g.z=='UTA').sum(),'neuro':g.neuro.sum(),'aphasia':(g.aph24|g.aphdx).sum(),'nmb6':g.nmb6.sum(),
              'cvicu':g.unit.str.contains('CVICU').sum(),**{z:(g.band==z).sum() for z in sorted(d.band.unique())}}
        m['baseline'][k]={**{u:hide(v) for u,v in counts1.items()},**{u:summary(g[u]) for u in ('age','prev_gap','icu_hours')}}
        for endpoint in ['a','b']:
            ev=g['e'+endpoint]
            m['outcomes'][endpoint+'_'+k]=counts(len(g),ev.isin(CAUSE[:2]).sum(),*[(ev==u).sum() for u in (*CAUSE,'uta','blank','unqualified')])
            m['AJ'][endpoint+'_'+k]=aj(g,endpoint)
        for j in GROUPS:
            xx=g[g.group==j]
            m['drug_counts'].append([k,j,*counts(len(xx),*(xx['e'+en].isin(CAUSE[:2]).sum() for en in ['a','b']),
              (xx.ea=='positive').sum(),(xx.ea=='deep').sum(),(xx.eb=='positive').sum(),(xx.eb=='deep').sum())])
        a=g[g.ea.isin(CAUSE[:2])]
        m['pairs'].append([k,*counts(len(a),a.r_at_a.notna().sum(),(a.entry_a==a.entry_r).sum(),
                   (a.r_at_a==-3).sum(),(a.r_at_a>=-2).sum(),(a.r_at_a.isna()).sum(),
                   ((a.r_at_a==-3)&(a.ea=='positive')).sum(),((a.r_at_a>=-2)&(a.ea=='positive')).sum(),
                   ((a.r_at_a.isna())&(a.ea=='positive')).sum())])
        m['reclass'][k]=[]
        for j,w in [('any',a),('positive',a[a.ea=='positive']),('negative',a[a.ea=='negative']),('minus3',a[a.r_at_a==-3])]:
            same=(w.r_at_a>=-2)
            later=(~same)&w.eb.isin(CAUSE[:2])
            m['reclass'][k].append([j,*counts(len(w),same.sum(),later.sum(),(later&(w.eb=='positive')).sum(),
                 (later&(w.eb=='negative')).sum(),(w.eb=='deep').sum(),w.eb.isin(['death','exit']).sum(),
                 (w.eb=='unqualified').sum())])
    write(out,'cohort',m)
    write(out,'extended',extension(d))
    write(out,'visits',observation(d,visits))
    print('Denominators, visits and follow-up complete.')

|'''[1:-1]

FILES['analysis/core/main/derive.sql'] = r'''|CREATE OR REPLACE TEMP TABLE cam AS
SELECT a.id,c.t, min(c.entered) AS entry, min(c.v) AS val, count(distinct c.v) as nvalues,
       r.score AS rnow,r.sr
FROM recovery a JOIN ce c ON c.id=a.id AND c.i=228332
AND c.t BETWEEN a.t0 AND least(a.exit_icu,a.t0+interval 48 hour)
LEFT JOIN rass r ON r.id=c.id AND r.t=c.t
WHERE a.lo>=2014
GROUP BY 1,2,6,7;

CREATE OR REPLACE TEMP TABLE measures AS
WITH f AS (
SELECT a.id,bool_or(c.i=226732 AND c.t>=a.t0-interval 6 hour AND trim(c.v)='Endotracheal tube') AS tube6,
bool_or(c.i IN (223902,228414) AND regexp_matches(lower(c.v),'aphasi|dysphasi')) AS speech
FROM recovery a JOIN ce c ON c.id=a.id AND c.t BETWEEN greatest(a.admit,a.t0-interval 24 hour) AND a.t0
WHERE a.lo>=2014 GROUP BY 1),
v AS (SELECT DISTINCT a.id FROM recovery a JOIN vent v ON a.id=v.id AND a.t0>=v.start_mv AND a.t0<v.stop_mv),
n AS (SELECT DISTINCT a.id FROM recovery a JOIN nmb v ON a.id=v.id AND a.t0 BETWEEN v.drug_start AND v.drug_end +interval 6 hour),
r AS (SELECT a.id,min(s.t) filter(where s.score<=-4 and s.t<=a.t0+interval 12 hour) AS deeper,
       count(s.t) filter(where s.t<=a.t0+interval 12 hour) AS r12
FROM recovery a LEFT JOIN rass s ON a.id=s.id AND s.t>a.t0 AND s.t<=least(a.exit_icu,a.t0+interval 12 hour)
WHERE a.lo>=2014 GROUP BY 1),
c AS (SELECT a.id, max(val) filter(where c.t=a.t0) as zero_status,
min(c.t) filter(where c.t>a.t0 and val IN ('Positive','Negative')) as first48,
min(c.t) filter(where c.t>a.t0+interval 12 hour and val IN ('Positive','Negative')) as after12,
min(c.t) filter(where c.t>a.t0 and c.t<=a.t0+interval 12 hour and val IN ('Positive','Negative') and c.rnow>=-2) as bvalid,
min(c.t) filter(where c.t<=a.t0+interval 12 hour and val='UTA') as uta
FROM recovery a LEFT JOIN cam c ON c.id=a.id WHERE a.lo>=2014 GROUP BY 1)
SELECT a.*,r.deeper,r.r12,c.first48,c.after12,c.bvalid,c.uta,coalesce(c.zero_status,'blank') as z,
case when first48<=t0+interval 12 hour then first48 end as avalid,
v.id is not null OR coalesce(f.tube6,false) as mv_final,
n.id is not null as nmb6,coalesce(f.speech,false) as aph24,
contains(lower(unit),'neuro') AS neuro,
epoch(t0-prev_t)/3600 as prev_gap,epoch(t0-admit)/3600 as icu_hours,
case when died between t0 and least(exit_icu,t0+interval 48 hour) then died end as died48
FROM recovery a join r using(id) join c using(id)
LEFT JOIN v using(id) LEFT JOIN n using(id) LEFT JOIN f using(id) WHERE a.lo>=2014;

CREATE OR REPLACE TEMP TABLE cm AS
WITH g AS (SELECT *,least(avalid,death,early,deeper) as atime,least(bvalid,death,early,deeper) as btime
FROM measures)
SELECT g.*,
  coalesce(z not in ('Negative','Positive') and coalesce(atime>t0,true),false) as lm,
  case when atime=death then 'death' when atime=early then 'exit' when atime=deeper then 'deep'
       when atime=avalid then lower(x.val) when uta is not null then 'uta' else 'blank' end as ea,
  case when btime=death then 'death' when btime=early then 'exit' when btime=deeper then 'deep'
       when btime=bvalid then lower(y.val) when avalid is not null then 'unqualified' when uta is not null then 'uta' else 'blank' end as eb,
  x.rnow as r_at_a,x.entry as entry_a,x.sr as entry_r,y.rnow as r_at_b,
  epoch(atime-t0)/3600 as ha,epoch(btime-t0)/3600 as hb,
  epoch(first48-t0)/3600 as h48,epoch(after12-t0)/3600 as hnext,
  epoch(died48-t0)/3600 as hd,epoch(exit_icu-t0)/3600 as he,
  epoch(deeper-t0)/3600 as hdeep
FROM g LEFT JOIN cam x ON x.id=g.id and x.t=g.avalid LEFT JOIN cam y ON y.id=g.id and y.t=g.bvalid;

CREATE OR REPLACE TEMP TABLE visits AS
SELECT c.id,epoch(r.t-c.t0)/3600 as h,r.score as current_score,
coalesce(x.val,'blank') as val,
r.t<=coalesce(c.atime,c.t0+interval 12 hour) as observed,
(r.t<least(c.early,c.death) OR least(c.early,c.death) is null) as before_departure,
(r.sr=x.entry) as samestore,
row_number() over(partition by c.id order by r.t) as num
FROM cm c JOIN rass r ON c.id=r.id and r.t>c.t0 and r.t<=least(c.exit_icu,c.t0+interval 12 hour)
LEFT JOIN cam x ON x.id=r.id and x.t=r.t
WHERE c.lo<=2022 AND c.lm;

|'''[1:-1]

FILES['analysis/core/main/fitting.py'] = r'''|"""Prespecified primary and sensitivity fits. Save aggregate estimates only."""
from model import fit,pair,group
import json,time
from pathlib import Path
def write(out,name,x):
    (Path(out)/(name+'.json')).write_text(json.dumps(x,indent=1,allow_nan=False),encoding='utf8')
def data(db):
    df=db.execute('select * from landmarks order by id').df()
    df['group']=group(df)
    d=df[df.lo<=2022].reset_index(drop=True)
    if not 0 < d.s.nunique() <= len(d) <= len(df):raise ValueError('Population audit failed')
    return df,d
def run(db,out):
    df,d=data(db)
    results={}
    a,fa=fit(d,split=True)
    b,fb=fit(d,'b')
    prev,fprev=fit(df,drugs='base',split=True)
    priorB,fpb=fit(df,'b',drugs='base')
    results.update(A=a,B=b,paired=pair(a,b,fa,fb),legacy=prev,legacyB=priorB,
                   legacy_pair=pair(prev,priorB,fprev,fpb))
    write(out,'models',results)
    print('primary done',flush=True)
    for name,cohort,spec in [
        ('base',d,dict(drugs='base')),
        ('retained',df,{}),
        ('A1',d,dict(step=1)),('A4',d,dict(step=4)),
        ('B1',d,dict(endpoint='b',step=1)),('B4',d,dict(endpoint='b',step=4)),
        ('eraA',d,dict(interaction='era')),('eraB',d,dict(endpoint='b',interaction='era')),
        ('eraWeak',d,dict(interaction='era',ridge=.1)),
        ('drugA',d,dict(interaction='drug')),('drugB',d,dict(endpoint='b',interaction='drug')),
        ('infusion',d,dict(drugs='binary')),('no_push',d,dict(drugs='continuous')),
        ('stronger',d,dict(ridge=2)),('weaker',d,dict(ridge=.1)),
        ('no_uta',d.loc[d.z=='blank'],{}),('first',d.sort_values(['s','admit']).drop_duplicates('s'),{}),
        ('no_flags',d.loc[~(d.neuro|d.aphdx|d.aph24|d.nmb6)],{}),
        ('no_bolus_flag',d.assign(**{k+'_on':d[k+'_pure_on'] for k in ('prop','dex','benzo','opioid','nmba')}),{}),
        ('interrupted',d.assign(**{k+'_stop2':d[k+'_pause_stop2'] for k in ('prop','dex','benzo','opioid','nmba')}),{})
    ]:
        start=time.time()
        results[name]=fit(cohort,**spec)[0]
        write(out,'models',results)
        print(name,'seconds',round(time.time()-start,2),flush=True)

|'''[1:-1]

FILES['analysis/core/main/followup.sql'] = r'''|CREATE OR REPLACE TEMP TABLE landmarks AS
WITH extra AS (
SELECT a.id,
 min(c.t) filter(where c.t>coalesce(a.deeper,a.t0) and c.val in ('Positive','Negative')) as after_deep,
 min(c.t) filter(where c.t>a.t0 and c.val in ('Positive','Negative') and c.rnow>=-2) as b48,
 min(c.t) filter(where c.t>a.t0+interval 12 hour and c.val in ('Positive','Negative') and c.rnow>=-2) as bnext
FROM cm a LEFT JOIN cam c USING(id) WHERE a.lm group by 1)
SELECT a.*,m.* exclude(id),epoch(after_deep-a.t0)/3600 as hpost,epoch(b48-a.t0)/3600 as hb48,epoch(bnext-a.t0)/3600 as hbnext
FROM cm a JOIN extra USING(id) JOIN meds m USING(id) WHERE a.lm;
|'''[1:-1]

FILES['analysis/core/main/model.py'] = r'''|"""Discrete competing hazards, marginal standardization and patient influence functions."""
import numpy as np
import pandas as pd
from scipy.special import softmax,logsumexp
from scipy.stats import chi2
from scipy.linalg import solve
CAUSE=('positive','negative','deep','death','exit')
GROUPS=('prop','dex','benzo','combo','none')
DRUGS=('prop','dex','benzo','opioid','nmba')

def group(d):
    a=d[[k+'_inf2' for k in DRUGS[:3]]].to_numpy()
    return np.select([a.sum(1)>1,a[:,0]>0,a[:,1]>0,a[:,2]>0],['combo','prop','dex','benzo'],default='none')

def baseline(d,drugs='full',interaction=''):
    x={'intercept':np.ones(len(d)),'minus3':(d.score==-3).to_numpy()*1.,'age10':(d.age-65)/10,
       'female':(d.gender=='F')*1.,'prev5':(d.prev_score==-5)*1.,'spacing':(d.prev_gap-2)/2,
       'log_stay':np.log1p(d.icu_hours)-3,'mv':d.mv_final*1.,'block6':d.nmb6*1.}
    units=d.unit.str.extract(r'\(([^)]+)\)',expand=False).fillna('other').where(~d.neuro,'neuro')
    units=units.where(units.map(units.value_counts())>=100,'other')
    for k,s in [('unit',units),('era',d.band)]:
        for v in sorted(s.unique())[1:]:
            x[k+'_'+v]=(s==v)*1.
    if drugs!='base':
        for k in DRUGS:
            if drugs=='binary': x[k+'_recent']=d[k+'_inf2']
            else:
                x[k+'_on']=d[k+'_on']
                x[k+'_stopped_only']=(d[k+'_stop2']>0)&(d[k+'_on']==0)
                if drugs=='full':x[k+'_other']=d[k+'_noncont2']
    if interaction=='era':
        for el in [z for z in x if z.startswith('era_')]:
            for u in [z for z in x if z.startswith('unit_')]:
                x[u+'*'+el]=x[u]*x[el]
            x['depth:'+el]=x[el]*x['minus3']
    elif interaction=='drug':
        for k in GROUPS[:-1]:
            x['group_'+k]=(d.group==k)*1.
            x['depth:group_'+k]=x['group_'+k]*x['minus3']
    cols=[k for k,v in x.items() if k=='intercept' or np.ptp(np.asarray(v,dtype=float))>0]
    return np.column_stack([x[k] for k in cols]).astype(float),cols

def set_depth(x,names,depth):
    z=x.copy()
    z[:,1]=depth
    for j,k in enumerate(names):
        if k.startswith('depth:'):z[:,j]=depth*z[:,names.index(k[6:])]
    return z

def interval(x,k,nk):
    time=np.eye(nk)[np.broadcast_to(k,len(x)),1:]
    return np.column_stack([x,time,time*x[:,1:2]])

def prob(a,b):
    return softmax(np.column_stack([a@b.T,np.zeros(len(a))]),axis=1)

def train(a,y,ridge=.5):
    # The unpenalized intercept matches the overall event count for each cause.
    w=np.full((y.shape[1],a.shape[1]),float(ridge));w[:,0]=0.
    b=np.zeros_like(w)
    counts=y.sum(0)
    if min(counts)<1 or sum(counts)>=len(y):raise ValueError('Insufficient observed outcomes')
    b[:,0]=np.log(counts/(len(y)-counts.sum()))
    def loss(b):
        z=a@b.T
        return logsumexp(np.column_stack([z,np.zeros(len(z))]),axis=1).sum()-(z*y).sum()+.5*(w*b*b).sum()
    def hess(p):
        h=np.empty((b.size,b.size));k=a.shape[1]
        for i in range(len(b)):
            for j in range(i+1):
                block=a.T@(a*(p[:,j]*((i==j)-p[:,i]))[:,None])
                h[i*k:i*k+k,j*k:j*k+k]=block
                if i!=j:h[j*k:j*k+k,i*k:i*k+k]=block.T
        h.flat[::b.size+1]+=w.ravel()
        return h
    for it in range(45):
        p=prob(a,b)[:,:-1]
        u=(p-y).T@a+w*b
        score=float(abs(u).max())
        h=hess(p)
        if score<1e-5:break
        delta=solve(h,u.ravel(),assume_a='pos').reshape(b.shape)
        alpha=1.
        old=loss(b)
        while alpha>1e-7 and loss(b-alpha*delta)>old-1e-4*alpha*(delta*u).sum()+1e-9:alpha/=2
        b-=alpha*delta
    else:raise RuntimeError('No convergence')
    return b,h,y-p,dict(steps=it+1,score=score,terms=int(a.shape[1]),ridge=ridge,observations=len(a))

def influence(a,h,res,grad,obs,n):
    v=solve(h,grad.T,assume_a='pos').T
    z=[]
    for g in v:
        row=((a@g.reshape(res.shape[1],-1).T)*res).sum(1)
        z.append(np.bincount(obs,weights=row,minlength=n))
    return np.array(z).T

def cluster(d,phi):
    ids=np.unique(d.s.to_numpy(),return_inverse=True)[1]
    return np.array([np.bincount(ids,weights=r) for r in phi.T])

def ci(est,phi):
    se=float(np.linalg.norm(phi))
    return [float(x) for x in (est,se,est-1.95996398454*se,est+1.95996398454*se)]

def wald(beta,phi):
    cov=phi@phi.T
    df=int(np.linalg.matrix_rank(cov))
    w=float(beta@np.linalg.pinv(cov)@beta)
    return [w,df,float(chi2.sf(w,df))]

def pred(x,b,kmax,split=None,until=None):
    # Evaluate both cumulative risks and gradients by a backward recurrence.
    n=len(x)
    survival=np.ones(n)
    hist=[]
    for k in range(kmax if until is None else until):
        a=interval(x,k,kmax)
        p=prob(a,b)
        q=prob(a,split)[:,0] if split is not None else None
        hist.append((a,p,survival.copy(),q))
        survival*=p[:,-1]
    nj=6+int(split is not None)
    w=np.vstack([[1,1,0,0,0],np.eye(5)])
    risks=np.zeros((n,nj))
    deriv=np.zeros((nj,b.size))
    der2=np.zeros((nj,b.shape[1]))
    for a,p,s,q in reversed(hist):
        risks[:,:6]=p[:,:5]@w.T+p[:,5:6]*risks[:,:6]
        if q is not None:
            risks[:,6]=p[:,0]*q+p[:,5]*risks[:,6]
            der2[6]+=(s*p[:,0]*q*(1-q))@a/n
        for j in range(nj):
            direct=w[j] if j<6 else q[:,None]*w[1]
            local=(direct-risks[:,j:j+1])*p[:,:5]*s[:,None]
            deriv[j]+=(local.T@a).ravel()/n
    return risks,deriv,der2

def fit(d,endpoint='a',step=2,drugs='full',interaction='',split=False,ridge=.5,through=None):
    d=d.reset_index(drop=True)
    n=len(d)
    x,names=baseline(d,drugs,interaction)
    nk=12//step
    if through is not None and (not 0<through<=12 or through%step):
        raise ValueError('Requested time is not a positive interval boundary.')
    until=None if through is None else through//step
    times=d['h'+endpoint].fillna(12).to_numpy()
    obs,k=np.where(times[:,None]>np.arange(0,12,step))
    a=interval(x[obs],k,nk)
    events=d['e'+endpoint]
    ok=times[obs]<=(k+1)*step
    y=np.column_stack([(events.to_numpy()[obs]==c)&ok for c in CAUSE]).astype(float)
    if int(y.sum())!=events.isin(CAUSE).sum():raise ValueError('Mismatch in discrete events')
    b,h,res,diagnostic=train(a,y,ridge)
    sb=None
    if split:
        ip=y[:,0]==1
        level=(d.r_at_a.to_numpy()[obs[ip]]==-3).astype(float)[:,None]
        sb,sh,sres,sd=train(a[ip],level,ridge)
        diagnostic['split']=sd
    labels=['valid',*CAUSE]+(['positive_at_minus3'] if split else [])
    def estimate(idx):
        sub=x[idx]
        p1,g1,l1=pred(set_depth(sub,names,1),b,nk,sb,until)
        p0,g0,l0=pred(set_depth(sub,names,0),b,nk,sb,until)
        dif=p1-p0
        phi=influence(a,h,res,g1-g0,obs,n)
        if sb is not None:phi+=influence(a[ip],sh,sres,l1-l0,obs[ip],n)
        phi[idx]+=(dif-dif.mean(0))/len(sub)
        f=cluster(d,phi)
        z={name:[float(p1[:,j].mean()),float(p0[:,j].mean()),*ci(dif[:,j].mean(),f[j])] for j,name in enumerate(labels)}
        if split:
            z['positive_other']=[z['positive'][i]-z['positive_at_minus3'][i] for i in range(2)]+ci((dif[:,1]-dif[:,6]).mean(),f[1]-f[6])
        return dict(n=len(sub),minus3=int(sub[:,1].sum()),estimates=z),f
    ans=dict(step=step,endpoint=endpoint,adjustment=drugs,interaction=interaction,baseline=names,diagnostics=diagnostic)
    ans['overall'],f=estimate(np.ones(n,dtype=bool))
    if interaction:
        by=d.band if interaction=='era' else d.group
        values=sorted(by.unique()) if interaction=='era' else GROUPS
        ans['strata']={};effects=[];ifsets=[]
        for value in values:
            rec,p=estimate((by==value).to_numpy())
            ans['strata'][value]=rec
            effects.append([rec['estimates'][z][2] for z in labels])
            ifsets.append(p)
        dif=np.array(effects)[1:]-np.array(effects)[:1]
        phis=np.array(ifsets)[1:]-np.array(ifsets)[:1]
        ans['rd_heterogeneity']={key:wald(dif[:,j],phis[:,j]) for j,key in enumerate(labels[:4])}
        slots=[i for i,name in enumerate(names) if name.startswith('depth:')]
        tests={}
        for j in range(3):
            z=np.eye(b.size)[np.array(slots)+j*b.shape[1]]
            tests[CAUSE[j]]=wald(b[j,slots],cluster(d,influence(a,h,res,z,obs,n)))
        ans['logit_interaction']=tests
    return ans,f

def pair(a,b,fa,fb):
    ra=a['overall']['estimates'];rb=b['overall']['estimates']
    out={}
    for name in ('valid','positive','negative','deep'):
        j=['valid',*CAUSE].index(name)
        out[name]=ci(ra[name][2]-rb[name][2],fa[j]-fb[j])
    den=ra['positive'][2]
    num=ra['positive_at_minus3'][2]
    out['component_ratio']=ci(num/den,(fa[6]-num/den*fa[1])/den)
    num=out['positive'][0]
    out['change_ratio']=ci(num/den,(fa[1]-fb[1]-num/den*fa[1])/den)
    return out

|'''[1:-1]

FILES['analysis/core/main/scan.py'] = r'''|"""In-memory source extraction for the lighter-sedation assessment audit."""
import argparse
from pathlib import Path
import time
HERE=Path(__file__).resolve().parent
def prepare(root,threads=3,memory='2GB'):
    import duckdb
    db=duckdb.connect(':memory:',config={'memory_limit':memory,'threads':threads,'preserve_insertion_order':False,'temp_directory':''})
    db.execute('SET enable_progress_bar=false')
    for part,tables in [('icu','chartevents icustays d_items procedureevents inputevents'),('hosp','patients admissions diagnoses_icd')]:
        for name in tables.split():
            path=(root /part/(name+'.csv.gz')).as_posix().replace("'","''")
            db.execute(f"""create view m_{name} as select * from read_csv('{path}', all_varchar=true,header=true,delim=',',quote='"',escape='"',sample_size=1000)""")
    for q in (HERE/'source.sql').read_text('utf8').split(';'):
        if q.strip():
            db.execute(q)
            print('Ready:',q.strip().splitlines()[0][:55],flush=True)
    return db

def main():
    import fitting,census
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',required=True,type=Path,help='MIMIC-IV 3.1 folder containing icu and hosp')
    ap.add_argument('--output',required=True,type=Path,help='New or empty local directory for aggregate results')
    ap.add_argument('--threads',default=4,type=int)
    ap.add_argument('--memory',default='2200MB')
    args=ap.parse_args()
    out=args.output
    out.mkdir(exist_ok=True,parents=True)
    if any(out.iterdir()):ap.error('Use an empty output directory.')
    med=HERE.parent/'med'/'medication.sql'

    with prepare(args.root,args.threads,args.memory) as db:
        for path in (HERE/'derive.sql',med,HERE/'followup.sql'):
            db.execute(path.read_text('utf-8-sig'))
            print('Completed',path.name,flush=True)
        census.run(db,out)
        fitting.run(db,out)
        import stress
        stress.run(db,out)

if __name__=='__main__':main()

|'''[1:-1]

FILES['analysis/core/main/source.sql'] = r'''|CREATE TEMP TABLE ce AS
SELECT stay_id::integer AS id, charttime::timestamp AS t, storetime::timestamp AS entered, itemid::integer AS i, value AS v,try_cast(valuenum as real) AS n
FROM m_chartevents WHERE itemid IN ('228096','228332','223902','228414','226732');

CREATE TEMP TABLE diag AS
SELECT hadm_id::int AS hadm, bool_or(icd_code='U071' and icd_version='10') as covid,
bool_or((icd_code='R4701' or regexp_matches(icd_code,'^I69[0-9]20')) AND icd_version='10' or icd_code='7843' AND icd_version='9') as aphdx
FROM m_diagnoses_icd WHERE icd_code IN ('U071','R4701','7843') OR regexp_matches(icd_code,'^I69[0-9]20') group by 1;

CREATE TEMP TABLE stay AS
SELECT stay_id::int id, k.subject_id::int s,k.intime::timestamp AS admit,k.outtime::timestamp AS exit_icu,
first_careunit AS unit, anchor_year_group AS era,
left(anchor_year_group,4)::int+year(k.intime::timestamp)-anchor_year::int AS lo,
anchor_age::int+year(k.intime::timestamp)-anchor_year::int AS age,gender, a.deathtime::timestamp AS died,
coalesce(covid,false) as covid, coalesce(aphdx,false) as aphdx
FROM m_icustays k JOIN m_patients p ON k.subject_id=p.subject_id JOIN m_admissions a ON a.hadm_id=k.hadm_id
LEFT JOIN diag ON diag.hadm=k.hadm_id::int
WHERE anchor_age::int+year(k.intime::timestamp)-anchor_year::int>=18 AND k.intime::timestamp<k.outtime::timestamp;

CREATE TEMP TABLE vent AS
SELECT stay_id::int id,starttime::timestamp AS start_mv,endtime::timestamp AS stop_mv
FROM m_procedureevents WHERE itemid='225792' AND statusdescription<>'Rewritten';

CREATE TEMP TABLE nmb AS
SELECT stay_id::int id,starttime::timestamp AS drug_start,endtime::timestamp AS drug_end
FROM m_inputevents WHERE itemid IN ('221555','222062','229233') AND statusdescription<>'Rewritten' and amount::double>0;

CREATE OR REPLACE TEMP TABLE rass AS
SELECT id,t,min(n) AS score,min(entered) as sr
FROM ce WHERE i=228096 AND n BETWEEN -5 AND 4 GROUP BY 1,2 HAVING min(n)=max(n);

CREATE OR REPLACE TEMP TABLE recovery AS
WITH z AS (
SELECT a.*,t AS t0,sr,score,lag(t) OVER w AS prev_t,lag(score) OVER w AS prev_score,
lead(t) OVER w AS next_t,lead(score) OVER w AS next_score
FROM rass r JOIN stay a USING(id) WHERE r.t BETWEEN a.admit AND a.exit_icu
WINDOW w AS (PARTITION BY id ORDER BY t))
SELECT *, exit_icu>=t0+interval 12 hour AS fullwin,
CASE WHEN lo>=2020 THEN '2020+' WHEN lo>=2017 THEN '2017-19' WHEN lo>=2014 THEN '2014-16' ELSE 'earlier' END AS band,
CASE WHEN next_t IS NULL OR next_t>t0+interval 4 hour THEN 'no_repeat'
WHEN next_score>=-3 THEN 'held' ELSE 'fell' END AS repeat4,
CASE WHEN died BETWEEN t0 AND least(exit_icu,t0+interval 12 hour) THEN died END AS death,
CASE WHEN exit_icu<t0+interval 12 hour THEN exit_icu END AS early
FROM z WHERE prev_score<=-4 AND score>=-3 AND t0-prev_t<=interval 6 hour
QUALIFY row_number() OVER(PARTITION BY id ORDER BY t0)=1;

|'''[1:-1]

FILES['analysis/core/main/stress.py'] = r'''|"""Additional checks for the pre-cleaning subset, active infusions and observation patterns."""
import numpy as np
import pandas as pd
from census import extension,conditional,groups,medication,counts
from model import fit,group,cluster,ci,DRUGS,GROUPS,train,baseline,prob,set_depth,influence
from fitting import data,write

def rates(d,v):
    # Correlated numerator and denominator, including patients spanning both groups.
    ans={}
    for window in ('risk','whole'):
        observed=v[v.before_departure]
        if window=='risk':observed=observed[observed.observed]
        exposure=(d.ha.fillna(12) if window=='risk' else d[['he','hd']].min(axis=1).clip(upper=12)).to_numpy()
        score=d.score.to_numpy()
        checks=observed.groupby('id').size().reindex(d.id,fill_value=0).to_numpy()
        if not (exposure>0).all():raise ValueError('Nonpositive follow-up')
        metric=[]
        # Count at-risk visits and condition on actual RASS separately.
        for metric_key,num,den in [
                ('per12',12*checks,exposure),
                ('any',100*(checks>0),np.ones(len(checks))),
                ('within2',100*d.id.isin(observed.loc[observed.h<=2,'id']).astype(float).to_numpy(),np.ones(len(checks))),
                ('within4',100*d.id.isin(observed.loc[observed.h<=4,'id']).astype(float).to_numpy(),np.ones(len(checks)))]:
            val=[];phi=[]
            for flag in [score==-3,score>=-2]:
                ratio=num[flag].sum()/den[flag].sum()
                val.append(float(ratio))
                phi.append(flag*(num-ratio*den)/den[flag].sum())
            f=cluster(d,(phi[0]-phi[1])[:,None])[0]
            metric.append([metric_key,*val,*ci(val[0]-val[1],f)])
        ans[window]=metric
    return ans

def reassessment(d,v):
    # Any observed reassessment through t hours, before or at the first A event.
    # No competing outcome is treated as missing or independent censoring.
    first=v.loc[v.before_departure&v.observed].groupby('id').h.min()
    clock=first.reindex(d.id,fill_value=np.inf).to_numpy()
    x,labels=baseline(d)
    ans={}
    for h in (2,4,12):
        y=(clock<=h).astype(float)[:,None]
        b,info,res,diag=train(x,y)
        def margins(a):
            z=set_depth(x,labels,a)
            p=prob(z,b)[:,0]
            return p, (p*(1-p))@z/len(d)
        p1,g1=margins(1)
        p0,g0=margins(0)
        diff=p1-p0
        phi=influence(x,info,res,(g1-g0)[None,:],np.arange(len(d)),len(d))
        phi[:,0]+=(diff-diff.mean())/len(d)
        f=cluster(d,phi)[0]
        ans[str(h)]=dict(diagnostics=diag,probabilities=[float(p1.mean()),float(p0.mean()),*ci(diff.mean(),f)],
                         counts=counts(*[y[flag].sum() for flag in [d.score==-3,d.score>=-2]]))
    return ans

def run(db,out):
    df,d=data(db)
    v=db.execute('select * from visits order by id,h').df()
    full=db.execute('select a.id, a.score,a.lm, m.* exclude(id) from cm a join meds m using(id) where a.lo<=2022 order by id').df()
    if full.empty or full.id.nunique()!=len(full) or not full.lm.any():raise ValueError('Population mismatch')
    baseline={}
    for k,g in [('all',full),('zero',full[~full.lm]),('risk',full[full.lm])]:
        baseline[k]={lab:rows[:5] for lab,rows in medication(g).items() if lab!='both'}
    legacy={k:x for k,x in extension(df).items() if k in ('deep_both','blank_both')}
    del legacy['blank_both']['after_return']
    checks={'first':conditional(d,v[v.num==1]),'whole':conditional(d,v.assign(observed=True))}
    # Reclassify active infusions separately from recent cessation and bolus doses.
    active=d.copy()
    active['group']=group(d.assign(**{k+'_inf2':d[k+'_on'] for k in DRUGS[:3]}))
    model={k:fit(active,endpoint=k.lower(),interaction='drug')[0] for k in ['A','B']}
    # The 12 h estimates without year cleaning are evaluated with the complete drug adjustment for both endpoints.
    retained_b=fit(df,endpoint='b')[0]
    before=db.execute("""select count(*),countif(z in ('Positive','Negative')), countif(z='UTA'),
    countif(z='blank'),countif(lm) from cm""").fetchone()
    # Every exposure group contains both arrival depths.
    for k in GROUPS:
        if min((active.loc[active.group==k,'score']==-3).value_counts())<11:raise ValueError('Sparse subgroup')
    selection=counts(*before)
    early={}
    for h in (2,4,12):
        main=fit(d,through=h)[0]
        early[str(h)]={'estimates':main['overall']['estimates'],'diagnostics':main['diagnostics']}
    z=dict(original_flow=selection,legacy=legacy,active=model,visits=checks,density=rates(d,v),
           coverage=baseline,retained_b=retained_b,early=early,monitor=reassessment(d,v))
    write(out,'stress',z)
    print('Additional aggregate checks complete.',flush=True)

|'''[1:-1]

FILES['analysis/core/main/synthetic_test.py'] = r'''|"""Check time boundaries, event precedence and standardized risks on fictitious data.

Run with python -B core/main/synthetic_test.py. The SQL tests use an in-memory
database. No local cohort, medication extract, network or result file is used.
"""
from datetime import datetime, timedelta
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

import model
from census import follow


HERE = Path(__file__).resolve().parent
HOUR = 3600


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def populate(db):
    """Build text columns matching the source views in scan.py."""
    origin = datetime(2150, 1, 2)

    def ts(seconds):
        return str(origin + timedelta(seconds=seconds))

    def table(name, columns, rows):
        names = columns.split()
        fields = ", ".join(col + " VARCHAR" for col in names)
        db.execute(f"CREATE TEMP TABLE m_{name} ({fields})")
        db.executemany(f"INSERT INTO m_{name} VALUES ({','.join('?' for _ in names)})", rows)

    ids = range(1, 27)
    exit_at = {6: 3, 7: 3, 8: 12, 10: 48, 18: 0, 19: 48, 24: 3}
    death_at = {6: 3, 17: 0, 19: 48, 23: 12}
    table("patients", "subject_id anchor_age anchor_year anchor_year_group gender",
          [(i, 17 if i == 25 else 55, 2150, "2011 - 2013" if i == 26 else "2017 - 2019", "F")
           for i in ids])
    table("admissions", "hadm_id deathtime",
          [(i, ts(death_at[i] * HOUR) if i in death_at else None) for i in ids])
    table("diagnoses_icd", "hadm_id icd_code icd_version", [(3, "U071", 10)])
    table("icustays", "subject_id hadm_id stay_id first_careunit intime outtime",
          [(i, i, i, "Test (ICU)", ts(-8 * HOUR),
            ts(12 * HOUR - 1 if i == 21 else exit_at.get(i, 60) * HOUR)) for i in ids])
    table("procedureevents", "stay_id itemid starttime endtime statusdescription",
          [(2, 225792, ts(-HOUR), ts(HOUR), "FinishedRunning")])
    table("inputevents", "stay_id itemid starttime endtime amount statusdescription",
          [(3, 221555, ts(-7 * HOUR), ts(-6 * HOUR), 1, "FinishedRunning")])
    chart = []

    def visit(i, seconds, score=None, cam=None):
        t = ts(seconds)
        stored = ts(seconds + 120)
        if score is not None:
            chart.append((i, t, stored, 228096, "score", score))
        if cam is not None:
            chart.append((i, t, stored, 228332, cam, None))

    for i in ids:
        gap = 6 * HOUR + int(i == 14) if i in (13, 14) else 2 * HOUR
        visit(i, -gap, -5)
        visit(i, 0, -3 if i % 2 else -2, {1: "Positive", 2: "UTA"}.get(i))
    visit(2, 1, -2, "Negative")
    visit(3, 2 * HOUR, -3, "Positive")
    visit(3, 4 * HOUR, -2, "Negative")
    visit(4, 2 * HOUR, cam="Positive")
    for i in (5, 6, 7):
        visit(i, 3 * HOUR, -4, "Negative")
    visit(5, 5 * HOUR, -2, "Positive")
    visit(8, 12 * HOUR, -2, "Negative")
    visit(9, 12 * HOUR + 1, -2, "Positive")
    visit(10, 48 * HOUR, -2, "Positive")
    visit(11, 48 * HOUR + 1, -2, "Negative")
    visit(12, 2 * HOUR, -2, "UTA")
    visit(15, 2 * HOUR, -5, "Positive")
    visit(16, HOUR, -3, "Positive")
    visit(16, 3 * HOUR, -5)
    visit(16, 4 * HOUR, -2, "Negative")
    visit(19, 48 * HOUR, -2, "Negative")
    visit(20, 2 * HOUR, -3, "Negative")
    visit(20, 2 * HOUR + 1, -2, "Positive")
    visit(21, 12 * HOUR, -2, "Positive")
    visit(22, 2 * HOUR - 1, -2)
    visit(22, 2 * HOUR, cam="Positive")
    visit(23, 12 * HOUR, -2, "Negative")
    visit(24, 3 * HOUR, -2, "Positive")
    table("chartevents", "stay_id charttime storetime itemid value valuenum", chart)


def test_sql():
    with duckdb.connect(":memory:") as db:
        populate(db)
        for script in ("source.sql", "derive.sql"):
            db.execute((HERE / script).read_text(encoding="utf-8"))
        # The extension only needs one medication-table row per index stay.
        db.execute("CREATE TEMP TABLE meds AS SELECT id, 0 AS test_flag FROM cm")
        db.execute((HERE / "followup.sql").read_text(encoding="utf-8"))
        cm = db.execute("SELECT * FROM cm").df().set_index("id")
        d = db.execute("SELECT * FROM landmarks").df().set_index("id")
        v = db.execute("SELECT * FROM visits ORDER BY id,h").df()

    require(cm.index.is_unique and set(cm.index) == set(range(1, 24 + 1)) - {14},
            "age, era, six-hour gap and first qualifying transition")
    require(d.index.is_unique and set(d.index) == set(cm.index) - {1, 17, 18},
            "same-time valid result, death and departure excluded")
    require(cm.loc[1, "z"] == "Positive" and d.loc[2, "z"] == "UTA", "index status")
    require(d.loc[13, "prev_gap"] == 6 and d.loc[3, "nmb6"] and d.loc[2, "mv_final"],
            "inclusive six-hour lookback and current ventilation")
    expected = {
        2: ("negative", "negative"), 3: ("positive", "negative"),
        4: ("positive", "unqualified"), 5: ("deep", "deep"),
        6: ("death", "death"), 7: ("exit", "exit"),
        8: ("negative", "negative"), 9: ("blank", "blank"),
        10: ("blank", "blank"), 11: ("blank", "blank"),
        12: ("uta", "uta"), 13: ("blank", "blank"),
        15: ("deep", "deep"), 16: ("positive", "deep"),
        19: ("blank", "blank"), 20: ("negative", "positive"),
        21: ("exit", "exit"), 22: ("positive", "unqualified"),
        23: ("death", "death"), 24: ("exit", "exit"),
    }
    require(set(d.index) == set(expected), "common A/B landmark population")
    for i, outcome in expected.items():
        require(tuple(d.loc[i, ["ea", "eb"]]) == outcome, f"event priority in example {i}")
    np.testing.assert_allclose(d.loc[[2, 3, 8, 16, 20], ["ha", "hb"]].to_numpy(dtype=float),
                               [[1 / HOUR] * 2, [2, 4], [12, 12], [1, 3], [2, 2 + 1 / HOUR]])
    require(d.loc[5, "h48"] == 3 and d.loc[5, "hpost"] == d.loc[5, "hb48"] == 5
            and pd.isna(d.loc[15, "hpost"]), "strictly after return to deep sedation")
    require(pd.isna(d.loc[8, "hnext"]) and d.loc[9, "hnext"] == 12 + 1 / HOUR
            and d.loc[10, "hbnext"] == 48 and d.loc[[11, 21], "h48"].isna().all(),
            "open 12-hour start, closed 48-hour end and ICU departure")
    require(v.loc[v.id == 3, "observed"].tolist() == [True, False]
            and v.loc[v.id == 3, "samestore"].all()
            and not v.loc[v.id.isin([6, 7, 23, 24]), "before_departure"].any(),
            "outcome-inclusive reassessment window and terminal ties")
    # Replicate fictitious rows so the aggregate masking rule does not obscure expectations.
    z = pd.concat([d.loc[[9, 10, 11, 19, 21]]] * 12, ignore_index=True)
    require(follow(z, z.h48, 0)["sizes"] == [60, 0, 12, 12, 24, 12, 12, 12],
            "valid assessment at 48 hours, death before discharge on ties")
    print("PASS  Synthetic SQL cohort, A/B event priority, visit and follow-up boundaries")


def test_saturated():
    """With only depth-by-period parameters, fitted risks recover empirical frequencies."""
    rng = np.random.default_rng(13)
    n = 1000
    codes = rng.integers(0, 7, size=n)
    times = rng.choice([.25, 1, 2, 2.1, 4, 6, 10, 11.8, 12], size=n)
    events = np.array([*model.CAUSE, "uta", "blank"])[codes]
    times[codes >= 5] = np.nan
    frame = pd.DataFrame(dict(s=np.arange(n) // 2, score=rng.choice([-3, -2], size=n),
                              age=65., gender="M", prev_score=-4., prev_gap=2.,
                              icu_hours=7., mv_final=True, nmb6=False, unit="(MICU)",
                              neuro=False, band="2017-19", ha=times, ea=events,
                              r_at_a=rng.choice([-3, -2], size=n)))
    restricted = frame.ea.isin(["positive", "negative"]) & frame.r_at_a.eq(-3)
    frame["eb"] = frame.ea.mask(restricted, "unqualified")
    frame["hb"] = frame.ha.mask(restricted)
    a, fa = model.fit(frame, drugs="base", ridge=1e-8, split=True)
    b, fb = model.fit(frame, endpoint="b", drugs="base", ridge=1e-8)
    reference = {}
    for key, result, influence in (("a", a, fa), ("b", b, fb)):
        require(result["baseline"] == ["intercept", "minus3"], "saturated design")
        expected_periods = np.ceil(frame["h" + key].fillna(12) / 2).sum()
        require(result["diagnostics"]["observations"] == expected_periods, "period boundaries")
        e = frame["e" + key]
        indicators = {"valid": e.isin(model.CAUSE[:2]), **{c: e.eq(c) for c in model.CAUSE}}
        if key == "a":
            indicators["positive_at_minus3"] = e.eq("positive") & frame.r_at_a.eq(-3)
        reference[key] = {}
        for j, (name, y) in enumerate(indicators.items()):
            means = y.groupby(frame.score).mean()
            observed = [means[-3], means[-2], means[-3] - means[-2]]
            est = result["overall"]["estimates"][name]
            np.testing.assert_allclose(est[:3], observed, rtol=0, atol=1e-6)
            # Direct empirical influence of each stay, summed within repeated people.
            residual = (y - frame.score.map(means)) / frame.score.map(frame.score.value_counts())
            phi = (residual * np.where(frame.score.eq(-3), 1, -1)).groupby(frame.s).sum().to_numpy()
            reference[key][name] = phi
            np.testing.assert_allclose(influence[j], phi, rtol=0, atol=1e-7)
            np.testing.assert_allclose(est[3], np.linalg.norm(phi), rtol=0, atol=1e-6)
    paired = model.pair(a, b, fa, fb)
    for hour in (2,4,12):
        truncated=model.fit(frame,drugs="base",ridge=1e-8,through=hour)[0]
        for name in ("valid","positive","negative","deep"):
            flag=frame.ea.isin(model.CAUSE[:2]) if name=="valid" else frame.ea.eq(name)
            risk=(flag & frame.ha.le(hour)).groupby(frame.score).mean()
            expected=[risk[-3],risk[-2],risk[-3]-risk[-2]]
            np.testing.assert_allclose(truncated["overall"]["estimates"][name][:3],expected,rtol=0,atol=1e-6)
    print("PASS  Cumulative event margins at 2, 4 and 12 hours")
    for name in ("valid", "positive", "negative", "deep"):
        se = np.linalg.norm(reference["a"][name] - reference["b"][name])
        np.testing.assert_allclose(paired[name][1], se, rtol=0, atol=1e-6)
    print("PASS  Saturated risks, split positives, cluster influence and paired standard errors")


def test_gradients():
    """Independently evaluate the forward recurrence and directional derivatives."""
    rng = np.random.default_rng(498)
    n, k, steps = 47, 11, 6
    x = rng.normal(size=(n, k))
    x[:, 0], x[:, 1] = 1, rng.integers(2, size=n)
    b = rng.normal(0, .25, size=(5, k + 2 * (steps - 1)))
    c = rng.normal(0, .2, size=(1, b.shape[1]))
    risk, grad, split_grad = model.pred(x, b, steps, c)
    forward, survival = np.zeros_like(risk), np.ones(n)
    for i in range(steps):
        z = model.interval(x, i, steps)
        p, q = model.prob(z, b), model.prob(z, c)[:, 0]
        forward[:, 1:6] += survival[:, None] * p[:, :5]
        forward[:, 6] += survival * p[:, 0] * q
        survival *= p[:, 5]
    forward[:, 0] = forward[:, 1:3].sum(axis=1)
    np.testing.assert_allclose(forward, risk, rtol=0, atol=1e-12)
    np.testing.assert_allclose(risk[:, 1:6].sum(axis=1) + survival, 1, rtol=0, atol=1e-12)
    db, dc = rng.normal(size=b.shape), rng.normal(size=c.shape)
    h = 1e-5
    plus = model.pred(x, b + h * db, steps, c + h * dc)[0]
    minus = model.pred(x, b - h * db, steps, c - h * dc)[0]
    diff = (plus - minus).mean(axis=0) / (2 * h)
    np.testing.assert_allclose(grad @ db.ravel() + split_grad @ dc.ravel(), diff,
                               rtol=0, atol=1e-7)
    print("PASS  Forward risk recursion and finite-difference gradients")


def test():
    test_sql()
    test_saturated()
    test_gradients()


if __name__ == "__main__":
    test()
|'''[1:-1]

FILES['analysis/core/med/medication.sql'] = r'''|CREATE OR REPLACE TEMP TABLE meds AS
WITH drug_map(code,molecule,drug_class,primary_set) AS (
 VALUES
 ('222168','prop','prop',1),
 ('225150','dex','dex',1), ('229420','dex','dex',1),
 ('221668','midaz','benzo',1), ('221385','loraz','benzo',1),
 ('221744','fent','opioid',1), ('225942','fent','opioid',1), ('225972','fent','opioid',1),
 ('221833','hydro','opioid',1), ('225154','morph','opioid',1),
 ('221555','cis','nmba',1), ('222062','vec','nmba',1), ('229233','roc','nmba',1),
 ('221623','diaz','extra',0), ('221712','ket','extra',0), ('225156','pento','extra',0),
 ('225973','meper','extra',0), ('227520','methad','extra',0)
), checked AS (
 SELECT m.* FROM drug_map m JOIN m_d_items d ON m.code=d.itemid
 WHERE d.linksto='inputevents'
), src AS (
 SELECT e.stay_id::INTEGER AS id,e.itemid AS code,
 e.starttime::TIMESTAMP AS a,e.endtime::TIMESTAMP AS b,
 trim(e.statusdescription) AS status,
 trim(e.ordercategoryname) AS cat,trim(e.ordercategorydescription) AS mode_label,
 try_cast(e.amount AS DOUBLE) AS qty,try_cast(e.rate AS DOUBLE) AS flow
 FROM m_inputevents e
 WHERE e.itemid IN ('222168','225150','229420','221668','221385','221744','225942','225972',
 '221833','225154','221555','222062','229233','221623','221712','225156','225973','227520')
 AND trim(e.statusdescription) IN ('ChangeDose/Rate','Changed','Paused','Stopped','FinishedRunning','Bolus')
), eligible AS (
 SELECT r.id,r.t0,g.molecule,g.drug_class,g.primary_set,e.a,e.b,e.status,
 e.mode_label='Continuous Med' AND e.cat='01-Drips' AND e.flow>0 AND isfinite(e.flow)
 AND e.b>e.a AND e.b>=greatest(r.admit,r.t0-interval 2 hour) AS infusion,
 e.mode_label='Drug Push' AND e.cat='05-Med Bolus' AND e.a>=greatest(r.admit,r.t0-interval 2 hour) AS pushed
 FROM recovery r JOIN src e ON e.id=r.id JOIN checked g ON g.code=e.code
 WHERE e.qty>0 AND isfinite(e.qty) AND e.a<=r.t0 AND e.b>=e.a
 AND e.b>=greatest(r.admit,r.t0-interval 2 hour)
), blocks AS (
 SELECT id,t0,molecule,drug_class,primary_set,a,b,
 bool_or(status='Bolus') AS has_bolus,
 bool_or(status<>'Bolus') AS has_other,
 bool_or(status IN ('Stopped','Paused','FinishedRunning')) AS ended,
 bool_or(status IN ('Stopped','Paused')) AS interrupted
 FROM eligible WHERE infusion GROUP BY 1,2,3,4,5,6,7
), segments AS (
 SELECT h.*,
 NOT EXISTS (
   SELECT 1 FROM blocks k
   WHERE k.id=h.id AND k.molecule=h.molecule AND k.a<=h.b AND k.b>h.b
 ) AS terminal
 FROM blocks h
), flags AS (
 SELECT id,molecule,drug_class,primary_set,
 (a<=t0 AND b>t0)::INTEGER AS active,
 (terminal AND ended AND b BETWEEN t0-interval 2 hour AND t0)::INTEGER AS stopped,
 0 AS push,
 (has_bolus AND b>=t0-interval 2 hour)::INTEGER AS bolus,
 (a<=t0 AND b>t0 AND has_other)::INTEGER AS unambiguous,
 (terminal AND interrupted AND b BETWEEN t0-interval 2 hour AND t0)::INTEGER AS paused_stopped,
 (b BETWEEN t0-interval 2 hour AND t0)::INTEGER AS segment_end
 FROM segments
 UNION ALL
 SELECT id,molecule,drug_class,primary_set,0,0,1,0,0,0,0 FROM eligible WHERE pushed
), labelled AS (
 SELECT id,category,active,stopped,push,bolus,unambiguous,paused_stopped,segment_end
 FROM flags CROSS JOIN LATERAL (
 SELECT DISTINCT unnest([molecule,drug_class,CASE WHEN primary_set=1 THEN 'anymed' ELSE 'extra' END]) AS category
 ) x
)
SELECT r.id,
 coalesce(max(active) FILTER (category='prop'),0)::INTEGER AS prop_on,
 coalesce(max(stopped) FILTER (category='prop'),0)::INTEGER AS prop_stop2,
 coalesce(max(push) FILTER (category='prop'),0)::INTEGER AS prop_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='prop'),0)::INTEGER AS prop_inf2,
 coalesce(max(bolus) FILTER (category='prop'),0)::INTEGER AS prop_bolus2,
 coalesce(max(unambiguous) FILTER (category='prop'),0)::INTEGER AS prop_pure_on,
 coalesce(max(paused_stopped) FILTER (category='prop'),0)::INTEGER AS prop_pause_stop2,
 coalesce(max(segment_end) FILTER (category='prop'),0)::INTEGER AS prop_end2,
 coalesce(max(active) FILTER (category='dex'),0)::INTEGER AS dex_on,
 coalesce(max(stopped) FILTER (category='dex'),0)::INTEGER AS dex_stop2,
 coalesce(max(push) FILTER (category='dex'),0)::INTEGER AS dex_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='dex'),0)::INTEGER AS dex_inf2,
 coalesce(max(bolus) FILTER (category='dex'),0)::INTEGER AS dex_bolus2,
 coalesce(max(unambiguous) FILTER (category='dex'),0)::INTEGER AS dex_pure_on,
 coalesce(max(paused_stopped) FILTER (category='dex'),0)::INTEGER AS dex_pause_stop2,
 coalesce(max(segment_end) FILTER (category='dex'),0)::INTEGER AS dex_end2,
 coalesce(max(active) FILTER (category='benzo'),0)::INTEGER AS benzo_on,
 coalesce(max(stopped) FILTER (category='benzo'),0)::INTEGER AS benzo_stop2,
 coalesce(max(push) FILTER (category='benzo'),0)::INTEGER AS benzo_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='benzo'),0)::INTEGER AS benzo_inf2,
 coalesce(max(bolus) FILTER (category='benzo'),0)::INTEGER AS benzo_bolus2,
 coalesce(max(unambiguous) FILTER (category='benzo'),0)::INTEGER AS benzo_pure_on,
 coalesce(max(paused_stopped) FILTER (category='benzo'),0)::INTEGER AS benzo_pause_stop2,
 coalesce(max(segment_end) FILTER (category='benzo'),0)::INTEGER AS benzo_end2,
 coalesce(max(active) FILTER (category='opioid'),0)::INTEGER AS opioid_on,
 coalesce(max(stopped) FILTER (category='opioid'),0)::INTEGER AS opioid_stop2,
 coalesce(max(push) FILTER (category='opioid'),0)::INTEGER AS opioid_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='opioid'),0)::INTEGER AS opioid_inf2,
 coalesce(max(bolus) FILTER (category='opioid'),0)::INTEGER AS opioid_bolus2,
 coalesce(max(unambiguous) FILTER (category='opioid'),0)::INTEGER AS opioid_pure_on,
 coalesce(max(paused_stopped) FILTER (category='opioid'),0)::INTEGER AS opioid_pause_stop2,
 coalesce(max(segment_end) FILTER (category='opioid'),0)::INTEGER AS opioid_end2,
 coalesce(max(active) FILTER (category='nmba'),0)::INTEGER AS nmba_on,
 coalesce(max(stopped) FILTER (category='nmba'),0)::INTEGER AS nmba_stop2,
 coalesce(max(push) FILTER (category='nmba'),0)::INTEGER AS nmba_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='nmba'),0)::INTEGER AS nmba_inf2,
 coalesce(max(bolus) FILTER (category='nmba'),0)::INTEGER AS nmba_bolus2,
 coalesce(max(unambiguous) FILTER (category='nmba'),0)::INTEGER AS nmba_pure_on,
 coalesce(max(paused_stopped) FILTER (category='nmba'),0)::INTEGER AS nmba_pause_stop2,
 coalesce(max(segment_end) FILTER (category='nmba'),0)::INTEGER AS nmba_end2,
 coalesce(max(active) FILTER (category='midaz'),0)::INTEGER AS midaz_on,
 coalesce(max(stopped) FILTER (category='midaz'),0)::INTEGER AS midaz_stop2,
 coalesce(max(push) FILTER (category='midaz'),0)::INTEGER AS midaz_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='midaz'),0)::INTEGER AS midaz_inf2,
 coalesce(max(active) FILTER (category='loraz'),0)::INTEGER AS loraz_on,
 coalesce(max(stopped) FILTER (category='loraz'),0)::INTEGER AS loraz_stop2,
 coalesce(max(push) FILTER (category='loraz'),0)::INTEGER AS loraz_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='loraz'),0)::INTEGER AS loraz_inf2,
 coalesce(max(active) FILTER (category='fent'),0)::INTEGER AS fent_on,
 coalesce(max(stopped) FILTER (category='fent'),0)::INTEGER AS fent_stop2,
 coalesce(max(push) FILTER (category='fent'),0)::INTEGER AS fent_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='fent'),0)::INTEGER AS fent_inf2,
 coalesce(max(active) FILTER (category='hydro'),0)::INTEGER AS hydro_on,
 coalesce(max(stopped) FILTER (category='hydro'),0)::INTEGER AS hydro_stop2,
 coalesce(max(push) FILTER (category='hydro'),0)::INTEGER AS hydro_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='hydro'),0)::INTEGER AS hydro_inf2,
 coalesce(max(active) FILTER (category='morph'),0)::INTEGER AS morph_on,
 coalesce(max(stopped) FILTER (category='morph'),0)::INTEGER AS morph_stop2,
 coalesce(max(push) FILTER (category='morph'),0)::INTEGER AS morph_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='morph'),0)::INTEGER AS morph_inf2,
 coalesce(max(active) FILTER (category='cis'),0)::INTEGER AS cis_on,
 coalesce(max(stopped) FILTER (category='cis'),0)::INTEGER AS cis_stop2,
 coalesce(max(push) FILTER (category='cis'),0)::INTEGER AS cis_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='cis'),0)::INTEGER AS cis_inf2,
 coalesce(max(active) FILTER (category='vec'),0)::INTEGER AS vec_on,
 coalesce(max(stopped) FILTER (category='vec'),0)::INTEGER AS vec_stop2,
 coalesce(max(push) FILTER (category='vec'),0)::INTEGER AS vec_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='vec'),0)::INTEGER AS vec_inf2,
 coalesce(max(active) FILTER (category='roc'),0)::INTEGER AS roc_on,
 coalesce(max(stopped) FILTER (category='roc'),0)::INTEGER AS roc_stop2,
 coalesce(max(push) FILTER (category='roc'),0)::INTEGER AS roc_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='roc'),0)::INTEGER AS roc_inf2,
 coalesce(max(active) FILTER (category='anymed'),0)::INTEGER AS anymed_on,
 coalesce(max(stopped) FILTER (category='anymed'),0)::INTEGER AS anymed_stop2,
 coalesce(max(push) FILTER (category='anymed'),0)::INTEGER AS anymed_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='anymed'),0)::INTEGER AS anymed_inf2,
 coalesce(max(bolus) FILTER (category='anymed'),0)::INTEGER AS anymed_bolus2,
 coalesce(max(unambiguous) FILTER (category='anymed'),0)::INTEGER AS anymed_pure_on,
 coalesce(max(paused_stopped) FILTER (category='anymed'),0)::INTEGER AS anymed_pause_stop2,
 coalesce(max(segment_end) FILTER (category='anymed'),0)::INTEGER AS anymed_end2,
 coalesce(max(active) FILTER (category='diaz'),0)::INTEGER AS diaz_on,
 coalesce(max(stopped) FILTER (category='diaz'),0)::INTEGER AS diaz_stop2,
 coalesce(max(push) FILTER (category='diaz'),0)::INTEGER AS diaz_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='diaz'),0)::INTEGER AS diaz_inf2,
 coalesce(max(active) FILTER (category='ket'),0)::INTEGER AS ket_on,
 coalesce(max(stopped) FILTER (category='ket'),0)::INTEGER AS ket_stop2,
 coalesce(max(push) FILTER (category='ket'),0)::INTEGER AS ket_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='ket'),0)::INTEGER AS ket_inf2,
 coalesce(max(active) FILTER (category='pento'),0)::INTEGER AS pento_on,
 coalesce(max(stopped) FILTER (category='pento'),0)::INTEGER AS pento_stop2,
 coalesce(max(push) FILTER (category='pento'),0)::INTEGER AS pento_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='pento'),0)::INTEGER AS pento_inf2,
 coalesce(max(active) FILTER (category='meper'),0)::INTEGER AS meper_on,
 coalesce(max(stopped) FILTER (category='meper'),0)::INTEGER AS meper_stop2,
 coalesce(max(push) FILTER (category='meper'),0)::INTEGER AS meper_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='meper'),0)::INTEGER AS meper_inf2,
 coalesce(max(active) FILTER (category='methad'),0)::INTEGER AS methad_on,
 coalesce(max(stopped) FILTER (category='methad'),0)::INTEGER AS methad_stop2,
 coalesce(max(push) FILTER (category='methad'),0)::INTEGER AS methad_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='methad'),0)::INTEGER AS methad_inf2,
 coalesce(max(active) FILTER (category='extra'),0)::INTEGER AS extra_on,
 coalesce(max(stopped) FILTER (category='extra'),0)::INTEGER AS extra_stop2,
 coalesce(max(push) FILTER (category='extra'),0)::INTEGER AS extra_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='extra'),0)::INTEGER AS extra_inf2
FROM recovery r LEFT JOIN labelled l ON r.id=l.id
GROUP BY r.id;
|'''[1:-1]

FILES['analysis/core/med/synthetic_test.py'] = r'''|"""Boundary checks for medication indicators, using artificial data only."""
from pathlib import Path
import duckdb
from datetime import datetime,timedelta

ROOT=Path(__file__).resolve().parent

def check():
    t=datetime(2100,1,2,12)
    dt=lambda x:t+timedelta(minutes=x)
    with duckdb.connect(":memory:") as con:
        con.execute("CREATE TABLE recovery(id INTEGER,t0 TIMESTAMP,admit TIMESTAMP,exit_icu TIMESTAMP)")
        con.executemany("INSERT INTO recovery VALUES (?,?,?,?)",[(i,t,dt(-360),dt(480)) for i in range(1,22)])
        con.execute("CREATE TABLE m_d_items(itemid VARCHAR,linksto VARCHAR)")
        items=[222168,225150,229420,221668,221385,221744,225942,225972,221833,225154,221555,222062,229233,221623,221712,225156,225973,227520]
        con.executemany("INSERT INTO m_d_items VALUES (?,?)",[(str(i),"inputevents") for i in items])
        con.execute("""CREATE TABLE m_inputevents(stay_id VARCHAR,itemid VARCHAR,starttime VARCHAR,endtime VARCHAR,
             statusdescription VARCHAR,ordercategoryname VARCHAR,ordercategorydescription VARCHAR,amount VARCHAR,rate VARCHAR)""")
        def add(i,k,a,b,status="FinishedRunning",push=False,qty=1,rate=1):
            con.execute("INSERT INTO m_inputevents VALUES (?,?,?,?,?,?,?,?,?)",
                [i,k,dt(a),dt(b),status,"05-Med Bolus" if push else "01-Drips",
                 "Drug Push" if push else "Continuous Med",qty,None if push else rate])
        add(1,222168,-240,10)
        add(2,222168,-150,-120)
        add(3,222168,-90,-15,"ChangeDose/Rate")
        add(3,222168,-15,120)
        add(4,225150,-130,-50,"FinishedRunning")
        add(4,229420,-50,20,"Stopped")
        add(5,225972,-120,-119,push=True)
        add(5,221744,0,1,push=True)
        add(6,221744,-121,-120,push=True)
        add(7,221668,-10,0,"Paused")
        add(7,221385,-20,10)
        add(8,221555,-1,1,"Rewritten")
        add(8,222062,-20,1,qty=0)
        add(8,229233,-120,1,rate=0)
        add(9,229233,-1,1,"Bolus")
        add(10,221833,-45,-5,"Stopped")
        add(10,221833,-25,-15,"Stopped")
        add(11,225154,-60,-20,"Paused")
        add(11,225154,-10,120)
        add(12,221623,-11,-10,push=True)
        add(13,225942,1,20)
        add(14,221555,-30,20)
        add(15,222062,-60,-59,push=True)
        add(16,222168,-3,-2,"ChangeDose/Rate")
        add(17,222168,0,1)
        add(18,221668,-35,-12,"Stopped")
        add(18,221668,-12,-11,"Paused")
        add(19,222168,-89,-4,"Stopped")
        add(19,222168,-1,20,"FinishedRunning")
        add(20,221744,-20,-10,"Stopped")
        add(20,225942,-12,1)
        con.execute((ROOT/"medication.sql").read_text(encoding="utf-8-sig"))
        cur=con.execute("SELECT * FROM meds ORDER BY id")
        cols=[d[0] for d in cur.description]
        rows={r[0]:dict(zip(cols,r)) for r in cur.fetchall()}
        assert len(rows)==21
        assert all(v in (0,1) for r in rows.values() for k,v in r.items() if k!="id")
        expected={1:"prop_on",2:"prop_stop2",3:"prop_on",4:"dex_on",5:"opioid_noncont2",7:"benzo_stop2 benzo_on",
                  9:"nmba_on nmba_bolus2",10:"hydro_stop2",11:"morph_on morph_stop2",12:"extra_noncont2",
                  14:"cis_on",15:"vec_noncont2",16:"prop_end2",17:"prop_on",18:"midaz_stop2",19:"prop_on prop_stop2",20:"fent_on"}
        for i,flags in expected.items():
            for f in flags.split():assert rows[i][f],(i,f)
        for i,flag in [(3,"prop_stop2"),(4,"dex_stop2"),(5,"fent_on"),(6,"fent_noncont2"),(8,"nmba_inf2"),
                       (9,"nmba_pure_on"),(12,"anymed_noncont2"),(13,"fent_on"),(16,"prop_stop2"),
                       (20,"opioid_stop2"),(21,"anymed_inf2")]:
            assert not rows[i][flag],(i,flag)
        print("Medication tests passed: 21 synthetic stays and 104 indicators.")

if __name__=="__main__":check()
|'''[1:-1]

FILES['analysis/derived/build_cache.py'] = r'''|"""Optional full build of the required upstream concepts from MIMIC-IV 3.1 CSV files."""
import argparse
from pathlib import Path

import duckdb

from scores import HERE, check_sql, log, path, query

TABLES = {
    "icu/icustays": "subject_id hadm_id stay_id intime outtime",
    "icu/chartevents": "subject_id hadm_id stay_id charttime storetime itemid value valuenum valueuom",
    "icu/inputevents": "stay_id linkorderid itemid starttime endtime amount rate rateuom patientweight",
    "icu/outputevents": "stay_id itemid charttime value",
    "hosp/labevents": "subject_id hadm_id charttime storetime itemid specimen_id value valuenum",
    "hosp/microbiologyevents": "subject_id hadm_id micro_specimen_id chartdate charttime spec_type_desc org_name org_itemid",
    "hosp/prescriptions": "subject_id hadm_id starttime stoptime drug drug_type route",
}
CONCEPTS = """icustay_times icustay_hourly weight_durations bg chemistry complete_blood_count
enzyme gcs oxygen_delivery urine_output urine_output_rate ventilator_setting vitalsign
antibiotic dobutamine dopamine epinephrine norepinephrine ventilation sofa
suspicion_of_infection sepsis3""".split()


def type_for(table, col):
    if col.endswith("time"):
        return "timestamp"
    if col == "chartdate":
        return "date"
    if col.endswith("id"):
        return "int"
    if col == "valuenum" and table == "hosp/labevents":
        return "double"
    if col in ("valuenum", "amount", "rate", "patientweight") or (
        col=="value" and table=="icu/outputevents"
    ):
        return "float"
    return "varchar"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--private", type=Path, required=True)
    parser.add_argument("--memory", default="2100MB")
    parser.add_argument("--threads", type=int, default=3)
    args = parser.parse_args()
    d = args.private.resolve()
    if d.is_relative_to(HERE.parent):
        raise ValueError("Use a separate restricted workspace")
    check_sql()
    d.mkdir(parents=True,exist_ok=True)
    c = duckdb.connect((d/"upstream.duckdb").as_posix(),config={
        "memory_limit":args.memory,"threads":args.threads,"preserve_insertion_order":False,
        "temp_directory":(d/"upstream_spill").as_posix()})
    try:
        c.execute("set enable_progress_bar=false")
        c.execute("create schema if not exists mimiciv_derived; create schema if not exists mimiciv_icu; create schema if not exists mimiciv_hosp")
        for rel, fields in TABLES.items():
            target = "mimiciv_" + rel.replace("/",".")
            f = path(args.root / (rel+".csv.gz"))
            cols = ", ".join(f"{k}::{type_for(rel,k)} as {k}" for k in fields.split())
            c.execute(f"""create table if not exists {target} as select {cols}
               from read_csv('{f}', all_varchar=true,header=true,delim=',',quote='"',escape='"')""")
            log("Prepared " + target)
        for name in CONCEPTS:
            c.execute("create table if not exists mimiciv_derived." + name + " as " + query(name))
            log("Prepared " + name)
        c.execute("checkpoint")
    except duckdb.Error as exc:
        raise RuntimeError(f"Local build failed ({type(exc).__name__}). Inspect the source privately.") from None
    finally:
        c.close()


if __name__ == "__main__":
    main()
|'''[1:-1]

FILES['analysis/derived/scores.py'] = r'''|"""Recompute ICU score summaries in a private working directory."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import duckdb

HERE = Path(__file__).resolve().parent
BEGIN = time.monotonic()


def log(msg):
    print(int(time.monotonic() - BEGIN), msg, flush=True)


def path(p):
    return p.resolve().as_posix().replace("'", "''")


def query(name):
    return (HERE / "sql" / (name + ".sql")).read_text(encoding="utf-8-sig").split(" AS\n", 1)[1]


def check_sql():
    inventory = json.loads((HERE/"sql/upstream.json").read_text())
    for rel, sha in inventory.items():
        p = HERE/"sql"/Path(rel).name
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != sha:
            raise ValueError("Unexpected SQL revision for " + rel)


def prepare(c, root, cache):
    """Copy only columns needed by the scores from a prebuilt derived database."""
    c.execute(f"attach '{path(cache)}' as src (read_only)")
    c.execute("create schema if not exists mimiciv_derived; create schema if not exists mimiciv_icu; create schema if not exists mimiciv_hosp")
    def prep(schema, name, sql):
        if c.execute("select count(*) from information_schema.tables where table_catalog=current_database() and table_schema=? and table_name=?", [schema,name]).fetchone()[0]:
            return
        c.execute(f"create table {schema}.{name} as " + sql)
        log("Prepared " + name)
    for name, fields in {
        "icustays": "subject_id::int as subject_id, hadm_id::int as hadm_id, stay_id::int as stay_id, intime::timestamp as intime, outtime::timestamp as outtime",
        "patients": "subject_id::int as subject_id, anchor_age::int as anchor_age, anchor_year::int as anchor_year",
        "admissions": """subject_id::int as subject_id, hadm_id::int as hadm_id, admission_type,
                     admittime::timestamp as admittime, dischtime::timestamp as dischtime, deathtime::timestamp as deathtime,
                     discharge_location, hospital_expire_flag::int as hospital_expire_flag""",
        "services": "hadm_id::int as hadm_id, transfertime::timestamp as transfertime, curr_service",
        "diagnoses_icd": "subject_id::int as subject_id, hadm_id::int as hadm_id, icd_code, icd_version::int as icd_version",
    }.items():
        sub = "icu" if name == "icustays" else "hosp"
        f = path(root/sub/(name + ".csv.gz"))
        prep("mimiciv_" + sub, name, f"select {fields} from read_csv('{f}', all_varchar=true,header=true,delim=',',quote='\"',escape='\"')")
    n, mismatches = c.execute("""select count(*),count(*) filter(where i.stay_id is null or k.stay_id is null
        or i.intime is distinct from k.intime or i.outtime is distinct from k.outtime)
      from mimiciv_icu.icustays i full join src.mimiciv_icu.icustays k using(subject_id,hadm_id,stay_id)""").fetchone()
    if n != 94458 or mismatches:
        raise ValueError("ICU source mismatch")
    log("Checked ICU identifiers, admission and discharge times")
    for name, fields in {
        "sepsis3": "stay_id, antibiotic_time, culture_time, suspected_infection_time, sofa_time, sepsis3",
        "ventilation": "stay_id, ventilation_status, starttime, endtime",
        "ventilator_setting": "stay_id, charttime, ventilator_mode, ventilator_mode_hamilton",
        "oxygen_delivery": "stay_id, charttime, o2_delivery_device_1, o2_delivery_device_2, o2_delivery_device_3, o2_delivery_device_4",
        "norepinephrine": "stay_id, starttime, vaso_rate",
        "epinephrine": "stay_id, starttime, vaso_rate",
        "dobutamine": "stay_id, starttime, vaso_rate",
        "dopamine": "stay_id, starttime, vaso_rate",
        "bg": "subject_id, hadm_id, charttime, specimen, po2, fio2, fio2_chartevents, pao2fio2ratio, aado2, ph, pco2",
        "complete_blood_count": "subject_id, charttime, hematocrit, hemoglobin, platelet, wbc",
        "enzyme": "subject_id, charttime, bilirubin_total",
        "chemistry": "subject_id, charttime, albumin, bicarbonate, bun, creatinine, glucose, sodium, potassium",
        "gcs": "stay_id,charttime,gcs,gcs_eyes,gcs_motor,gcs_verbal,gcs_unable",
        "urine_output": "stay_id, charttime, urineoutput",
        "vitalsign": "subject_id, stay_id, charttime, heart_rate, sbp, dbp, mbp, resp_rate, temperature, spo2, glucose"
    }.items():
        prep("mimiciv_derived", name, f"select {fields} from src.mimiciv_derived.{name}")
    c.execute("detach src")
    c.execute("checkpoint")


def history(c):
    # The index key for history is a hospital admission, including when there
    # are multiple qualifying ICU stays in the same hospital encounter.
    c.execute("""
       create temp table admissions as select a.* from mimiciv_hosp.admissions a
         semi join cohort k using(hadm_id);
       create temp table diagnoses as select d.* from mimiciv_hosp.diagnoses_icd d
         semi join admissions a using(hadm_id);
       create temp table previous as
         select a.hadm_id,p.hadm_id as prev_hadm,p.dischtime,a.admittime
         from admissions a join mimiciv_hosp.admissions p
           on a.subject_id=p.subject_id and a.hadm_id<>p.hadm_id
           and p.dischtime<a.admittime and p.admittime<=p.dischtime;
       create temp table prior_icd as
         select distinct p.hadm_id, d.icd_code, d.icd_version
         from previous p join mimiciv_hosp.diagnoses_icd d on p.prev_hadm=d.hadm_id
         where d.icd_code is not null and d.icd_version in (9,10);
       create temp table history_coverage as
         select a.hadm_id, p.n_hist is not null as has_prior, coalesce(p.n_hist,0) as n_prior,
             d.hadm_id is not null as prior_dx
         from admissions a left join (select hadm_id,count(*) n_hist from previous group by 1) p using(hadm_id)
         left join (select distinct hadm_id from prior_icd) d using(hadm_id);
    """)
    if c.execute("select count(*) from previous where dischtime>=admittime or hadm_id=prev_hadm").fetchone()[0]:
        raise ValueError("Previous admission date check")
    c.execute("create temp table age_at_admission as "+query("age").replace("mimiciv_hosp.admissions", "admissions"))
    for scope, dx in [("index","diagnoses"), ("prior","prior_icd")]:
        sql = query("charlson").replace("mimiciv_hosp.admissions","admissions")
        sql = sql.replace("mimiciv_hosp.diagnoses_icd",dx).replace("mimiciv_derived.age","age_at_admission")
        c.execute("create temp table cci_" + scope + " as " + sql)
    log("Completed separate prior and index admission comorbidity scores")


def first_day_lab():
    # Only the CBC, chemistry and bilirubin projections enter the four scores.
    # Keep the source joins and temporal predicates of first_day_lab.sql.
    fields = {"cbc": ["hematocrit", "platelet", "wbc"],
              "chem": ["albumin","bicarbonate","bun","creatinine","glucose","sodium","potassium"],
              "enz": ["bilirubin_total"]}
    parts = []
    src = query("first_day_lab")
    for cte, columns in fields.items():
        from_clause = src.split(cte + " AS (\n", 1)[1].split("\n)", 1)[0].split("  FROM ",1)[1]
        selected = [f"{op}({col}) AS {'platelets' if col == 'platelet' else col}_{op}"
                    for col in columns for op in ("min","max")]
        parts.append(cte + " AS (select ie.stay_id," + ", ".join(selected) + " FROM " + from_clause + ")")
    return "WITH " + ", ".join(parts) + " SELECT * FROM cbc JOIN chem USING(stay_id) JOIN enz USING(stay_id)"


def score_block(c, restricted):
    suffix = "_pre" if restricted else "_raw"
    cohort = "early_inputs" if restricted else "index_inputs"
    if restricted:
        # A subsequent chart entry can extend the inferred ventilation episode.
        # Truncate the inputs before computing episodes or applying LEAD.
        for source in ("ventilator_setting", "oxygen_delivery"):
            c.execute(f"""create temp table {source}_pre as
               select x.* from mimiciv_derived.{source} x join early_inputs ie using(stay_id)
               where x.charttime<=ie.cutoff""")
        q = query("ventilation")
        for source in ("ventilator_setting", "oxygen_delivery"):
            q = q.replace("mimiciv_derived."+source, source+"_pre")
        c.execute("create temp table ventilation_pre as " + q)
        if c.execute("""select count(*) from ventilation_pre v join early_inputs i using(stay_id)
              where v.endtime>i.cutoff or v.starttime>i.cutoff""").fetchone()[0]:
            raise ValueError("Ventilation interval outside truncated window")
        # Prior diagnosis flags are pooled over previous admissions. Without
        # prior coding the chronic indication is unobserved and its flag is 0.
        c.execute("""create temp table prior_flags as
          select a.hadm_id, p.icd_code, p.icd_version from admissions a left join prior_icd p using(hadm_id)""")
    names = ["first_day_lab", "first_day_gcs", "first_day_vitalsign", "first_day_urine_output",
             "first_day_sofa", "oasis", "apsiii", "sapsii"]
    for name in names:
        q = first_day_lab() if name == "first_day_lab" else query(name)
        q = q.replace("mimiciv_icu.icustays", cohort).replace("mimiciv_icu.chartevents", "cpap_input")
        q = q.replace("mimiciv_hosp.admissions","admissions").replace("mimiciv_derived.age","age_at_admission")
        q = q.replace("mimiciv_hosp.diagnoses_icd", "prior_flags" if restricted else "diagnoses")
        for dep in names[:4]:
            q = q.replace("mimiciv_derived."+dep,dep+suffix)
        if restricted:
            q = q.replace("mimiciv_derived.ventilation","ventilation_pre")
            q = q.replace("ie.intime + INTERVAL '1' DAY","ie.cutoff")
            q = q.replace("intime + INTERVAL '24' HOUR AS endtime","cutoff AS endtime")
            if name == "apsiii":
                if q.count("bg.charttime < ie.outtime") != 3:
                    raise ValueError("Re-audit APS III blood gas windows")
                q = q.replace("bg.charttime < ie.outtime", "bg.charttime <= ie.cutoff")
            if name == "sapsii":
                # The earliest service must be known by this stay's own cutoff.
                q = q.replace("PARTITION BY adm.hadm_id ORDER BY transfertime NULLS FIRST",
                              "PARTITION BY adm.stay_id ORDER BY transfertime NULLS FIRST, curr_service")
                q = q.replace("adm.hadm_id,\n    CASE WHEN LOWER(curr_service)", "adm.stay_id,\n    CASE WHEN LOWER(curr_service)")
                q = q.replace("FROM admissions AS adm\n  LEFT JOIN mimiciv_hosp.services", "FROM early_inputs AS adm\n  LEFT JOIN mimiciv_hosp.services")
                q = q.replace("ON adm.hadm_id = se.hadm_id","ON adm.hadm_id = se.hadm_id AND se.transfertime<=adm.cutoff")
                q = q.replace("ON adm.hadm_id = sf.hadm_id","ON ie.stay_id = sf.stay_id")
                if "sf.stay_id" not in q or "se.transfertime<=adm.cutoff" not in q:
                    raise ValueError("SAPS II service-time restriction")
        c.execute("create temp table "+name+suffix+" as "+q)
        log("Completed "+name+suffix)


SCORES = {"oasis":10, "first_day_sofa":6, "sapsii":15, "apsiii":16}


def final(c,d,verify=False):
    joins, columns = [], []
    for stem, n_components in SCORES.items():
        name = stem.removeprefix("first_day_")
        for suffix in ("_raw","_pre"):
            tab = stem + suffix
            alias = name + ("" if suffix == "_raw" else "_pre")
            fields = [r[0] for r in c.execute("describe " + tab).fetchall()
                      if r[0].endswith("_score") or r[0] in
                      ("respiration","coagulation","liver","cardiovascular","cns","renal")]
            if len(fields) != n_components:
                raise ValueError(f"Unexpected component count for {tab}")
            assigned = " + ".join(f"({tab}.{k} is not null)::int" for k in fields)
            points = " + ".join(f"coalesce({tab}.{k},0)" for k in fields)
            if c.execute(f"select count(*) from {tab} where {name} is distinct from ({points})").fetchone()[0]:
                raise ValueError("Score component sum for " + tab)
            joins.append(f"left join {tab} on k.stay_id={tab}.stay_id")
            columns.append(f"{tab}.{name} as {alias}, case when {tab}.stay_id is not null then {assigned} end as {alias}_n")
    c.execute(f"""create temp table results as
       select k.stay_id as id,k.eligible as day1_eligible,
       h.has_prior, h.n_prior, h.prior_dx, p.charlson_comorbidity_index-p.age_score as cci_prior,
       i.charlson_comorbidity_index as cci_full,
       i.charlson_comorbidity_index-i.age_score as cci_full_noage,
       coalesce(s.sepsis3,false) as sepsis3,
       coalesce(s.sepsis3 and s.suspected_infection_time<k.t0 and s.antibiotic_time<k.t0
                and s.culture_time<k.t0 and s.sofa_time<k.t0,false) as sepsis3_before,
       {','.join(columns)}
       from cohort k join history_coverage h on k.hadm_id=h.hadm_id
       join cci_prior p on k.hadm_id=p.hadm_id join cci_index i on k.hadm_id=i.hadm_id
       left join mimiciv_derived.sepsis3 s on k.stay_id=s.stay_id
       {' '.join(joins)}""")
    n, unq, bad = c.execute("""select count(*), count(distinct id), count(*) filter(where
      cci_prior is null or cci_full is null or (not prior_dx and cci_prior>0)
      or (not has_prior and prior_dx) or (sepsis3_before and not sepsis3)
      or day1_eligible<>(oasis_pre is not null and sofa_pre is not null and
         apsiii_pre is not null and sapsii_pre is not null)
      or (not day1_eligible and coalesce(oasis_pre,sofa_pre,apsiii_pre,sapsii_pre) is not null))
      from results""").fetchone()
    if not n or unq!=n or bad:
        raise ValueError("Output cardinality or time gate")
    if verify:
        c.execute(f"create temp view previous_scores as select * from read_parquet('{path(d/'derived.parquet')}')")
        if c.execute("""select count(*) from (
                (select * from results except all select * from previous_scores)
                union all (select * from previous_scores except all select * from results)
               )""").fetchone()[0]:
            raise ValueError("Private score replay mismatch")
        log("Matched all restricted fields in a second run")
    else:
        c.execute(f"""copy (select * from results order by id) to '{path(d/'derived.parquet')}'
                          (format parquet,compression zstd)""")
        log("Saved restricted scores and validated one row per stay")
    report = aggregate(c)
    if verify:
        if json.loads((HERE/"coverage.json").read_text()) != report:
            raise ValueError("Aggregate replay mismatch")
        log("Matched all coverage summaries")
    else:
        (HERE/"coverage.json").write_text(json.dumps(report, indent=2)+"\n",encoding="utf8")
        log("Saved aggregate coverage")


def aggregate(c):
    c.execute("""create temp view audit as select r.*, k.score,k.lm
          from results r join cohort k on k.stay_id=r.id""")
    groups = []
    for frame, where in [("index","true"),("landmark","lm"),("landmark_24h","lm and day1_eligible")]:
        for depth, condition in [("overall","true"),("minus3","score=-3"),("lighter","score>=-2")]:
            sub = " from audit where " + where + " and " + condition
            names = ["stays","eligible_24h","has_prior","prior_dx","prior_cci_positive",
                     "sepsis3","sepsis3_before"]
            counts = c.execute("""select count(*),sum(day1_eligible),sum(has_prior),sum(prior_dx),
               sum(cci_prior>0),sum(sepsis3),sum(sepsis3_before)""" + sub).fetchone()
            group = {"frame":frame,"depth":depth,**dict(zip(names,counts)), "scores":{}}
            for field in ("oasis","sofa","sapsii","apsiii","cci_prior","cci_full","cci_full_noage"):
                component_count = SCORES.get("first_day_sofa" if field=="sofa" else field)
                for suffix in (("", "_pre") if component_count else ("",)):
                    alias=field+suffix
                    vals = c.execute(f"""select count({alias}),
                       quantile_cont({alias},[.25,.50,.75])""" +
                       (f", sum({alias}_n={component_count})" if component_count else "")+
                       (f", sum({alias}<>{field})" if suffix else "")+sub).fetchone()
                    item={"n":vals[0],"quartiles":vals[1]}
                    if component_count:
                        item.update(terms=component_count,all_terms_scored=vals[2])
                    if suffix:
                        item.update(differs_from_standard=vals[3])
                    group["scores"][alias]=item
            groups.append(group)
    def suppress(x):
        if isinstance(x,dict):
            return {k: suppress(v) if k not in ("terms","quartiles") else v for k,v in x.items()}
        return "<11" if isinstance(x,int) and 0<x<11 else x
    return {"groups":[suppress(g) for g in groups]}


def score(c,d,verify=False):
    c.execute(f"""create temp table cohort as
        select i.*, k.t0, k.lm, k.score, k.t0 >= i.intime+interval 24 hour as eligible,
            least(i.intime+interval 24 hour, k.t0-interval 1 microsecond) as cutoff
        from read_parquet('{path(d/"index.parquet")}') k join mimiciv_icu.icustays i
        on i.stay_id=k.id and i.subject_id=k.s and i.intime=k.admit;
        create temp view index_inputs as select * from cohort;
        create temp table early_inputs as select * from cohort where eligible;
        create temp table cpap_input as select id as stay_id, t as charttime, i as itemid, v as value
        from read_parquet('{path(d/"phys.parquet")}') where i=226732""")
    if not c.execute("select count(*)=count(distinct stay_id) and sum(lm)>0 from cohort").fetchone()[0]:
        raise ValueError("Index cohort mismatch")
    history(c)
    for restricted in (True,False):
        score_block(c,restricted)
    final(c,d,verify)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--private", type=Path, required=True)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--cache", type=Path, required=True)
    ap.add_argument("--part", choices=("prepare", "score", "all", "verify"), default="all")
    args = ap.parse_args()
    check_sql()
    d = args.private.resolve()
    if d.is_relative_to(HERE.parent):
        raise ValueError("Use a separate restricted workspace")
    c = duckdb.connect((d/"derived_work.duckdb").as_posix(), config={
        "threads": 3, "memory_limit": "2100MB", "preserve_insertion_order": False,
        "temp_directory": (d/"derived_spill").as_posix()
    })
    c.execute("set enable_progress_bar=false")
    try:
        if args.part in ("prepare", "all"):
            prepare(c,args.root,args.cache)
        if args.part in ("score", "all", "verify"):
            score(c,d, args.part == "verify")
    except duckdb.Error as exc:
        raise RuntimeError(f"Local calculation failed ({type(exc).__name__}). Inspect the inputs privately.") from None
    finally:
        c.close()


if __name__ == "__main__":
    main()
|'''[1:-1]

FILES['analysis/derived/sql/LICENSE.txt'] = r'''|MIT License

Copyright (c) 2019 MIT Laboratory for Computational Physiology

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
|'''[1:-1]

FILES['analysis/derived/sql/age.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.age; CREATE TABLE mimiciv_derived.age AS
SELECT
  ad.subject_id,
  ad.hadm_id,
  ad.admittime,
  pa.anchor_age,
  pa.anchor_year,
  pa.anchor_age + DATE_DIFF('YEAR', MAKE_TIMESTAMP(pa.anchor_year, 1, 1, 0, 0, 0), ad.admittime) AS age
FROM mimiciv_hosp.admissions AS ad
INNER JOIN mimiciv_hosp.patients AS pa
  ON ad.subject_id = pa.subject_id|'''[1:-1]

FILES['analysis/derived/sql/antibiotic.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.antibiotic; CREATE TABLE mimiciv_derived.antibiotic AS
WITH abx AS (
  SELECT DISTINCT
    drug,
    route,
    CASE
      WHEN LOWER(drug) LIKE '%adoxa%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ala-tet%'
      THEN 1
      WHEN LOWER(drug) LIKE '%alodox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amikacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amikin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amoxicill%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amphotericin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%anidulafungin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ancef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%clavulanate%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ampicillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%augmentin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%avelox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%avidoxy%'
      THEN 1
      WHEN LOWER(drug) LIKE '%azactam%'
      THEN 1
      WHEN LOWER(drug) LIKE '%azithromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%aztreonam%'
      THEN 1
      WHEN LOWER(drug) LIKE '%axetil%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bactocill%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bactrim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bactroban%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bethkis%'
      THEN 1
      WHEN LOWER(drug) LIKE '%biaxin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bicillin l-a%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cayston%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefazolin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cedax%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefoxitin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftazidime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefaclor%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefadroxil%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefdinir%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefditoren%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefepime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefotan%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefotetan%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefotaxime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftaroline%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefpodoxime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefpirome%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefprozil%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftibuten%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftriaxone%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefuroxime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cephalexin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cephalothin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cephapririn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%chloramphenicol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cipro%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ciprofloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%claforan%'
      THEN 1
      WHEN LOWER(drug) LIKE '%clarithromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cleocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%clindamycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cubicin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%dicloxacillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%dirithromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%doryx%'
      THEN 1
      WHEN LOWER(drug) LIKE '%doxycy%'
      THEN 1
      WHEN LOWER(drug) LIKE '%duricef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%dynacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ery-tab%'
      THEN 1
      WHEN LOWER(drug) LIKE '%eryped%'
      THEN 1
      WHEN LOWER(drug) LIKE '%eryc%'
      THEN 1
      WHEN LOWER(drug) LIKE '%erythrocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%erythromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%factive%'
      THEN 1
      WHEN LOWER(drug) LIKE '%flagyl%'
      THEN 1
      WHEN LOWER(drug) LIKE '%fortaz%'
      THEN 1
      WHEN LOWER(drug) LIKE '%furadantin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%garamycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%gentamicin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%kanamycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%keflex%'
      THEN 1
      WHEN LOWER(drug) LIKE '%kefzol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ketek%'
      THEN 1
      WHEN LOWER(drug) LIKE '%levaquin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%levofloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%lincocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%linezolid%'
      THEN 1
      WHEN LOWER(drug) LIKE '%macrobid%'
      THEN 1
      WHEN LOWER(drug) LIKE '%macrodantin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%maxipime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%mefoxin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%metronidazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%meropenem%'
      THEN 1
      WHEN LOWER(drug) LIKE '%methicillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%minocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%minocycline%'
      THEN 1
      WHEN LOWER(drug) LIKE '%monodox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%monurol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%morgidox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%moxatag%'
      THEN 1
      WHEN LOWER(drug) LIKE '%moxifloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%mupirocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%myrac%'
      THEN 1
      WHEN LOWER(drug) LIKE '%nafcillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%neomycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%nicazel doxy 30%'
      THEN 1
      WHEN LOWER(drug) LIKE '%nitrofurantoin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%norfloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%noroxin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ocudox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ofloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%omnicef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%oracea%'
      THEN 1
      WHEN LOWER(drug) LIKE '%oraxyl%'
      THEN 1
      WHEN LOWER(drug) LIKE '%oxacillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pc pen vk%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pce dispertab%'
      THEN 1
      WHEN LOWER(drug) LIKE '%panixine%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pediazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%penicillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%periostat%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pfizerpen%'
      THEN 1
      WHEN LOWER(drug) LIKE '%piperacillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tazobactam%'
      THEN 1
      WHEN LOWER(drug) LIKE '%primsol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%proquin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%raniclor%'
      THEN 1
      WHEN LOWER(drug) LIKE '%rifadin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%rifampin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%rocephin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%smz-tmp%'
      THEN 1
      WHEN LOWER(drug) LIKE '%septra%'
      THEN 1
      WHEN LOWER(drug) LIKE '%septra ds%'
      THEN 1
      WHEN LOWER(drug) LIKE '%septra%'
      THEN 1
      WHEN LOWER(drug) LIKE '%solodyn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%spectracef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%streptomycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfadiazine%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfamethoxazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%trimethoprim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfatrim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfisoxazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%suprax%'
      THEN 1
      WHEN LOWER(drug) LIKE '%synercid%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tazicef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tetracycline%'
      THEN 1
      WHEN LOWER(drug) LIKE '%timentin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tobramycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%trimethoprim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%unasyn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vancocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vancomycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vantin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vibativ%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vibra-tabs%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vibramycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zinacef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zithromax%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zosyn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zyvox%'
      THEN 1
      ELSE 0
    END AS antibiotic
  FROM mimiciv_hosp.prescriptions
  WHERE
    NOT drug_type IN ('BASE')
    AND NOT route IN ('OU', 'OS', 'OD', 'AU', 'AS', 'AD', 'TP')
    AND LOWER(route) NOT LIKE '%ear%'
    AND LOWER(route) NOT LIKE '%eye%'
    AND LOWER(drug) NOT LIKE '%cream%'
    AND LOWER(drug) NOT LIKE '%desensitization%'
    AND LOWER(drug) NOT LIKE '%ophth oint%'
    AND LOWER(drug) NOT LIKE '%gel%'
)
SELECT
  pr.subject_id,
  pr.hadm_id,
  ie.stay_id,
  pr.drug AS antibiotic,
  pr.route,
  pr.starttime,
  pr.stoptime
FROM mimiciv_hosp.prescriptions AS pr
INNER JOIN abx
  ON pr.drug = abx.drug AND pr.route = abx.route
LEFT JOIN mimiciv_icu.icustays AS ie
  ON pr.hadm_id = ie.hadm_id
  AND pr.starttime >= ie.intime
  AND pr.starttime < ie.outtime
WHERE
  abx.antibiotic = 1|'''[1:-1]

FILES['analysis/derived/sql/apsiii.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.apsiii; CREATE TABLE mimiciv_derived.apsiii AS
WITH pa AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    po2 AS pao2,
    ROW_NUMBER() OVER (PARTITION BY ie.stay_id ORDER BY bg.po2 DESC) AS rn
  FROM mimiciv_derived.bg AS bg
  INNER JOIN mimiciv_icu.icustays AS ie
    ON bg.hadm_id = ie.hadm_id
    AND bg.charttime >= ie.intime
    AND bg.charttime < ie.outtime
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  WHERE
    vd.stay_id IS NULL
    AND COALESCE(fio2, fio2_chartevents, 21) < 50
    AND NOT bg.po2 IS NULL
    AND bg.specimen = 'ART.'
), aa AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    bg.aado2,
    ROW_NUMBER() OVER (PARTITION BY ie.stay_id ORDER BY bg.aado2 DESC) AS rn
  FROM mimiciv_derived.bg AS bg
  INNER JOIN mimiciv_icu.icustays AS ie
    ON bg.hadm_id = ie.hadm_id
    AND bg.charttime >= ie.intime
    AND bg.charttime < ie.outtime
  INNER JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  WHERE
    NOT vd.stay_id IS NULL
    AND COALESCE(fio2, fio2_chartevents) >= 50
    AND NOT bg.aado2 IS NULL
    AND bg.specimen = 'ART.'
), acidbase AS (
  SELECT
    ie.stay_id,
    ph,
    pco2 AS paco2,
    CASE
      WHEN ph IS NULL OR pco2 IS NULL
      THEN NULL
      WHEN ph < 7.20
      THEN CASE WHEN pco2 < 50 THEN 12 ELSE 4 END
      WHEN ph < 7.30
      THEN CASE WHEN pco2 < 30 THEN 9 WHEN pco2 < 40 THEN 6 WHEN pco2 < 50 THEN 3 ELSE 2 END
      WHEN ph < 7.35
      THEN CASE WHEN pco2 < 30 THEN 9 WHEN pco2 < 45 THEN 0 ELSE 1 END
      WHEN ph < 7.45
      THEN CASE WHEN pco2 < 30 THEN 5 WHEN pco2 < 45 THEN 0 ELSE 1 END
      WHEN ph < 7.50
      THEN CASE WHEN pco2 < 30 THEN 5 WHEN pco2 < 35 THEN 0 WHEN pco2 < 45 THEN 2 ELSE 12 END
      WHEN ph < 7.60
      THEN CASE WHEN pco2 < 40 THEN 3 ELSE 12 END
      ELSE CASE WHEN pco2 < 25 THEN 0 WHEN pco2 < 40 THEN 3 ELSE 12 END
    END AS acidbase_score
  FROM mimiciv_derived.bg AS bg
  INNER JOIN mimiciv_icu.icustays AS ie
    ON bg.hadm_id = ie.hadm_id
    AND bg.charttime >= ie.intime
    AND bg.charttime < ie.outtime
  WHERE
    NOT ph IS NULL AND NOT pco2 IS NULL AND bg.specimen = 'ART.'
), acidbase_max AS (
  SELECT
    stay_id,
    acidbase_score,
    ph,
    paco2,
    ROW_NUMBER() OVER (PARTITION BY stay_id ORDER BY acidbase_score DESC) AS acidbase_rn
  FROM acidbase
), arf AS (
  SELECT
    ie.stay_id,
    CASE
      WHEN labs.creatinine_max >= 1.5 AND uo.urineoutput < 410 AND icd.ckd = 0
      THEN 1
      ELSE 0
    END AS arf
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN mimiciv_derived.first_day_lab AS labs
    ON ie.stay_id = labs.stay_id
  LEFT JOIN (
    SELECT
      hadm_id,
      MAX(
        CASE
          WHEN icd_version = 9 AND SUBSTRING(icd_code, 1, 4) IN ('5854', '5855', '5856')
          THEN 1
          WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 4) IN ('N184', 'N185', 'N186')
          THEN 1
          ELSE 0
        END
      ) AS ckd
    FROM mimiciv_hosp.diagnoses_icd
    GROUP BY
      hadm_id
  ) AS icd
    ON ie.hadm_id = icd.hadm_id
), vent AS (
  SELECT
    ie.stay_id,
    MAX(CASE WHEN NOT v.stay_id IS NULL THEN 1 ELSE 0 END) AS vent
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.ventilation AS v
    ON ie.stay_id = v.stay_id
    AND v.ventilation_status = 'InvasiveVent'
    AND (
      (
        v.starttime >= ie.intime AND v.starttime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.endtime >= ie.intime AND v.endtime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.starttime <= ie.intime AND v.endtime >= ie.intime + INTERVAL '1' DAY
      )
    )
  GROUP BY
    ie.stay_id
), cohort AS (
  SELECT
    ie.subject_id,
    ie.hadm_id,
    ie.stay_id,
    ie.intime,
    ie.outtime,
    vital.heart_rate_min,
    vital.heart_rate_max,
    vital.mbp_min,
    vital.mbp_max,
    vital.temperature_min,
    vital.temperature_max,
    vital.resp_rate_min,
    vital.resp_rate_max,
    pa.pao2,
    aa.aado2,
    ab.ph,
    ab.paco2,
    ab.acidbase_score,
    labs.hematocrit_min,
    labs.hematocrit_max,
    labs.wbc_min,
    labs.wbc_max,
    labs.creatinine_min,
    labs.creatinine_max,
    labs.bun_min,
    labs.bun_max,
    labs.sodium_min,
    labs.sodium_max,
    labs.albumin_min,
    labs.albumin_max,
    labs.bilirubin_total_min AS bilirubin_min,
    labs.bilirubin_total_max AS bilirubin_max,
    CASE
      WHEN labs.glucose_max IS NULL AND vital.glucose_max IS NULL
      THEN NULL
      WHEN labs.glucose_max IS NULL OR vital.glucose_max > labs.glucose_max
      THEN vital.glucose_max
      WHEN vital.glucose_max IS NULL OR labs.glucose_max > vital.glucose_max
      THEN labs.glucose_max
      ELSE labs.glucose_max
    END AS glucose_max,
    CASE
      WHEN labs.glucose_min IS NULL AND vital.glucose_min IS NULL
      THEN NULL
      WHEN labs.glucose_min IS NULL OR vital.glucose_min < labs.glucose_min
      THEN vital.glucose_min
      WHEN vital.glucose_min IS NULL OR labs.glucose_min < vital.glucose_min
      THEN labs.glucose_min
      ELSE labs.glucose_min
    END AS glucose_min,
    vent.vent,
    uo.urineoutput,
    gcs.gcs_min AS mingcs,
    gcs.gcs_motor,
    gcs.gcs_verbal,
    gcs.gcs_eyes,
    gcs.gcs_unable,
    arf.arf
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_hosp.admissions AS adm
    ON ie.hadm_id = adm.hadm_id
  INNER JOIN mimiciv_hosp.patients AS pat
    ON ie.subject_id = pat.subject_id
  LEFT JOIN pa
    ON ie.stay_id = pa.stay_id AND pa.rn = 1
  LEFT JOIN aa
    ON ie.stay_id = aa.stay_id AND aa.rn = 1
  LEFT JOIN acidbase_max AS ab
    ON ie.stay_id = ab.stay_id AND ab.acidbase_rn = 1
  LEFT JOIN arf
    ON ie.stay_id = arf.stay_id
  LEFT JOIN vent
    ON ie.stay_id = vent.stay_id
  LEFT JOIN mimiciv_derived.first_day_gcs AS gcs
    ON ie.stay_id = gcs.stay_id
  LEFT JOIN mimiciv_derived.first_day_vitalsign AS vital
    ON ie.stay_id = vital.stay_id
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN mimiciv_derived.first_day_lab AS labs
    ON ie.stay_id = labs.stay_id
), score_min AS (
  SELECT
    cohort.subject_id,
    cohort.hadm_id,
    cohort.stay_id,
    CASE
      WHEN heart_rate_min IS NULL
      THEN NULL
      WHEN heart_rate_min < 40
      THEN 8
      WHEN heart_rate_min < 50
      THEN 5
      WHEN heart_rate_min < 100
      THEN 0
      WHEN heart_rate_min < 110
      THEN 1
      WHEN heart_rate_min < 120
      THEN 5
      WHEN heart_rate_min < 140
      THEN 7
      WHEN heart_rate_min < 155
      THEN 13
      WHEN heart_rate_min >= 155
      THEN 17
    END AS hr_score,
    CASE
      WHEN mbp_min IS NULL
      THEN NULL
      WHEN mbp_min < 40
      THEN 23
      WHEN mbp_min < 60
      THEN 15
      WHEN mbp_min < 70
      THEN 7
      WHEN mbp_min < 80
      THEN 6
      WHEN mbp_min < 100
      THEN 0
      WHEN mbp_min < 120
      THEN 4
      WHEN mbp_min < 130
      THEN 7
      WHEN mbp_min < 140
      THEN 9
      WHEN mbp_min >= 140
      THEN 10
    END AS mbp_score,
    CASE
      WHEN temperature_min IS NULL
      THEN NULL
      WHEN temperature_min < 33.0
      THEN 20
      WHEN temperature_min < 33.5
      THEN 16
      WHEN temperature_min < 34.0
      THEN 13
      WHEN temperature_min < 35.0
      THEN 8
      WHEN temperature_min < 36.0
      THEN 2
      WHEN temperature_min < 40.0
      THEN 0
      WHEN temperature_min >= 40.0
      THEN 4
    END AS temp_score,
    CASE
      WHEN resp_rate_min IS NULL
      THEN NULL
      WHEN vent = 1 AND resp_rate_min < 14
      THEN 0
      WHEN resp_rate_min < 6
      THEN 17
      WHEN resp_rate_min < 12
      THEN 8
      WHEN resp_rate_min < 14
      THEN 7
      WHEN resp_rate_min < 25
      THEN 0
      WHEN resp_rate_min < 35
      THEN 6
      WHEN resp_rate_min < 40
      THEN 9
      WHEN resp_rate_min < 50
      THEN 11
      WHEN resp_rate_min >= 50
      THEN 18
    END AS resp_rate_score,
    CASE
      WHEN hematocrit_min IS NULL
      THEN NULL
      WHEN hematocrit_min < 41.0
      THEN 3
      WHEN hematocrit_min < 50.0
      THEN 0
      WHEN hematocrit_min >= 50.0
      THEN 3
    END AS hematocrit_score,
    CASE
      WHEN wbc_min IS NULL
      THEN NULL
      WHEN wbc_min < 1.0
      THEN 19
      WHEN wbc_min < 3.0
      THEN 5
      WHEN wbc_min < 20.0
      THEN 0
      WHEN wbc_min < 25.0
      THEN 1
      WHEN wbc_min >= 25.0
      THEN 5
    END AS wbc_score,
    CASE
      WHEN creatinine_min IS NULL
      THEN NULL
      WHEN arf = 1 AND creatinine_min < 1.5
      THEN 0
      WHEN arf = 1 AND creatinine_min >= 1.5
      THEN 10
      WHEN creatinine_min < 0.5
      THEN 3
      WHEN creatinine_min < 1.5
      THEN 0
      WHEN creatinine_min < 1.95
      THEN 4
      WHEN creatinine_min >= 1.95
      THEN 7
    END AS creatinine_score,
    CASE
      WHEN bun_min IS NULL
      THEN NULL
      WHEN bun_min < 17.0
      THEN 0
      WHEN bun_min < 20.0
      THEN 2
      WHEN bun_min < 40.0
      THEN 7
      WHEN bun_min < 80.0
      THEN 11
      WHEN bun_min >= 80.0
      THEN 12
    END AS bun_score,
    CASE
      WHEN sodium_min IS NULL
      THEN NULL
      WHEN sodium_min < 120
      THEN 3
      WHEN sodium_min < 135
      THEN 2
      WHEN sodium_min < 155
      THEN 0
      WHEN sodium_min >= 155
      THEN 4
    END AS sodium_score,
    CASE
      WHEN albumin_min IS NULL
      THEN NULL
      WHEN albumin_min < 2.0
      THEN 11
      WHEN albumin_min < 2.5
      THEN 6
      WHEN albumin_min < 4.5
      THEN 0
      WHEN albumin_min >= 4.5
      THEN 4
    END AS albumin_score,
    CASE
      WHEN bilirubin_min IS NULL
      THEN NULL
      WHEN bilirubin_min < 2.0
      THEN 0
      WHEN bilirubin_min < 3.0
      THEN 5
      WHEN bilirubin_min < 5.0
      THEN 6
      WHEN bilirubin_min < 8.0
      THEN 8
      WHEN bilirubin_min >= 8.0
      THEN 16
    END AS bilirubin_score,
    CASE
      WHEN glucose_min IS NULL
      THEN NULL
      WHEN glucose_min < 40
      THEN 8
      WHEN glucose_min < 60
      THEN 9
      WHEN glucose_min < 200
      THEN 0
      WHEN glucose_min < 350
      THEN 3
      WHEN glucose_min >= 350
      THEN 5
    END AS glucose_score
  FROM cohort
), score_max AS (
  SELECT
    cohort.subject_id,
    cohort.hadm_id,
    cohort.stay_id,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN heart_rate_max < 40
      THEN 8
      WHEN heart_rate_max < 50
      THEN 5
      WHEN heart_rate_max < 100
      THEN 0
      WHEN heart_rate_max < 110
      THEN 1
      WHEN heart_rate_max < 120
      THEN 5
      WHEN heart_rate_max < 140
      THEN 7
      WHEN heart_rate_max < 155
      THEN 13
      WHEN heart_rate_max >= 155
      THEN 17
    END AS hr_score,
    CASE
      WHEN mbp_max IS NULL
      THEN NULL
      WHEN mbp_max < 40
      THEN 23
      WHEN mbp_max < 60
      THEN 15
      WHEN mbp_max < 70
      THEN 7
      WHEN mbp_max < 80
      THEN 6
      WHEN mbp_max < 100
      THEN 0
      WHEN mbp_max < 120
      THEN 4
      WHEN mbp_max < 130
      THEN 7
      WHEN mbp_max < 140
      THEN 9
      WHEN mbp_max >= 140
      THEN 10
    END AS mbp_score,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN temperature_max < 33.0
      THEN 20
      WHEN temperature_max < 33.5
      THEN 16
      WHEN temperature_max < 34.0
      THEN 13
      WHEN temperature_max < 35.0
      THEN 8
      WHEN temperature_max < 36.0
      THEN 2
      WHEN temperature_max < 40.0
      THEN 0
      WHEN temperature_max >= 40.0
      THEN 4
    END AS temp_score,
    CASE
      WHEN resp_rate_max IS NULL
      THEN NULL
      WHEN vent = 1 AND resp_rate_max < 14
      THEN 0
      WHEN resp_rate_max < 6
      THEN 17
      WHEN resp_rate_max < 12
      THEN 8
      WHEN resp_rate_max < 14
      THEN 7
      WHEN resp_rate_max < 25
      THEN 0
      WHEN resp_rate_max < 35
      THEN 6
      WHEN resp_rate_max < 40
      THEN 9
      WHEN resp_rate_max < 50
      THEN 11
      WHEN resp_rate_max >= 50
      THEN 18
    END AS resp_rate_score,
    CASE
      WHEN hematocrit_max IS NULL
      THEN NULL
      WHEN hematocrit_max < 41.0
      THEN 3
      WHEN hematocrit_max < 50.0
      THEN 0
      WHEN hematocrit_max >= 50.0
      THEN 3
    END AS hematocrit_score,
    CASE
      WHEN wbc_max IS NULL
      THEN NULL
      WHEN wbc_max < 1.0
      THEN 19
      WHEN wbc_max < 3.0
      THEN 5
      WHEN wbc_max < 20.0
      THEN 0
      WHEN wbc_max < 25.0
      THEN 1
      WHEN wbc_max >= 25.0
      THEN 5
    END AS wbc_score,
    CASE
      WHEN creatinine_max IS NULL
      THEN NULL
      WHEN arf = 1 AND creatinine_max < 1.5
      THEN 0
      WHEN arf = 1 AND creatinine_max >= 1.5
      THEN 10
      WHEN creatinine_max < 0.5
      THEN 3
      WHEN creatinine_max < 1.5
      THEN 0
      WHEN creatinine_max < 1.95
      THEN 4
      WHEN creatinine_max >= 1.95
      THEN 7
    END AS creatinine_score,
    CASE
      WHEN bun_max IS NULL
      THEN NULL
      WHEN bun_max < 17.0
      THEN 0
      WHEN bun_max < 20.0
      THEN 2
      WHEN bun_max < 40.0
      THEN 7
      WHEN bun_max < 80.0
      THEN 11
      WHEN bun_max >= 80.0
      THEN 12
    END AS bun_score,
    CASE
      WHEN sodium_max IS NULL
      THEN NULL
      WHEN sodium_max < 120
      THEN 3
      WHEN sodium_max < 135
      THEN 2
      WHEN sodium_max < 155
      THEN 0
      WHEN sodium_max >= 155
      THEN 4
    END AS sodium_score,
    CASE
      WHEN albumin_max IS NULL
      THEN NULL
      WHEN albumin_max < 2.0
      THEN 11
      WHEN albumin_max < 2.5
      THEN 6
      WHEN albumin_max < 4.5
      THEN 0
      WHEN albumin_max >= 4.5
      THEN 4
    END AS albumin_score,
    CASE
      WHEN bilirubin_max IS NULL
      THEN NULL
      WHEN bilirubin_max < 2.0
      THEN 0
      WHEN bilirubin_max < 3.0
      THEN 5
      WHEN bilirubin_max < 5.0
      THEN 6
      WHEN bilirubin_max < 8.0
      THEN 8
      WHEN bilirubin_max >= 8.0
      THEN 16
    END AS bilirubin_score,
    CASE
      WHEN glucose_max IS NULL
      THEN NULL
      WHEN glucose_max < 40
      THEN 8
      WHEN glucose_max < 60
      THEN 9
      WHEN glucose_max < 200
      THEN 0
      WHEN glucose_max < 350
      THEN 3
      WHEN glucose_max >= 350
      THEN 5
    END AS glucose_score
  FROM cohort
), scorecomp AS (
  SELECT
    co.*,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN ABS(heart_rate_max - 75) > ABS(heart_rate_min - 75)
      THEN smax.hr_score
      WHEN ABS(heart_rate_max - 75) < ABS(heart_rate_min - 75)
      THEN smin.hr_score
      WHEN ABS(heart_rate_max - 75) = ABS(heart_rate_min - 75)
      AND smax.hr_score >= smin.hr_score
      THEN smax.hr_score
      WHEN ABS(heart_rate_max - 75) = ABS(heart_rate_min - 75)
      AND smax.hr_score < smin.hr_score
      THEN smin.hr_score
    END AS hr_score,
    CASE
      WHEN mbp_max IS NULL
      THEN NULL
      WHEN ABS(mbp_max - 90) > ABS(mbp_min - 90)
      THEN smax.mbp_score
      WHEN ABS(mbp_max - 90) < ABS(mbp_min - 90)
      THEN smin.mbp_score
      WHEN ABS(mbp_max - 90) = ABS(mbp_min - 90) AND smax.mbp_score >= smin.mbp_score
      THEN smax.mbp_score
      WHEN ABS(mbp_max - 90) = ABS(mbp_min - 90) AND smax.mbp_score < smin.mbp_score
      THEN smin.mbp_score
    END AS mbp_score,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN ABS(temperature_max - 38) > ABS(temperature_min - 38)
      THEN smax.temp_score
      WHEN ABS(temperature_max - 38) < ABS(temperature_min - 38)
      THEN smin.temp_score
      WHEN ABS(temperature_max - 38) = ABS(temperature_min - 38)
      AND smax.temp_score >= smin.temp_score
      THEN smax.temp_score
      WHEN ABS(temperature_max - 38) = ABS(temperature_min - 38)
      AND smax.temp_score < smin.temp_score
      THEN smin.temp_score
    END AS temp_score,
    CASE
      WHEN resp_rate_max IS NULL
      THEN NULL
      WHEN ABS(resp_rate_max - 19) > ABS(resp_rate_min - 19)
      THEN smax.resp_rate_score
      WHEN ABS(resp_rate_max - 19) < ABS(resp_rate_min - 19)
      THEN smin.resp_rate_score
      WHEN ABS(resp_rate_max - 19) = ABS(resp_rate_max - 19)
      AND smax.resp_rate_score >= smin.resp_rate_score
      THEN smax.resp_rate_score
      WHEN ABS(resp_rate_max - 19) = ABS(resp_rate_max - 19)
      AND smax.resp_rate_score < smin.resp_rate_score
      THEN smin.resp_rate_score
    END AS resp_rate_score,
    CASE
      WHEN hematocrit_max IS NULL
      THEN NULL
      WHEN ABS(hematocrit_max - 45.5) > ABS(hematocrit_min - 45.5)
      THEN smax.hematocrit_score
      WHEN ABS(hematocrit_max - 45.5) < ABS(hematocrit_min - 45.5)
      THEN smin.hematocrit_score
      WHEN ABS(hematocrit_max - 45.5) = ABS(hematocrit_max - 45.5)
      AND smax.hematocrit_score >= smin.hematocrit_score
      THEN smax.hematocrit_score
      WHEN ABS(hematocrit_max - 45.5) = ABS(hematocrit_max - 45.5)
      AND smax.hematocrit_score < smin.hematocrit_score
      THEN smin.hematocrit_score
    END AS hematocrit_score,
    CASE
      WHEN wbc_max IS NULL
      THEN NULL
      WHEN ABS(wbc_max - 11.5) > ABS(wbc_min - 11.5)
      THEN smax.wbc_score
      WHEN ABS(wbc_max - 11.5) < ABS(wbc_min - 11.5)
      THEN smin.wbc_score
      WHEN ABS(wbc_max - 11.5) = ABS(wbc_max - 11.5) AND smax.wbc_score >= smin.wbc_score
      THEN smax.wbc_score
      WHEN ABS(wbc_max - 11.5) = ABS(wbc_max - 11.5) AND smax.wbc_score < smin.wbc_score
      THEN smin.wbc_score
    END AS wbc_score,
    CASE
      WHEN creatinine_max IS NULL
      THEN NULL
      WHEN arf = 1
      THEN smax.creatinine_score
      WHEN ABS(creatinine_max - 1) > ABS(creatinine_min - 1)
      THEN smax.creatinine_score
      WHEN ABS(creatinine_max - 1) < ABS(creatinine_min - 1)
      THEN smin.creatinine_score
      WHEN smax.creatinine_score >= smin.creatinine_score
      THEN smax.creatinine_score
      WHEN smax.creatinine_score < smin.creatinine_score
      THEN smin.creatinine_score
    END AS creatinine_score,
    CASE WHEN bun_max IS NULL THEN NULL ELSE smax.bun_score END AS bun_score,
    CASE
      WHEN sodium_max IS NULL
      THEN NULL
      WHEN ABS(sodium_max - 145.5) > ABS(sodium_min - 145.5)
      THEN smax.sodium_score
      WHEN ABS(sodium_max - 145.5) < ABS(sodium_min - 145.5)
      THEN smin.sodium_score
      WHEN ABS(sodium_max - 145.5) = ABS(sodium_max - 145.5)
      AND smax.sodium_score >= smin.sodium_score
      THEN smax.sodium_score
      WHEN ABS(sodium_max - 145.5) = ABS(sodium_max - 145.5)
      AND smax.sodium_score < smin.sodium_score
      THEN smin.sodium_score
    END AS sodium_score,
    CASE
      WHEN albumin_max IS NULL
      THEN NULL
      WHEN ABS(albumin_max - 3.5) > ABS(albumin_min - 3.5)
      THEN smax.albumin_score
      WHEN ABS(albumin_max - 3.5) < ABS(albumin_min - 3.5)
      THEN smin.albumin_score
      WHEN ABS(albumin_max - 3.5) = ABS(albumin_max - 3.5)
      AND smax.albumin_score >= smin.albumin_score
      THEN smax.albumin_score
      WHEN ABS(albumin_max - 3.5) = ABS(albumin_max - 3.5)
      AND smax.albumin_score < smin.albumin_score
      THEN smin.albumin_score
    END AS albumin_score,
    CASE WHEN bilirubin_max IS NULL THEN NULL ELSE smax.bilirubin_score END AS bilirubin_score,
    CASE
      WHEN glucose_max IS NULL
      THEN NULL
      WHEN ABS(glucose_max - 130) > ABS(glucose_min - 130)
      THEN smax.glucose_score
      WHEN ABS(glucose_max - 130) < ABS(glucose_min - 130)
      THEN smin.glucose_score
      WHEN ABS(glucose_max - 130) = ABS(glucose_max - 130)
      AND smax.glucose_score >= smin.glucose_score
      THEN smax.glucose_score
      WHEN ABS(glucose_max - 130) = ABS(glucose_max - 130)
      AND smax.glucose_score < smin.glucose_score
      THEN smin.glucose_score
    END AS glucose_score,
    CASE
      WHEN urineoutput IS NULL
      THEN NULL
      WHEN urineoutput < 400
      THEN 15
      WHEN urineoutput < 600
      THEN 8
      WHEN urineoutput < 900
      THEN 7
      WHEN urineoutput < 1500
      THEN 5
      WHEN urineoutput < 2000
      THEN 4
      WHEN urineoutput < 4000
      THEN 0
      WHEN urineoutput >= 4000
      THEN 1
    END AS uo_score,
    CASE
      WHEN gcs_unable = 1
      THEN 0
      WHEN gcs_eyes = 1
      THEN CASE
        WHEN gcs_verbal = 1 AND gcs_motor IN (1, 2)
        THEN 48
        WHEN gcs_verbal = 1 AND gcs_motor IN (3, 4)
        THEN 33
        WHEN gcs_verbal = 1 AND gcs_motor IN (5, 6)
        THEN 16
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (1, 2)
        THEN 29
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (3, 4)
        THEN 24
        WHEN gcs_verbal IN (2, 3) AND gcs_motor >= 5
        THEN NULL
        WHEN gcs_verbal >= 4
        THEN NULL
      END
      WHEN gcs_eyes > 1
      THEN CASE
        WHEN gcs_verbal = 1 AND gcs_motor IN (1, 2)
        THEN 29
        WHEN gcs_verbal = 1 AND gcs_motor IN (3, 4)
        THEN 24
        WHEN gcs_verbal = 1 AND gcs_motor IN (5, 6)
        THEN 15
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (1, 2)
        THEN 29
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (3, 4)
        THEN 24
        WHEN gcs_verbal IN (2, 3) AND gcs_motor = 5
        THEN 13
        WHEN gcs_verbal IN (2, 3) AND gcs_motor = 6
        THEN 10
        WHEN gcs_verbal = 4 AND gcs_motor IN (1, 2, 3, 4)
        THEN 13
        WHEN gcs_verbal = 4 AND gcs_motor = 5
        THEN 8
        WHEN gcs_verbal = 4 AND gcs_motor = 6
        THEN 3
        WHEN gcs_verbal = 5 AND gcs_motor IN (1, 2, 3, 4, 5)
        THEN 3
        WHEN gcs_verbal = 5 AND gcs_motor = 6
        THEN 0
      END
      ELSE NULL
    END AS gcs_score,
    CASE
      WHEN pao2 IS NULL AND aado2 IS NULL
      THEN NULL
      WHEN NOT pao2 IS NULL
      THEN CASE WHEN pao2 < 50 THEN 15 WHEN pao2 < 70 THEN 5 WHEN pao2 < 80 THEN 2 ELSE 0 END
      WHEN NOT aado2 IS NULL
      THEN CASE
        WHEN aado2 < 100
        THEN 0
        WHEN aado2 < 250
        THEN 7
        WHEN aado2 < 350
        THEN 9
        WHEN aado2 < 500
        THEN 11
        WHEN aado2 >= 500
        THEN 14
        ELSE 0
      END
    END AS pao2_aado2_score
  FROM cohort AS co
  LEFT JOIN score_min AS smin
    ON co.stay_id = smin.stay_id
  LEFT JOIN score_max AS smax
    ON co.stay_id = smax.stay_id
), score AS (
  SELECT
    s.*,
    COALESCE(hr_score, 0) + COALESCE(mbp_score, 0) + COALESCE(temp_score, 0) + COALESCE(resp_rate_score, 0) + COALESCE(pao2_aado2_score, 0) + COALESCE(hematocrit_score, 0) + COALESCE(wbc_score, 0) + COALESCE(creatinine_score, 0) + COALESCE(uo_score, 0) + COALESCE(bun_score, 0) + COALESCE(sodium_score, 0) + COALESCE(albumin_score, 0) + COALESCE(bilirubin_score, 0) + COALESCE(glucose_score, 0) + COALESCE(acidbase_score, 0) + COALESCE(gcs_score, 0) AS apsiii
  FROM scorecomp AS s
)
SELECT
  ie.subject_id,
  ie.hadm_id,
  ie.stay_id,
  apsiii,
  1 / (
    1 + EXP(-(
      -4.4360 + 0.04726 * (
        apsiii
      )
    ))
  ) AS apsiii_prob,
  hr_score,
  mbp_score,
  temp_score,
  resp_rate_score,
  pao2_aado2_score,
  hematocrit_score,
  wbc_score,
  creatinine_score,
  uo_score,
  bun_score,
  sodium_score,
  albumin_score,
  bilirubin_score,
  glucose_score,
  acidbase_score,
  gcs_score
FROM mimiciv_icu.icustays AS ie
LEFT JOIN score AS s
  ON ie.stay_id = s.stay_id|'''[1:-1]

FILES['analysis/derived/sql/bg.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.bg; CREATE TABLE mimiciv_derived.bg AS
WITH bg AS (
  SELECT
    MAX(subject_id) AS subject_id,
    MAX(hadm_id) AS hadm_id,
    MAX(charttime) AS charttime,
    MAX(storetime) AS storetime,
    le.specimen_id,
    MAX(CASE WHEN itemid = 52033 THEN value ELSE NULL END) AS specimen,
    MAX(CASE WHEN itemid = 50801 THEN valuenum ELSE NULL END) AS aado2,
    MAX(CASE WHEN itemid = 50802 THEN valuenum ELSE NULL END) AS baseexcess,
    MAX(CASE WHEN itemid = 50803 THEN valuenum ELSE NULL END) AS bicarbonate,
    MAX(CASE WHEN itemid = 50804 THEN valuenum ELSE NULL END) AS totalco2,
    MAX(CASE WHEN itemid = 50805 THEN valuenum ELSE NULL END) AS carboxyhemoglobin,
    MAX(CASE WHEN itemid = 50806 THEN valuenum ELSE NULL END) AS chloride,
    MAX(CASE WHEN itemid = 50808 THEN valuenum ELSE NULL END) AS calcium,
    MAX(CASE WHEN itemid = 50809 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS glucose,
    MAX(CASE WHEN itemid = 50810 AND valuenum <= 100 THEN valuenum ELSE NULL END) AS hematocrit,
    MAX(CASE WHEN itemid = 50811 THEN valuenum ELSE NULL END) AS hemoglobin,
    MAX(CASE WHEN itemid = 50813 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS lactate,
    MAX(CASE WHEN itemid = 50814 THEN valuenum ELSE NULL END) AS methemoglobin,
    MAX(CASE WHEN itemid = 50815 THEN valuenum ELSE NULL END) AS o2flow,
    MAX(
      CASE
        WHEN itemid = 50816
        THEN CASE
          WHEN valuenum > 20 AND valuenum <= 100
          THEN valuenum
          WHEN valuenum > 0.2 AND valuenum <= 1.0
          THEN valuenum * 100.0
          ELSE NULL
        END
        ELSE NULL
      END
    ) AS fio2,
    MAX(CASE WHEN itemid = 50817 AND valuenum <= 100 THEN valuenum ELSE NULL END) AS so2,
    MAX(CASE WHEN itemid = 50818 THEN valuenum ELSE NULL END) AS pco2,
    MAX(CASE WHEN itemid = 50819 THEN valuenum ELSE NULL END) AS peep,
    MAX(CASE WHEN itemid = 50820 THEN valuenum ELSE NULL END) AS ph,
    MAX(CASE WHEN itemid = 50821 THEN valuenum ELSE NULL END) AS po2,
    MAX(CASE WHEN itemid = 50822 THEN valuenum ELSE NULL END) AS potassium,
    MAX(CASE WHEN itemid = 50823 THEN valuenum ELSE NULL END) AS requiredo2,
    MAX(CASE WHEN itemid = 50824 THEN valuenum ELSE NULL END) AS sodium,
    MAX(CASE WHEN itemid = 50825 THEN valuenum ELSE NULL END) AS temperature,
    MAX(CASE WHEN itemid = 50807 THEN value ELSE NULL END) AS comments
  FROM mimiciv_hosp.labevents AS le
  WHERE
    le.itemid IN (
      52033,
      50801,
      50802,
      50803,
      50804,
      50805,
      50806,
      50807,
      50808,
      50809,
      50810,
      50811,
      50813,
      50814,
      50815,
      50816,
      50817,
      50818,
      50819,
      50820,
      50821,
      50822,
      50823,
      50824,
      50825
    )
  GROUP BY
    le.specimen_id
), stg_spo2 AS (
  SELECT
    subject_id,
    charttime,
    AVG(valuenum) AS spo2
  FROM mimiciv_icu.chartevents
  WHERE
    itemid = 220277 AND valuenum > 0 AND valuenum <= 100
  GROUP BY
    subject_id,
    charttime
), stg_fio2 AS (
  SELECT
    subject_id,
    charttime,
    MAX(
      CASE
        WHEN valuenum > 0.2 AND valuenum <= 1
        THEN valuenum * 100
        WHEN valuenum > 1 AND valuenum < 20
        THEN NULL
        WHEN valuenum >= 20 AND valuenum <= 100
        THEN valuenum
        ELSE NULL
      END
    ) AS fio2_chartevents
  FROM mimiciv_icu.chartevents
  WHERE
    itemid = 223835 AND valuenum > 0 AND valuenum <= 100
  GROUP BY
    subject_id,
    charttime
), stg2 AS (
  SELECT
    bg.*,
    ROW_NUMBER() OVER (PARTITION BY bg.specimen_id ORDER BY s1.charttime DESC) AS lastrowspo2,
    s1.spo2
  FROM bg
  LEFT JOIN stg_spo2 AS s1
    ON bg.subject_id = s1.subject_id
    AND s1.charttime BETWEEN bg.charttime - INTERVAL '2' HOUR AND bg.charttime
  WHERE
    NOT bg.po2 IS NULL
), stg3 AS (
  SELECT
    bg.*,
    ROW_NUMBER() OVER (PARTITION BY bg.specimen_id ORDER BY s2.charttime DESC) AS lastrowfio2,
    s2.fio2_chartevents
  FROM stg2 AS bg
  LEFT JOIN stg_fio2 AS s2
    ON bg.subject_id = s2.subject_id
    AND s2.charttime >= bg.charttime - INTERVAL '4' HOUR
    AND s2.charttime <= bg.charttime
    AND s2.fio2_chartevents > 0
  WHERE
    bg.lastrowspo2 = 1
)
SELECT
  stg3.subject_id,
  stg3.hadm_id,
  stg3.charttime,
  specimen,
  so2,
  po2,
  pco2,
  fio2_chartevents,
  fio2,
  aado2,
  ROUND(
    CAST(CASE
      WHEN po2 IS NULL OR pco2 IS NULL
      THEN NULL
      WHEN NOT fio2 IS NULL
      THEN (
        fio2 / 100
      ) * (
        760 - 47
      ) - (
        pco2 / 0.8
      ) - po2
      WHEN NOT fio2_chartevents IS NULL
      THEN (
        fio2_chartevents / 100
      ) * (
        760 - 47
      ) - (
        pco2 / 0.8
      ) - po2
      ELSE NULL
    END AS DECIMAL(38, 9)),
    4
  ) AS aado2_calc,
  CASE
    WHEN po2 IS NULL
    THEN NULL
    WHEN NOT fio2 IS NULL
    THEN 100 * po2 / fio2
    WHEN NOT fio2_chartevents IS NULL
    THEN 100 * po2 / fio2_chartevents
    ELSE NULL
  END AS pao2fio2ratio,
  ph,
  baseexcess,
  bicarbonate,
  totalco2,
  hematocrit,
  hemoglobin,
  carboxyhemoglobin,
  methemoglobin,
  chloride,
  calcium,
  temperature,
  potassium,
  sodium,
  lactate,
  glucose
FROM stg3
WHERE
  lastrowfio2 = 1|'''[1:-1]

FILES['analysis/derived/sql/charlson.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.charlson; CREATE TABLE mimiciv_derived.charlson AS
WITH diag AS (
  SELECT
    hadm_id,
    CASE WHEN icd_version = 9 THEN icd_code ELSE NULL END AS icd9_code,
    CASE WHEN icd_version = 10 THEN icd_code ELSE NULL END AS icd10_code
  FROM mimiciv_hosp.diagnoses_icd
), com AS (
  SELECT
    ad.hadm_id,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('410', '412')
        OR SUBSTRING(icd10_code, 1, 3) IN ('I21', 'I22')
        OR SUBSTRING(icd10_code, 1, 4) = 'I252'
        THEN 1
        ELSE 0
      END
    ) AS myocardial_infarct,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) = '428'
        OR SUBSTRING(icd9_code, 1, 5) IN (
          '39891',
          '40201',
          '40211',
          '40291',
          '40401',
          '40403',
          '40411',
          '40413',
          '40491',
          '40493'
        )
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '4254' AND '4259'
        OR SUBSTRING(icd10_code, 1, 3) IN ('I43', 'I50')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I099',
          'I110',
          'I130',
          'I132',
          'I255',
          'I420',
          'I425',
          'I426',
          'I427',
          'I428',
          'I429',
          'P290'
        )
        THEN 1
        ELSE 0
      END
    ) AS congestive_heart_failure,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('440', '441')
        OR SUBSTRING(icd9_code, 1, 4) IN ('0930', '4373', '4471', '5571', '5579', 'V434')
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '4431' AND '4439'
        OR SUBSTRING(icd10_code, 1, 3) IN ('I70', 'I71')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I731',
          'I738',
          'I739',
          'I771',
          'I790',
          'I792',
          'K551',
          'K558',
          'K559',
          'Z958',
          'Z959'
        )
        THEN 1
        ELSE 0
      END
    ) AS peripheral_vascular_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) BETWEEN '430' AND '438'
        OR SUBSTRING(icd9_code, 1, 5) = '36234'
        OR SUBSTRING(icd10_code, 1, 3) IN ('G45', 'G46')
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'I60' AND 'I69'
        OR SUBSTRING(icd10_code, 1, 4) = 'H340'
        THEN 1
        ELSE 0
      END
    ) AS cerebrovascular_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) = '290'
        OR SUBSTRING(icd9_code, 1, 4) IN ('2941', '3312')
        OR SUBSTRING(icd10_code, 1, 3) IN ('F00', 'F01', 'F02', 'F03', 'G30')
        OR SUBSTRING(icd10_code, 1, 4) IN ('F051', 'G311')
        THEN 1
        ELSE 0
      END
    ) AS dementia,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) BETWEEN '490' AND '505'
        OR SUBSTRING(icd9_code, 1, 4) IN ('4168', '4169', '5064', '5081', '5088')
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'J40' AND 'J47'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'J60' AND 'J67'
        OR SUBSTRING(icd10_code, 1, 4) IN ('I278', 'I279', 'J684', 'J701', 'J703')
        THEN 1
        ELSE 0
      END
    ) AS chronic_pulmonary_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) = '725'
        OR SUBSTRING(icd9_code, 1, 4) IN ('4465', '7100', '7101', '7102', '7103', '7104', '7140', '7141', '7142', '7148')
        OR SUBSTRING(icd10_code, 1, 3) IN ('M05', 'M06', 'M32', 'M33', 'M34')
        OR SUBSTRING(icd10_code, 1, 4) IN ('M315', 'M351', 'M353', 'M360')
        THEN 1
        ELSE 0
      END
    ) AS rheumatic_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('531', '532', '533', '534')
        OR SUBSTRING(icd10_code, 1, 3) IN ('K25', 'K26', 'K27', 'K28')
        THEN 1
        ELSE 0
      END
    ) AS peptic_ulcer_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('570', '571')
        OR SUBSTRING(icd9_code, 1, 4) IN ('0706', '0709', '5733', '5734', '5738', '5739', 'V427')
        OR SUBSTRING(icd9_code, 1, 5) IN ('07022', '07023', '07032', '07033', '07044', '07054')
        OR SUBSTRING(icd10_code, 1, 3) IN ('B18', 'K73', 'K74')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'K700',
          'K701',
          'K702',
          'K703',
          'K709',
          'K713',
          'K714',
          'K715',
          'K717',
          'K760',
          'K762',
          'K763',
          'K764',
          'K768',
          'K769',
          'Z944'
        )
        THEN 1
        ELSE 0
      END
    ) AS mild_liver_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 4) IN ('2500', '2501', '2502', '2503', '2508', '2509')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'E100',
          'E101',
          'E106',
          'E108',
          'E109',
          'E110',
          'E111',
          'E116',
          'E118',
          'E119',
          'E120',
          'E121',
          'E126',
          'E128',
          'E129',
          'E130',
          'E131',
          'E136',
          'E138',
          'E139',
          'E140',
          'E141',
          'E146',
          'E148',
          'E149'
        )
        THEN 1
        ELSE 0
      END
    ) AS diabetes_without_cc,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 4) IN ('2504', '2505', '2506', '2507')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'E102',
          'E103',
          'E104',
          'E105',
          'E107',
          'E112',
          'E113',
          'E114',
          'E115',
          'E117',
          'E122',
          'E123',
          'E124',
          'E125',
          'E127',
          'E132',
          'E133',
          'E134',
          'E135',
          'E137',
          'E142',
          'E143',
          'E144',
          'E145',
          'E147'
        )
        THEN 1
        ELSE 0
      END
    ) AS diabetes_with_cc,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('342', '343')
        OR SUBSTRING(icd9_code, 1, 4) IN ('3341', '3440', '3441', '3442', '3443', '3444', '3445', '3446', '3449')
        OR SUBSTRING(icd10_code, 1, 3) IN ('G81', 'G82')
        OR SUBSTRING(icd10_code, 1, 4) IN ('G041', 'G114', 'G801', 'G802', 'G830', 'G831', 'G832', 'G833', 'G834', 'G839')
        THEN 1
        ELSE 0
      END
    ) AS paraplegia,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('582', '585', '586', 'V56')
        OR SUBSTRING(icd9_code, 1, 4) IN ('5880', 'V420', 'V451')
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '5830' AND '5837'
        OR SUBSTRING(icd9_code, 1, 5) IN ('40301', '40311', '40391', '40402', '40403', '40412', '40413', '40492', '40493')
        OR SUBSTRING(icd10_code, 1, 3) IN ('N18', 'N19')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I120',
          'I131',
          'N032',
          'N033',
          'N034',
          'N035',
          'N036',
          'N037',
          'N052',
          'N053',
          'N054',
          'N055',
          'N056',
          'N057',
          'N250',
          'Z490',
          'Z491',
          'Z492',
          'Z940',
          'Z992'
        )
        THEN 1
        ELSE 0
      END
    ) AS renal_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) BETWEEN '140' AND '172'
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '1740' AND '1958'
        OR SUBSTRING(icd9_code, 1, 3) BETWEEN '200' AND '208'
        OR SUBSTRING(icd9_code, 1, 4) = '2386'
        OR SUBSTRING(icd10_code, 1, 3) IN ('C43', 'C88')
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C00' AND 'C26'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C30' AND 'C34'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C37' AND 'C41'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C45' AND 'C58'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C60' AND 'C76'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C81' AND 'C85'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C90' AND 'C97'
        THEN 1
        ELSE 0
      END
    ) AS malignant_cancer,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 4) IN ('4560', '4561', '4562')
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '5722' AND '5728'
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I850',
          'I859',
          'I864',
          'I982',
          'K704',
          'K711',
          'K721',
          'K729',
          'K765',
          'K766',
          'K767'
        )
        THEN 1
        ELSE 0
      END
    ) AS severe_liver_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('196', '197', '198', '199')
        OR SUBSTRING(icd10_code, 1, 3) IN ('C77', 'C78', 'C79', 'C80')
        THEN 1
        ELSE 0
      END
    ) AS metastatic_solid_tumor,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('042', '043', '044')
        OR SUBSTRING(icd10_code, 1, 3) IN ('B20', 'B21', 'B22', 'B24')
        THEN 1
        ELSE 0
      END
    ) AS aids
  FROM mimiciv_hosp.admissions AS ad
  LEFT JOIN diag
    ON ad.hadm_id = diag.hadm_id
  GROUP BY
    ad.hadm_id
), ag AS (
  SELECT
    hadm_id,
    age,
    CASE
      WHEN age < 50
      THEN 0
      WHEN age < 60
      THEN 1
      WHEN age < 70
      THEN 2
      WHEN age < 80
      THEN 3
      ELSE 4
    END AS age_score
  FROM mimiciv_derived.age
)
SELECT
  ad.subject_id,
  ad.hadm_id,
  ag.age_score,
  myocardial_infarct,
  congestive_heart_failure,
  peripheral_vascular_disease,
  cerebrovascular_disease,
  dementia,
  chronic_pulmonary_disease,
  rheumatic_disease,
  peptic_ulcer_disease,
  mild_liver_disease,
  diabetes_without_cc,
  diabetes_with_cc,
  paraplegia,
  renal_disease,
  malignant_cancer,
  severe_liver_disease,
  metastatic_solid_tumor,
  aids,
  age_score + myocardial_infarct + congestive_heart_failure + peripheral_vascular_disease + cerebrovascular_disease + dementia + chronic_pulmonary_disease + rheumatic_disease + peptic_ulcer_disease + CASE
    WHEN mild_liver_disease IS NULL OR (
      3 * severe_liver_disease
    ) IS NULL
    THEN NULL
    ELSE GREATEST(mild_liver_disease, 3 * severe_liver_disease)
  END + CASE
    WHEN (
      2 * diabetes_with_cc
    ) IS NULL OR diabetes_without_cc IS NULL
    THEN NULL
    ELSE GREATEST(2 * diabetes_with_cc, diabetes_without_cc)
  END + CASE
    WHEN (
      2 * malignant_cancer
    ) IS NULL OR (
      6 * metastatic_solid_tumor
    ) IS NULL
    THEN NULL
    ELSE GREATEST(2 * malignant_cancer, 6 * metastatic_solid_tumor)
  END + 2 * paraplegia + 2 * renal_disease + 6 * aids AS charlson_comorbidity_index
FROM mimiciv_hosp.admissions AS ad
LEFT JOIN com
  ON ad.hadm_id = com.hadm_id
LEFT JOIN ag
  ON com.hadm_id = ag.hadm_id|'''[1:-1]

FILES['analysis/derived/sql/chemistry.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.chemistry; CREATE TABLE mimiciv_derived.chemistry AS
SELECT
  MAX(subject_id) AS subject_id,
  MAX(hadm_id) AS hadm_id,
  MAX(charttime) AS charttime,
  le.specimen_id,
  MAX(CASE WHEN itemid = 50862 AND valuenum <= 10 THEN valuenum ELSE NULL END) AS albumin,
  MAX(CASE WHEN itemid = 50930 AND valuenum <= 10 THEN valuenum ELSE NULL END) AS globulin,
  MAX(CASE WHEN itemid = 50976 AND valuenum <= 20 THEN valuenum ELSE NULL END) AS total_protein,
  MAX(CASE WHEN itemid = 50868 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS aniongap,
  MAX(CASE WHEN itemid = 50882 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS bicarbonate,
  MAX(CASE WHEN itemid = 51006 AND valuenum <= 300 THEN valuenum ELSE NULL END) AS bun,
  MAX(CASE WHEN itemid = 50893 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS calcium,
  MAX(CASE WHEN itemid = 50902 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS chloride,
  MAX(CASE WHEN itemid = 50912 AND valuenum <= 150 THEN valuenum ELSE NULL END) AS creatinine,
  MAX(CASE WHEN itemid = 50931 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS glucose,
  MAX(CASE WHEN itemid = 50983 AND valuenum <= 200 THEN valuenum ELSE NULL END) AS sodium,
  MAX(CASE WHEN itemid = 50971 AND valuenum <= 30 THEN valuenum ELSE NULL END) AS potassium
FROM mimiciv_hosp.labevents AS le
WHERE
  le.itemid IN (
    50862,
    50930,
    50976,
    50868,
    50882,
    50893,
    50912,
    50902,
    50931,
    50971,
    50983,
    51006
  )
  AND NOT valuenum IS NULL
  AND (
    valuenum > 0 OR itemid = 50868
  )
GROUP BY
  le.specimen_id|'''[1:-1]

FILES['analysis/derived/sql/complete_blood_count.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.complete_blood_count; CREATE TABLE mimiciv_derived.complete_blood_count AS
SELECT
  MAX(subject_id) AS subject_id,
  MAX(hadm_id) AS hadm_id,
  MAX(charttime) AS charttime,
  le.specimen_id,
  MAX(CASE WHEN itemid = 51221 THEN valuenum ELSE NULL END) AS hematocrit,
  MAX(CASE WHEN itemid = 51222 THEN valuenum ELSE NULL END) AS hemoglobin,
  MAX(CASE WHEN itemid = 51248 THEN valuenum ELSE NULL END) AS mch,
  MAX(CASE WHEN itemid = 51249 THEN valuenum ELSE NULL END) AS mchc,
  MAX(CASE WHEN itemid = 51250 THEN valuenum ELSE NULL END) AS mcv,
  MAX(CASE WHEN itemid = 51265 THEN valuenum ELSE NULL END) AS platelet,
  MAX(CASE WHEN itemid = 51279 THEN valuenum ELSE NULL END) AS rbc,
  MAX(CASE WHEN itemid = 51277 THEN valuenum ELSE NULL END) AS rdw,
  MAX(CASE WHEN itemid = 52159 THEN valuenum ELSE NULL END) AS rdwsd,
  MAX(CASE WHEN itemid = 51301 THEN valuenum ELSE NULL END) AS wbc
FROM mimiciv_hosp.labevents AS le
WHERE
  le.itemid IN (51221, 51222, 51248, 51249, 51250, 51265, 51279, 51277, 52159, 51301)
  AND NOT valuenum IS NULL
  AND valuenum > 0
GROUP BY
  le.specimen_id|'''[1:-1]

FILES['analysis/derived/sql/dobutamine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.dobutamine; CREATE TABLE mimiciv_derived.dobutamine AS
SELECT
  stay_id,
  linkorderid,
  rate AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221653|'''[1:-1]

FILES['analysis/derived/sql/dopamine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.dopamine; CREATE TABLE mimiciv_derived.dopamine AS
SELECT
  stay_id,
  linkorderid,
  rate AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221662|'''[1:-1]

FILES['analysis/derived/sql/enzyme.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.enzyme; CREATE TABLE mimiciv_derived.enzyme AS
SELECT
  MAX(subject_id) AS subject_id,
  MAX(hadm_id) AS hadm_id,
  MAX(charttime) AS charttime,
  le.specimen_id,
  MAX(CASE WHEN itemid = 50861 THEN valuenum ELSE NULL END) AS alt,
  MAX(CASE WHEN itemid = 50863 THEN valuenum ELSE NULL END) AS alp,
  MAX(CASE WHEN itemid = 50878 THEN valuenum ELSE NULL END) AS ast,
  MAX(CASE WHEN itemid = 50867 THEN valuenum ELSE NULL END) AS amylase,
  MAX(CASE WHEN itemid = 50885 THEN valuenum ELSE NULL END) AS bilirubin_total,
  MAX(CASE WHEN itemid = 50883 THEN valuenum ELSE NULL END) AS bilirubin_direct,
  MAX(CASE WHEN itemid = 50884 THEN valuenum ELSE NULL END) AS bilirubin_indirect,
  MAX(CASE WHEN itemid = 50910 THEN valuenum ELSE NULL END) AS ck_cpk,
  MAX(CASE WHEN itemid = 50911 THEN valuenum ELSE NULL END) AS ck_mb,
  MAX(CASE WHEN itemid = 50927 THEN valuenum ELSE NULL END) AS ggt,
  MAX(CASE WHEN itemid = 50954 THEN valuenum ELSE NULL END) AS ld_ldh
FROM mimiciv_hosp.labevents AS le
WHERE
  le.itemid IN (50861, 50863, 50878, 50867, 50885, 50884, 50883, 50910, 50911, 50927, 50954)
  AND NOT valuenum IS NULL
  AND valuenum > 0
GROUP BY
  le.specimen_id|'''[1:-1]

FILES['analysis/derived/sql/epinephrine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.epinephrine; CREATE TABLE mimiciv_derived.epinephrine AS
SELECT
  stay_id,
  linkorderid,
  rate AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221289|'''[1:-1]

FILES['analysis/derived/sql/first_day_gcs.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_gcs; CREATE TABLE mimiciv_derived.first_day_gcs AS
WITH gcs_final AS (
  SELECT
    ie.subject_id,
    ie.stay_id,
    g.gcs,
    g.gcs_motor,
    g.gcs_verbal,
    g.gcs_eyes,
    g.gcs_unable,
    ROW_NUMBER() OVER (PARTITION BY g.stay_id ORDER BY g.gcs ASC, g.charttime DESC) AS gcs_seq
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.gcs AS g
    ON ie.stay_id = g.stay_id
    AND g.charttime >= ie.intime - INTERVAL '6' HOUR
    AND g.charttime <= ie.intime + INTERVAL '1' DAY
)
SELECT
  ie.subject_id,
  ie.stay_id,
  gcs AS gcs_min,
  gcs_motor,
  gcs_verbal,
  gcs_eyes,
  gcs_unable
FROM mimiciv_icu.icustays AS ie
LEFT JOIN gcs_final AS gs
  ON ie.stay_id = gs.stay_id AND gs.gcs_seq = 1|'''[1:-1]

FILES['analysis/derived/sql/first_day_lab.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_lab; CREATE TABLE mimiciv_derived.first_day_lab AS
WITH cbc AS (
  SELECT
    ie.stay_id,
    MIN(hematocrit) AS hematocrit_min,
    MAX(hematocrit) AS hematocrit_max,
    MIN(hemoglobin) AS hemoglobin_min,
    MAX(hemoglobin) AS hemoglobin_max,
    MIN(platelet) AS platelets_min,
    MAX(platelet) AS platelets_max,
    MIN(wbc) AS wbc_min,
    MAX(wbc) AS wbc_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.complete_blood_count AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), chem AS (
  SELECT
    ie.stay_id,
    MIN(albumin) AS albumin_min,
    MAX(albumin) AS albumin_max,
    MIN(globulin) AS globulin_min,
    MAX(globulin) AS globulin_max,
    MIN(total_protein) AS total_protein_min,
    MAX(total_protein) AS total_protein_max,
    MIN(aniongap) AS aniongap_min,
    MAX(aniongap) AS aniongap_max,
    MIN(bicarbonate) AS bicarbonate_min,
    MAX(bicarbonate) AS bicarbonate_max,
    MIN(bun) AS bun_min,
    MAX(bun) AS bun_max,
    MIN(calcium) AS calcium_min,
    MAX(calcium) AS calcium_max,
    MIN(chloride) AS chloride_min,
    MAX(chloride) AS chloride_max,
    MIN(creatinine) AS creatinine_min,
    MAX(creatinine) AS creatinine_max,
    MIN(glucose) AS glucose_min,
    MAX(glucose) AS glucose_max,
    MIN(sodium) AS sodium_min,
    MAX(sodium) AS sodium_max,
    MIN(potassium) AS potassium_min,
    MAX(potassium) AS potassium_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.chemistry AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), diff AS (
  SELECT
    ie.stay_id,
    MIN(basophils_abs) AS abs_basophils_min,
    MAX(basophils_abs) AS abs_basophils_max,
    MIN(eosinophils_abs) AS abs_eosinophils_min,
    MAX(eosinophils_abs) AS abs_eosinophils_max,
    MIN(lymphocytes_abs) AS abs_lymphocytes_min,
    MAX(lymphocytes_abs) AS abs_lymphocytes_max,
    MIN(monocytes_abs) AS abs_monocytes_min,
    MAX(monocytes_abs) AS abs_monocytes_max,
    MIN(neutrophils_abs) AS abs_neutrophils_min,
    MAX(neutrophils_abs) AS abs_neutrophils_max,
    MIN(atypical_lymphocytes) AS atyps_min,
    MAX(atypical_lymphocytes) AS atyps_max,
    MIN(bands) AS bands_min,
    MAX(bands) AS bands_max,
    MIN(immature_granulocytes) AS imm_granulocytes_min,
    MAX(immature_granulocytes) AS imm_granulocytes_max,
    MIN(metamyelocytes) AS metas_min,
    MAX(metamyelocytes) AS metas_max,
    MIN(nrbc) AS nrbc_min,
    MAX(nrbc) AS nrbc_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.blood_differential AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), coag AS (
  SELECT
    ie.stay_id,
    MIN(d_dimer) AS d_dimer_min,
    MAX(d_dimer) AS d_dimer_max,
    MIN(fibrinogen) AS fibrinogen_min,
    MAX(fibrinogen) AS fibrinogen_max,
    MIN(thrombin) AS thrombin_min,
    MAX(thrombin) AS thrombin_max,
    MIN(inr) AS inr_min,
    MAX(inr) AS inr_max,
    MIN(pt) AS pt_min,
    MAX(pt) AS pt_max,
    MIN(ptt) AS ptt_min,
    MAX(ptt) AS ptt_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.coagulation AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), enz AS (
  SELECT
    ie.stay_id,
    MIN(alt) AS alt_min,
    MAX(alt) AS alt_max,
    MIN(alp) AS alp_min,
    MAX(alp) AS alp_max,
    MIN(ast) AS ast_min,
    MAX(ast) AS ast_max,
    MIN(amylase) AS amylase_min,
    MAX(amylase) AS amylase_max,
    MIN(bilirubin_total) AS bilirubin_total_min,
    MAX(bilirubin_total) AS bilirubin_total_max,
    MIN(bilirubin_direct) AS bilirubin_direct_min,
    MAX(bilirubin_direct) AS bilirubin_direct_max,
    MIN(bilirubin_indirect) AS bilirubin_indirect_min,
    MAX(bilirubin_indirect) AS bilirubin_indirect_max,
    MIN(ck_cpk) AS ck_cpk_min,
    MAX(ck_cpk) AS ck_cpk_max,
    MIN(ck_mb) AS ck_mb_min,
    MAX(ck_mb) AS ck_mb_max,
    MIN(ggt) AS ggt_min,
    MAX(ggt) AS ggt_max,
    MIN(ld_ldh) AS ld_ldh_min,
    MAX(ld_ldh) AS ld_ldh_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.enzyme AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
)
SELECT
  ie.subject_id,
  ie.stay_id,
  hematocrit_min,
  hematocrit_max,
  hemoglobin_min,
  hemoglobin_max,
  platelets_min,
  platelets_max,
  wbc_min,
  wbc_max,
  albumin_min,
  albumin_max,
  globulin_min,
  globulin_max,
  total_protein_min,
  total_protein_max,
  aniongap_min,
  aniongap_max,
  bicarbonate_min,
  bicarbonate_max,
  bun_min,
  bun_max,
  calcium_min,
  calcium_max,
  chloride_min,
  chloride_max,
  creatinine_min,
  creatinine_max,
  glucose_min,
  glucose_max,
  sodium_min,
  sodium_max,
  potassium_min,
  potassium_max,
  abs_basophils_min,
  abs_basophils_max,
  abs_eosinophils_min,
  abs_eosinophils_max,
  abs_lymphocytes_min,
  abs_lymphocytes_max,
  abs_monocytes_min,
  abs_monocytes_max,
  abs_neutrophils_min,
  abs_neutrophils_max,
  atyps_min,
  atyps_max,
  bands_min,
  bands_max,
  imm_granulocytes_min,
  imm_granulocytes_max,
  metas_min,
  metas_max,
  nrbc_min,
  nrbc_max,
  d_dimer_min,
  d_dimer_max,
  fibrinogen_min,
  fibrinogen_max,
  thrombin_min,
  thrombin_max,
  inr_min,
  inr_max,
  pt_min,
  pt_max,
  ptt_min,
  ptt_max,
  alt_min,
  alt_max,
  alp_min,
  alp_max,
  ast_min,
  ast_max,
  amylase_min,
  amylase_max,
  bilirubin_total_min,
  bilirubin_total_max,
  bilirubin_direct_min,
  bilirubin_direct_max,
  bilirubin_indirect_min,
  bilirubin_indirect_max,
  ck_cpk_min,
  ck_cpk_max,
  ck_mb_min,
  ck_mb_max,
  ggt_min,
  ggt_max,
  ld_ldh_min,
  ld_ldh_max
FROM mimiciv_icu.icustays AS ie
LEFT JOIN cbc
  ON ie.stay_id = cbc.stay_id
LEFT JOIN chem
  ON ie.stay_id = chem.stay_id
LEFT JOIN diff
  ON ie.stay_id = diff.stay_id
LEFT JOIN coag
  ON ie.stay_id = coag.stay_id
LEFT JOIN enz
  ON ie.stay_id = enz.stay_id|'''[1:-1]

FILES['analysis/derived/sql/first_day_sofa.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_sofa; CREATE TABLE mimiciv_derived.first_day_sofa AS
WITH vaso_stg AS (
  SELECT
    ie.stay_id,
    'norepinephrine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.norepinephrine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
  UNION ALL
  SELECT
    ie.stay_id,
    'epinephrine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.epinephrine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
  UNION ALL
  SELECT
    ie.stay_id,
    'dobutamine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.dobutamine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
  UNION ALL
  SELECT
    ie.stay_id,
    'dopamine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.dopamine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
), vaso_mv AS (
  SELECT
    ie.stay_id,
    MAX(CASE WHEN treatment = 'norepinephrine' THEN rate ELSE NULL END) AS rate_norepinephrine,
    MAX(CASE WHEN treatment = 'epinephrine' THEN rate ELSE NULL END) AS rate_epinephrine,
    MAX(CASE WHEN treatment = 'dopamine' THEN rate ELSE NULL END) AS rate_dopamine,
    MAX(CASE WHEN treatment = 'dobutamine' THEN rate ELSE NULL END) AS rate_dobutamine
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN vaso_stg AS v
    ON ie.stay_id = v.stay_id
  GROUP BY
    ie.stay_id
), pafi1 AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    bg.pao2fio2ratio,
    CASE WHEN NOT vd.stay_id IS NULL THEN 1 ELSE 0 END AS isvent
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.bg AS bg
    ON ie.subject_id = bg.subject_id
    AND bg.charttime >= ie.intime - INTERVAL '6' HOUR
    AND bg.charttime <= ie.intime + INTERVAL '1' DAY
    AND bg.specimen = 'ART.'
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
), pafi2 AS (
  SELECT
    stay_id,
    MIN(CASE WHEN isvent = 0 THEN pao2fio2ratio ELSE NULL END) AS pao2fio2_novent_min,
    MIN(CASE WHEN isvent = 1 THEN pao2fio2ratio ELSE NULL END) AS pao2fio2_vent_min
  FROM pafi1
  GROUP BY
    stay_id
), scorecomp AS (
  SELECT
    ie.stay_id,
    v.mbp_min,
    mv.rate_norepinephrine,
    mv.rate_epinephrine,
    mv.rate_dopamine,
    mv.rate_dobutamine,
    l.creatinine_max,
    l.bilirubin_total_max AS bilirubin_max,
    l.platelets_min AS platelet_min,
    pf.pao2fio2_novent_min,
    pf.pao2fio2_vent_min,
    uo.urineoutput,
    gcs.gcs_min
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN vaso_mv AS mv
    ON ie.stay_id = mv.stay_id
  LEFT JOIN pafi2 AS pf
    ON ie.stay_id = pf.stay_id
  LEFT JOIN mimiciv_derived.first_day_vitalsign AS v
    ON ie.stay_id = v.stay_id
  LEFT JOIN mimiciv_derived.first_day_lab AS l
    ON ie.stay_id = l.stay_id
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN mimiciv_derived.first_day_gcs AS gcs
    ON ie.stay_id = gcs.stay_id
), scorecalc AS (
  SELECT
    stay_id,
    CASE
      WHEN pao2fio2_vent_min < 100
      THEN 4
      WHEN pao2fio2_vent_min < 200
      THEN 3
      WHEN pao2fio2_novent_min < 300
      THEN 2
      WHEN pao2fio2_novent_min < 400
      THEN 1
      WHEN COALESCE(pao2fio2_vent_min, pao2fio2_novent_min) IS NULL
      THEN NULL
      ELSE 0
    END AS respiration,
    CASE
      WHEN platelet_min < 20
      THEN 4
      WHEN platelet_min < 50
      THEN 3
      WHEN platelet_min < 100
      THEN 2
      WHEN platelet_min < 150
      THEN 1
      WHEN platelet_min IS NULL
      THEN NULL
      ELSE 0
    END AS coagulation,
    CASE
      WHEN bilirubin_max >= 12.0
      THEN 4
      WHEN bilirubin_max >= 6.0
      THEN 3
      WHEN bilirubin_max >= 2.0
      THEN 2
      WHEN bilirubin_max >= 1.2
      THEN 1
      WHEN bilirubin_max IS NULL
      THEN NULL
      ELSE 0
    END AS liver,
    CASE
      WHEN rate_dopamine > 15 OR rate_epinephrine > 0.1 OR rate_norepinephrine > 0.1
      THEN 4
      WHEN rate_dopamine > 5 OR rate_epinephrine <= 0.1 OR rate_norepinephrine <= 0.1
      THEN 3
      WHEN rate_dopamine > 0 OR rate_dobutamine > 0
      THEN 2
      WHEN mbp_min < 70
      THEN 1
      WHEN COALESCE(mbp_min, rate_dopamine, rate_dobutamine, rate_epinephrine, rate_norepinephrine) IS NULL
      THEN NULL
      ELSE 0
    END AS cardiovascular,
    CASE
      WHEN (
        gcs_min >= 13 AND gcs_min <= 14
      )
      THEN 1
      WHEN (
        gcs_min >= 10 AND gcs_min <= 12
      )
      THEN 2
      WHEN (
        gcs_min >= 6 AND gcs_min <= 9
      )
      THEN 3
      WHEN gcs_min < 6
      THEN 4
      WHEN gcs_min IS NULL
      THEN NULL
      ELSE 0
    END AS cns,
    CASE
      WHEN (
        creatinine_max >= 5.0
      )
      THEN 4
      WHEN urineoutput < 200
      THEN 4
      WHEN (
        creatinine_max >= 3.5 AND creatinine_max < 5.0
      )
      THEN 3
      WHEN urineoutput < 500
      THEN 3
      WHEN (
        creatinine_max >= 2.0 AND creatinine_max < 3.5
      )
      THEN 2
      WHEN (
        creatinine_max >= 1.2 AND creatinine_max < 2.0
      )
      THEN 1
      WHEN COALESCE(urineoutput, creatinine_max) IS NULL
      THEN NULL
      ELSE 0
    END AS renal
  FROM scorecomp
)
SELECT
  ie.subject_id,
  ie.hadm_id,
  ie.stay_id,
  COALESCE(respiration, 0) + COALESCE(coagulation, 0) + COALESCE(liver, 0) + COALESCE(cardiovascular, 0) + COALESCE(cns, 0) + COALESCE(renal, 0) AS sofa,
  respiration,
  coagulation,
  liver,
  cardiovascular,
  cns,
  renal
FROM mimiciv_icu.icustays AS ie
LEFT JOIN scorecalc AS s
  ON ie.stay_id = s.stay_id|'''[1:-1]

FILES['analysis/derived/sql/first_day_urine_output.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_urine_output; CREATE TABLE mimiciv_derived.first_day_urine_output AS
SELECT
  ie.subject_id,
  ie.stay_id,
  SUM(urineoutput) AS urineoutput
FROM mimiciv_icu.icustays AS ie
LEFT JOIN mimiciv_derived.urine_output AS uo
  ON ie.stay_id = uo.stay_id
  AND uo.charttime >= ie.intime
  AND uo.charttime <= ie.intime + INTERVAL '1' DAY
GROUP BY
  ie.subject_id,
  ie.stay_id|'''[1:-1]

FILES['analysis/derived/sql/first_day_vitalsign.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_vitalsign; CREATE TABLE mimiciv_derived.first_day_vitalsign AS
SELECT
  ie.subject_id,
  ie.stay_id,
  MIN(heart_rate) AS heart_rate_min,
  MAX(heart_rate) AS heart_rate_max,
  AVG(heart_rate) AS heart_rate_mean,
  MIN(sbp) AS sbp_min,
  MAX(sbp) AS sbp_max,
  AVG(sbp) AS sbp_mean,
  MIN(dbp) AS dbp_min,
  MAX(dbp) AS dbp_max,
  AVG(dbp) AS dbp_mean,
  MIN(mbp) AS mbp_min,
  MAX(mbp) AS mbp_max,
  AVG(mbp) AS mbp_mean,
  MIN(resp_rate) AS resp_rate_min,
  MAX(resp_rate) AS resp_rate_max,
  AVG(resp_rate) AS resp_rate_mean,
  MIN(temperature) AS temperature_min,
  MAX(temperature) AS temperature_max,
  AVG(temperature) AS temperature_mean,
  MIN(spo2) AS spo2_min,
  MAX(spo2) AS spo2_max,
  AVG(spo2) AS spo2_mean,
  MIN(glucose) AS glucose_min,
  MAX(glucose) AS glucose_max,
  AVG(glucose) AS glucose_mean
FROM mimiciv_icu.icustays AS ie
LEFT JOIN mimiciv_derived.vitalsign AS ce
  ON ie.stay_id = ce.stay_id
  AND ce.charttime >= ie.intime - INTERVAL '6' HOUR
  AND ce.charttime <= ie.intime + INTERVAL '1' DAY
GROUP BY
  ie.subject_id,
  ie.stay_id|'''[1:-1]

FILES['analysis/derived/sql/gcs.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.gcs; CREATE TABLE mimiciv_derived.gcs AS
WITH base AS (
  SELECT
    subject_id,
    ce.stay_id,
    ce.charttime,
    MAX(CASE WHEN ce.itemid = 223901 THEN ce.valuenum ELSE NULL END) AS gcsmotor,
    MAX(
      CASE
        WHEN ce.itemid = 223900 AND ce.value = 'No Response-ETT'
        THEN 0
        WHEN ce.itemid = 223900
        THEN ce.valuenum
        ELSE NULL
      END
    ) AS gcsverbal,
    MAX(CASE WHEN ce.itemid = 220739 THEN ce.valuenum ELSE NULL END) AS gcseyes,
    MAX(CASE WHEN ce.itemid = 223900 AND ce.value = 'No Response-ETT' THEN 1 ELSE 0 END) AS endotrachflag,
    ROW_NUMBER() OVER (PARTITION BY ce.stay_id ORDER BY ce.charttime ASC NULLS FIRST) AS rn
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    ce.itemid IN (223900, 223901, 220739)
  GROUP BY
    ce.subject_id,
    ce.stay_id,
    ce.charttime
), gcs AS (
  SELECT
    b.*,
    b2.gcsverbal AS gcsverbalprev,
    b2.gcsmotor AS gcsmotorprev,
    b2.gcseyes AS gcseyesprev,
    CASE
      WHEN b.gcsverbal = 0
      THEN 15
      WHEN b.gcsverbal IS NULL AND b2.gcsverbal = 0
      THEN 15
      WHEN b2.gcsverbal = 0
      THEN COALESCE(b.gcsmotor, 6) + COALESCE(b.gcsverbal, 5) + COALESCE(b.gcseyes, 4)
      ELSE COALESCE(b.gcsmotor, COALESCE(b2.gcsmotor, 6)) + COALESCE(b.gcsverbal, COALESCE(b2.gcsverbal, 5)) + COALESCE(b.gcseyes, COALESCE(b2.gcseyes, 4))
    END AS gcs
  FROM base AS b
  LEFT JOIN base AS b2
    ON b.stay_id = b2.stay_id
    AND b.rn = b2.rn + 1
    AND b2.charttime > b.charttime - INTERVAL '6' HOUR
), gcs_stg AS (
  SELECT
    subject_id,
    gs.stay_id,
    gs.charttime,
    gcs,
    COALESCE(gcsmotor, gcsmotorprev) AS gcsmotor,
    COALESCE(gcsverbal, gcsverbalprev) AS gcsverbal,
    COALESCE(gcseyes, gcseyesprev) AS gcseyes,
    CASE WHEN COALESCE(gcsmotor, gcsmotorprev) IS NULL THEN 0 ELSE 1 END + CASE WHEN COALESCE(gcsverbal, gcsverbalprev) IS NULL THEN 0 ELSE 1 END + CASE WHEN COALESCE(gcseyes, gcseyesprev) IS NULL THEN 0 ELSE 1 END AS components_measured,
    endotrachflag
  FROM gcs AS gs
)
SELECT
  gs.subject_id,
  gs.stay_id,
  gs.charttime,
  gcs,
  gcsmotor AS gcs_motor,
  gcsverbal AS gcs_verbal,
  gcseyes AS gcs_eyes,
  endotrachflag AS gcs_unable
FROM gcs_stg AS gs|'''[1:-1]

FILES['analysis/derived/sql/icustay_hourly.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.icustay_hourly; CREATE TABLE mimiciv_derived.icustay_hourly AS
WITH all_hours AS (
  SELECT
    it.stay_id,
    CASE
      WHEN DATE_TRUNC('HOUR', CAST(it.intime_hr AS TIMESTAMP)) = it.intime_hr
      THEN it.intime_hr
      ELSE DATE_TRUNC('HOUR', CAST(it.intime_hr AS TIMESTAMP)) + INTERVAL '1' HOUR
    END AS endtime,
    GENERATE_SERIES(-24, CAST(CEIL(DATE_DIFF('HOUR', it.intime_hr, it.outtime_hr)) AS INT)) AS hrs
  FROM mimiciv_derived.icustay_times AS it
)
SELECT
  stay_id,
  CAST(hr_unnested AS BIGINT) AS hr,
  endtime + INTERVAL (CAST(hr_unnested AS BIGINT)) HOUR AS endtime
FROM all_hours
CROSS JOIN UNNEST(all_hours.hrs) AS _t0(hr_unnested)|'''[1:-1]

FILES['analysis/derived/sql/icustay_times.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.icustay_times; CREATE TABLE mimiciv_derived.icustay_times AS
WITH t1 AS (
  SELECT
    ce.stay_id,
    MIN(charttime) AS intime_hr,
    MAX(charttime) AS outtime_hr
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    ce.itemid = 220045
  GROUP BY
    ce.stay_id
)
SELECT
  ie.subject_id,
  ie.hadm_id,
  ie.stay_id,
  t1.intime_hr,
  t1.outtime_hr
FROM mimiciv_icu.icustays AS ie
LEFT JOIN t1
  ON ie.stay_id = t1.stay_id|'''[1:-1]

FILES['analysis/derived/sql/norepinephrine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.norepinephrine; CREATE TABLE mimiciv_derived.norepinephrine AS
SELECT
  stay_id,
  linkorderid,
  CASE
    WHEN rateuom = 'mg/kg/min' AND patientweight = 1
    THEN rate
    WHEN rateuom = 'mg/kg/min'
    THEN rate * 1000.0
    ELSE rate
  END AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221906|'''[1:-1]

FILES['analysis/derived/sql/oasis.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.oasis; CREATE TABLE mimiciv_derived.oasis AS
WITH surgflag AS (
  SELECT
    ie.stay_id,
    MAX(
      CASE
        WHEN LOWER(curr_service) LIKE '%surg%'
        THEN 1
        WHEN curr_service = 'ORTHO'
        THEN 1
        ELSE 0
      END
    ) AS surgical
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_hosp.services AS se
    ON ie.hadm_id = se.hadm_id AND se.transfertime < ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), vent AS (
  SELECT
    ie.stay_id,
    MAX(CASE WHEN NOT v.stay_id IS NULL THEN 1 ELSE 0 END) AS vent
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.ventilation AS v
    ON ie.stay_id = v.stay_id
    AND v.ventilation_status = 'InvasiveVent'
    AND (
      (
        v.starttime >= ie.intime AND v.starttime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.endtime >= ie.intime AND v.endtime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.starttime <= ie.intime AND v.endtime >= ie.intime + INTERVAL '1' DAY
      )
    )
  GROUP BY
    ie.stay_id
), cohort AS (
  SELECT
    ie.subject_id,
    ie.hadm_id,
    ie.stay_id,
    ie.intime,
    ie.outtime,
    adm.deathtime,
    DATE_DIFF('MINUTE', adm.admittime, ie.intime) AS preiculos,
    ag.age,
    gcs.gcs_min,
    vital.heart_rate_max,
    vital.heart_rate_min,
    vital.mbp_max,
    vital.mbp_min,
    vital.resp_rate_max,
    vital.resp_rate_min,
    vital.temperature_max,
    vital.temperature_min,
    vent.vent AS mechvent,
    uo.urineoutput,
    CASE
      WHEN adm.admission_type = 'ELECTIVE' AND sf.surgical = 1
      THEN 1
      WHEN adm.admission_type IS NULL OR sf.surgical IS NULL
      THEN NULL
      ELSE 0
    END AS electivesurgery,
    CASE
      WHEN adm.deathtime BETWEEN ie.intime AND ie.outtime
      THEN 1
      WHEN adm.deathtime <= ie.intime
      THEN 1
      WHEN adm.dischtime <= ie.outtime AND adm.discharge_location = 'DEAD/EXPIRED'
      THEN 1
      ELSE 0
    END AS icustay_expire_flag,
    adm.hospital_expire_flag
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_hosp.admissions AS adm
    ON ie.hadm_id = adm.hadm_id
  INNER JOIN mimiciv_hosp.patients AS pat
    ON ie.subject_id = pat.subject_id
  LEFT JOIN mimiciv_derived.age AS ag
    ON ie.hadm_id = ag.hadm_id
  LEFT JOIN surgflag AS sf
    ON ie.stay_id = sf.stay_id
  LEFT JOIN mimiciv_derived.first_day_gcs AS gcs
    ON ie.stay_id = gcs.stay_id
  LEFT JOIN mimiciv_derived.first_day_vitalsign AS vital
    ON ie.stay_id = vital.stay_id
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN vent
    ON ie.stay_id = vent.stay_id
), scorecomp AS (
  SELECT
    co.subject_id,
    co.hadm_id,
    co.stay_id,
    co.icustay_expire_flag,
    co.hospital_expire_flag,
    CASE
      WHEN preiculos IS NULL
      THEN NULL
      WHEN preiculos < 10.2
      THEN 5
      WHEN preiculos < 297
      THEN 3
      WHEN preiculos < 1440
      THEN 0
      WHEN preiculos < 18708
      THEN 2
      ELSE 1
    END AS preiculos_score,
    CASE
      WHEN age IS NULL
      THEN NULL
      WHEN age < 24
      THEN 0
      WHEN age <= 53
      THEN 3
      WHEN age <= 77
      THEN 6
      WHEN age <= 89
      THEN 9
      WHEN age >= 90
      THEN 7
      ELSE 0
    END AS age_score,
    CASE
      WHEN gcs_min IS NULL
      THEN NULL
      WHEN gcs_min <= 7
      THEN 10
      WHEN gcs_min < 14
      THEN 4
      WHEN gcs_min = 14
      THEN 3
      ELSE 0
    END AS gcs_score,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN heart_rate_max > 125
      THEN 6
      WHEN heart_rate_min < 33
      THEN 4
      WHEN heart_rate_max >= 107 AND heart_rate_max <= 125
      THEN 3
      WHEN heart_rate_max >= 89 AND heart_rate_max <= 106
      THEN 1
      ELSE 0
    END AS heart_rate_score,
    CASE
      WHEN mbp_min IS NULL
      THEN NULL
      WHEN mbp_min < 20.65
      THEN 4
      WHEN mbp_min < 51
      THEN 3
      WHEN mbp_max > 143.44
      THEN 3
      WHEN mbp_min >= 51 AND mbp_min < 61.33
      THEN 2
      ELSE 0
    END AS mbp_score,
    CASE
      WHEN resp_rate_min IS NULL
      THEN NULL
      WHEN resp_rate_min < 6
      THEN 10
      WHEN resp_rate_max > 44
      THEN 9
      WHEN resp_rate_max > 30
      THEN 6
      WHEN resp_rate_max > 22
      THEN 1
      WHEN resp_rate_min < 13
      THEN 1
      ELSE 0
    END AS resp_rate_score,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN temperature_max > 39.88
      THEN 6
      WHEN temperature_min >= 33.22 AND temperature_min <= 35.93
      THEN 4
      WHEN temperature_max >= 33.22 AND temperature_max <= 35.93
      THEN 4
      WHEN temperature_min < 33.22
      THEN 3
      WHEN temperature_min > 35.93 AND temperature_min <= 36.39
      THEN 2
      WHEN temperature_max >= 36.89 AND temperature_max <= 39.88
      THEN 2
      ELSE 0
    END AS temp_score,
    CASE
      WHEN urineoutput IS NULL
      THEN NULL
      WHEN urineoutput < 671.09
      THEN 10
      WHEN urineoutput > 6896.80
      THEN 8
      WHEN urineoutput >= 671.09 AND urineoutput <= 1426.99
      THEN 5
      WHEN urineoutput >= 1427.00 AND urineoutput <= 2544.14
      THEN 1
      ELSE 0
    END AS urineoutput_score,
    CASE WHEN mechvent IS NULL THEN NULL WHEN mechvent = 1 THEN 9 ELSE 0 END AS mechvent_score,
    CASE WHEN electivesurgery IS NULL THEN NULL WHEN electivesurgery = 1 THEN 0 ELSE 6 END AS electivesurgery_score,
    preiculos,
    age,
    gcs_min AS gcs,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN heart_rate_max > 125
      THEN heart_rate_max
      WHEN heart_rate_min < 33
      THEN heart_rate_min
      WHEN heart_rate_max >= 107 AND heart_rate_max <= 125
      THEN heart_rate_max
      WHEN heart_rate_max >= 89 AND heart_rate_max <= 106
      THEN heart_rate_max
      ELSE (
        heart_rate_min + heart_rate_max
      ) / 2
    END AS heartrate,
    CASE
      WHEN mbp_min IS NULL
      THEN NULL
      WHEN mbp_min < 20.65
      THEN mbp_min
      WHEN mbp_min < 51
      THEN mbp_min
      WHEN mbp_max > 143.44
      THEN mbp_max
      WHEN mbp_min >= 51 AND mbp_min < 61.33
      THEN mbp_min
      ELSE (
        mbp_min + mbp_max
      ) / 2
    END AS meanbp,
    CASE
      WHEN resp_rate_min IS NULL
      THEN NULL
      WHEN resp_rate_min < 6
      THEN resp_rate_min
      WHEN resp_rate_max > 44
      THEN resp_rate_max
      WHEN resp_rate_max > 30
      THEN resp_rate_max
      WHEN resp_rate_max > 22
      THEN resp_rate_max
      WHEN resp_rate_min < 13
      THEN resp_rate_min
      ELSE (
        resp_rate_min + resp_rate_max
      ) / 2
    END AS resprate,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN temperature_max > 39.88
      THEN temperature_max
      WHEN temperature_min >= 33.22 AND temperature_min <= 35.93
      THEN temperature_min
      WHEN temperature_max >= 33.22 AND temperature_max <= 35.93
      THEN temperature_max
      WHEN temperature_min < 33.22
      THEN temperature_min
      WHEN temperature_min > 35.93 AND temperature_min <= 36.39
      THEN temperature_min
      WHEN temperature_max >= 36.89 AND temperature_max <= 39.88
      THEN temperature_max
      ELSE (
        temperature_min + temperature_max
      ) / 2
    END AS temp,
    urineoutput,
    mechvent,
    electivesurgery
  FROM cohort AS co
), score AS (
  SELECT
    s.*,
    COALESCE(age_score, 0) + COALESCE(preiculos_score, 0) + COALESCE(gcs_score, 0) + COALESCE(heart_rate_score, 0) + COALESCE(mbp_score, 0) + COALESCE(resp_rate_score, 0) + COALESCE(temp_score, 0) + COALESCE(urineoutput_score, 0) + COALESCE(mechvent_score, 0) + COALESCE(electivesurgery_score, 0) AS oasis
  FROM scorecomp AS s
)
SELECT
  subject_id,
  hadm_id,
  stay_id,
  oasis,
  1 / (
    1 + EXP(-(
      -6.1746 + 0.1275 * (
        oasis
      )
    ))
  ) AS oasis_prob,
  age,
  age_score,
  preiculos,
  preiculos_score,
  gcs,
  gcs_score,
  heartrate,
  heart_rate_score,
  meanbp,
  mbp_score,
  resprate,
  resp_rate_score,
  temp,
  temp_score,
  urineoutput,
  urineoutput_score,
  mechvent,
  mechvent_score,
  electivesurgery,
  electivesurgery_score
FROM score|'''[1:-1]

FILES['analysis/derived/sql/oxygen_delivery.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.oxygen_delivery; CREATE TABLE mimiciv_derived.oxygen_delivery AS
WITH ce_stg1 AS (
  SELECT
    ce.subject_id,
    ce.stay_id,
    ce.charttime,
    CASE WHEN itemid IN (223834, 227582) THEN 223834 ELSE itemid END AS itemid,
    value,
    valuenum,
    valueuom,
    storetime
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    NOT ce.value IS NULL AND ce.itemid IN (223834, 227582, 227287)
), ce_stg2 AS (
  SELECT
    ce.subject_id,
    ce.stay_id,
    ce.charttime,
    itemid,
    value,
    valuenum,
    valueuom,
    ROW_NUMBER() OVER (PARTITION BY subject_id, charttime, itemid ORDER BY storetime DESC, valuenum DESC) AS rn
  FROM ce_stg1 AS ce
), o2 AS (
  SELECT
    subject_id,
    stay_id,
    charttime,
    itemid,
    value AS o2_device,
    ROW_NUMBER() OVER (PARTITION BY subject_id, charttime, itemid ORDER BY storetime DESC, value DESC) AS rn
  FROM mimiciv_icu.chartevents
  WHERE
    itemid = 226732
), stg AS (
  SELECT
    COALESCE(ce.subject_id, o2.subject_id) AS subject_id,
    COALESCE(ce.stay_id, o2.stay_id) AS stay_id,
    COALESCE(ce.charttime, o2.charttime) AS charttime,
    COALESCE(ce.itemid, o2.itemid) AS itemid,
    ce.value,
    ce.valuenum,
    o2.o2_device,
    o2.rn
  FROM ce_stg2 AS ce
  FULL OUTER JOIN o2
    ON ce.subject_id = o2.subject_id AND ce.charttime = o2.charttime
  WHERE
    ce.rn = 1
)
SELECT
  subject_id,
  MAX(stay_id) AS stay_id,
  charttime,
  MAX(CASE WHEN itemid = 223834 THEN valuenum ELSE NULL END) AS o2_flow,
  MAX(CASE WHEN itemid = 227287 THEN valuenum ELSE NULL END) AS o2_flow_additional,
  MAX(CASE WHEN rn = 1 THEN o2_device ELSE NULL END) AS o2_delivery_device_1,
  MAX(CASE WHEN rn = 2 THEN o2_device ELSE NULL END) AS o2_delivery_device_2,
  MAX(CASE WHEN rn = 3 THEN o2_device ELSE NULL END) AS o2_delivery_device_3,
  MAX(CASE WHEN rn = 4 THEN o2_device ELSE NULL END) AS o2_delivery_device_4
FROM stg
GROUP BY
  subject_id,
  charttime|'''[1:-1]

FILES['analysis/derived/sql/sapsii.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.sapsii; CREATE TABLE mimiciv_derived.sapsii AS
WITH co AS (
  SELECT
    subject_id,
    hadm_id,
    stay_id,
    intime AS starttime,
    intime + INTERVAL '24' HOUR AS endtime
  FROM mimiciv_icu.icustays
), cpap AS (
  SELECT
    co.subject_id,
    co.stay_id,
    CASE
      WHEN MIN(charttime - INTERVAL '1' HOUR) IS NULL OR co.starttime IS NULL
      THEN NULL
      ELSE GREATEST(MIN(charttime - INTERVAL '1' HOUR), co.starttime)
    END AS starttime,
    CASE
      WHEN MAX(charttime + INTERVAL '4' HOUR) IS NULL OR co.endtime IS NULL
      THEN NULL
      ELSE LEAST(MAX(charttime + INTERVAL '4' HOUR), co.endtime)
    END AS endtime,
    MAX(CASE WHEN REGEXP_MATCHES(LOWER(ce.value), '(cpap mask|bipap)') THEN 1 ELSE 0 END) AS cpap
  FROM co
  INNER JOIN mimiciv_icu.chartevents AS ce
    ON co.stay_id = ce.stay_id
    AND ce.charttime > co.starttime
    AND ce.charttime <= co.endtime
  WHERE
    ce.itemid = 226732 AND REGEXP_MATCHES(LOWER(ce.value), '(cpap mask|bipap)')
  GROUP BY
    co.subject_id,
    co.stay_id,
    co.starttime,
    co.endtime
), surgflag AS (
  SELECT
    adm.hadm_id,
    CASE WHEN LOWER(curr_service) LIKE '%surg%' THEN 1 ELSE 0 END AS surgical,
    ROW_NUMBER() OVER (PARTITION BY adm.hadm_id ORDER BY transfertime NULLS FIRST) AS serviceorder
  FROM mimiciv_hosp.admissions AS adm
  LEFT JOIN mimiciv_hosp.services AS se
    ON adm.hadm_id = se.hadm_id
), comorb AS (
  SELECT
    hadm_id,
    MAX(
      CASE
        WHEN icd_version = 9 AND SUBSTRING(icd_code, 1, 3) BETWEEN '042' AND '044'
        THEN 1
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) BETWEEN 'B20' AND 'B22'
        THEN 1
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) = 'B24'
        THEN 1
        ELSE 0
      END
    ) AS aids,
    MAX(
      CASE
        WHEN icd_version = 9
        THEN CASE
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20000' AND '20238'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20240' AND '20248'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20250' AND '20302'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20310' AND '20312'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20302' AND '20382'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20400' AND '20522'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20580' AND '20702'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20720' AND '20892'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 4) IN ('2386', '2733')
          THEN 1
          ELSE 0
        END
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) BETWEEN 'C81' AND 'C96'
        THEN 1
        ELSE 0
      END
    ) AS hem,
    MAX(
      CASE
        WHEN icd_version = 9
        THEN CASE
          WHEN SUBSTRING(icd_code, 1, 4) BETWEEN '1960' AND '1991'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20970' AND '20975'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) IN ('20979', '78951')
          THEN 1
          ELSE 0
        END
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) BETWEEN 'C77' AND 'C79'
        THEN 1
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 4) = 'C800'
        THEN 1
        ELSE 0
      END
    ) AS mets
  FROM mimiciv_hosp.diagnoses_icd
  GROUP BY
    hadm_id
), pafi1 AS (
  SELECT
    co.stay_id,
    bg.charttime,
    pao2fio2ratio AS pao2fio2,
    CASE WHEN NOT vd.stay_id IS NULL THEN 1 ELSE 0 END AS vent,
    CASE WHEN NOT cp.subject_id IS NULL THEN 1 ELSE 0 END AS cpap
  FROM co
  LEFT JOIN mimiciv_derived.bg AS bg
    ON co.subject_id = bg.subject_id
    AND bg.specimen = 'ART.'
    AND bg.charttime > co.starttime
    AND bg.charttime <= co.endtime
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON co.stay_id = vd.stay_id
    AND bg.charttime > vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  LEFT JOIN cpap AS cp
    ON bg.subject_id = cp.subject_id
    AND bg.charttime > cp.starttime
    AND bg.charttime <= cp.endtime
), pafi2 AS (
  SELECT
    stay_id,
    MIN(pao2fio2) AS pao2fio2_vent_min
  FROM pafi1
  WHERE
    vent = 1 OR cpap = 1
  GROUP BY
    stay_id
), gcs AS (
  SELECT
    co.stay_id,
    MIN(gcs.gcs) AS mingcs
  FROM co
  LEFT JOIN mimiciv_derived.gcs AS gcs
    ON co.stay_id = gcs.stay_id
    AND co.starttime < gcs.charttime
    AND gcs.charttime <= co.endtime
  GROUP BY
    co.stay_id
), vital AS (
  SELECT
    co.stay_id,
    MIN(vital.heart_rate) AS heartrate_min,
    MAX(vital.heart_rate) AS heartrate_max,
    MIN(vital.sbp) AS sysbp_min,
    MAX(vital.sbp) AS sysbp_max,
    MIN(vital.temperature) AS tempc_min,
    MAX(vital.temperature) AS tempc_max
  FROM co
  LEFT JOIN mimiciv_derived.vitalsign AS vital
    ON co.subject_id = vital.subject_id
    AND co.starttime < vital.charttime
    AND co.endtime >= vital.charttime
  GROUP BY
    co.stay_id
), uo AS (
  SELECT
    co.stay_id,
    SUM(uo.urineoutput) AS urineoutput
  FROM co
  LEFT JOIN mimiciv_derived.urine_output AS uo
    ON co.stay_id = uo.stay_id
    AND co.starttime < uo.charttime
    AND co.endtime >= uo.charttime
  GROUP BY
    co.stay_id
), labs AS (
  SELECT
    co.stay_id,
    MIN(labs.bun) AS bun_min,
    MAX(labs.bun) AS bun_max,
    MIN(labs.potassium) AS potassium_min,
    MAX(labs.potassium) AS potassium_max,
    MIN(labs.sodium) AS sodium_min,
    MAX(labs.sodium) AS sodium_max,
    MIN(labs.bicarbonate) AS bicarbonate_min,
    MAX(labs.bicarbonate) AS bicarbonate_max
  FROM co
  LEFT JOIN mimiciv_derived.chemistry AS labs
    ON co.subject_id = labs.subject_id
    AND co.starttime < labs.charttime
    AND co.endtime >= labs.charttime
  GROUP BY
    co.stay_id
), cbc AS (
  SELECT
    co.stay_id,
    MIN(cbc.wbc) AS wbc_min,
    MAX(cbc.wbc) AS wbc_max
  FROM co
  LEFT JOIN mimiciv_derived.complete_blood_count AS cbc
    ON co.subject_id = cbc.subject_id
    AND co.starttime < cbc.charttime
    AND co.endtime >= cbc.charttime
  GROUP BY
    co.stay_id
), enz AS (
  SELECT
    co.stay_id,
    MIN(enz.bilirubin_total) AS bilirubin_min,
    MAX(enz.bilirubin_total) AS bilirubin_max
  FROM co
  LEFT JOIN mimiciv_derived.enzyme AS enz
    ON co.subject_id = enz.subject_id
    AND co.starttime < enz.charttime
    AND co.endtime >= enz.charttime
  GROUP BY
    co.stay_id
), cohort AS (
  SELECT
    ie.subject_id,
    ie.hadm_id,
    ie.stay_id,
    ie.intime,
    ie.outtime,
    va.age,
    co.starttime,
    co.endtime,
    vital.heartrate_max,
    vital.heartrate_min,
    vital.sysbp_max,
    vital.sysbp_min,
    vital.tempc_max,
    vital.tempc_min,
    pf.pao2fio2_vent_min,
    uo.urineoutput,
    labs.bun_min,
    labs.bun_max,
    cbc.wbc_min,
    cbc.wbc_max,
    labs.potassium_min,
    labs.potassium_max,
    labs.sodium_min,
    labs.sodium_max,
    labs.bicarbonate_min,
    labs.bicarbonate_max,
    enz.bilirubin_min,
    enz.bilirubin_max,
    gcs.mingcs,
    comorb.aids,
    comorb.hem,
    comorb.mets,
    CASE
      WHEN adm.admission_type = 'ELECTIVE' AND sf.surgical = 1
      THEN 'ScheduledSurgical'
      WHEN adm.admission_type <> 'ELECTIVE' AND sf.surgical = 1
      THEN 'UnscheduledSurgical'
      ELSE 'Medical'
    END AS admissiontype
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_hosp.admissions AS adm
    ON ie.hadm_id = adm.hadm_id
  LEFT JOIN mimiciv_derived.age AS va
    ON ie.hadm_id = va.hadm_id
  INNER JOIN co
    ON ie.stay_id = co.stay_id
  LEFT JOIN pafi2 AS pf
    ON ie.stay_id = pf.stay_id
  LEFT JOIN surgflag AS sf
    ON adm.hadm_id = sf.hadm_id AND sf.serviceorder = 1
  LEFT JOIN comorb
    ON ie.hadm_id = comorb.hadm_id
  LEFT JOIN gcs AS gcs
    ON ie.stay_id = gcs.stay_id
  LEFT JOIN vital
    ON ie.stay_id = vital.stay_id
  LEFT JOIN uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN labs
    ON ie.stay_id = labs.stay_id
  LEFT JOIN cbc
    ON ie.stay_id = cbc.stay_id
  LEFT JOIN enz
    ON ie.stay_id = enz.stay_id
), scorecomp AS (
  SELECT
    cohort.*,
    CASE
      WHEN age IS NULL
      THEN NULL
      WHEN age < 40
      THEN 0
      WHEN age < 60
      THEN 7
      WHEN age < 70
      THEN 12
      WHEN age < 75
      THEN 15
      WHEN age < 80
      THEN 16
      WHEN age >= 80
      THEN 18
    END AS age_score,
    CASE
      WHEN heartrate_max IS NULL
      THEN NULL
      WHEN heartrate_min < 40
      THEN 11
      WHEN heartrate_max >= 160
      THEN 7
      WHEN heartrate_max >= 120
      THEN 4
      WHEN heartrate_min < 70
      THEN 2
      WHEN heartrate_max >= 70
      AND heartrate_max < 120
      AND heartrate_min >= 70
      AND heartrate_min < 120
      THEN 0
    END AS hr_score,
    CASE
      WHEN sysbp_min IS NULL
      THEN NULL
      WHEN sysbp_min < 70
      THEN 13
      WHEN sysbp_min < 100
      THEN 5
      WHEN sysbp_max >= 200
      THEN 2
      WHEN sysbp_max >= 100 AND sysbp_max < 200 AND sysbp_min >= 100 AND sysbp_min < 200
      THEN 0
    END AS sysbp_score,
    CASE
      WHEN tempc_max IS NULL
      THEN NULL
      WHEN tempc_max >= 39.0
      THEN 3
      WHEN tempc_min < 39.0
      THEN 0
    END AS temp_score,
    CASE
      WHEN pao2fio2_vent_min IS NULL
      THEN NULL
      WHEN pao2fio2_vent_min < 100
      THEN 11
      WHEN pao2fio2_vent_min < 200
      THEN 9
      WHEN pao2fio2_vent_min >= 200
      THEN 6
    END AS pao2fio2_score,
    CASE
      WHEN urineoutput IS NULL
      THEN NULL
      WHEN urineoutput < 500.0
      THEN 11
      WHEN urineoutput < 1000.0
      THEN 4
      WHEN urineoutput >= 1000.0
      THEN 0
    END AS uo_score,
    CASE
      WHEN bun_max IS NULL
      THEN NULL
      WHEN bun_max < 28.0
      THEN 0
      WHEN bun_max < 84.0
      THEN 6
      WHEN bun_max >= 84.0
      THEN 10
    END AS bun_score,
    CASE
      WHEN wbc_max IS NULL
      THEN NULL
      WHEN wbc_min < 1.0
      THEN 12
      WHEN wbc_max >= 20.0
      THEN 3
      WHEN wbc_max >= 1.0 AND wbc_max < 20.0 AND wbc_min >= 1.0 AND wbc_min < 20.0
      THEN 0
    END AS wbc_score,
    CASE
      WHEN potassium_max IS NULL
      THEN NULL
      WHEN potassium_min < 3.0
      THEN 3
      WHEN potassium_max >= 5.0
      THEN 3
      WHEN potassium_max >= 3.0
      AND potassium_max < 5.0
      AND potassium_min >= 3.0
      AND potassium_min < 5.0
      THEN 0
    END AS potassium_score,
    CASE
      WHEN sodium_max IS NULL
      THEN NULL
      WHEN sodium_min < 125
      THEN 5
      WHEN sodium_max >= 145
      THEN 1
      WHEN sodium_max >= 125 AND sodium_max < 145 AND sodium_min >= 125 AND sodium_min < 145
      THEN 0
    END AS sodium_score,
    CASE
      WHEN bicarbonate_max IS NULL
      THEN NULL
      WHEN bicarbonate_min < 15.0
      THEN 6
      WHEN bicarbonate_min < 20.0
      THEN 3
      WHEN bicarbonate_max >= 20.0 AND bicarbonate_min >= 20.0
      THEN 0
    END AS bicarbonate_score,
    CASE
      WHEN bilirubin_max IS NULL
      THEN NULL
      WHEN bilirubin_max < 4.0
      THEN 0
      WHEN bilirubin_max < 6.0
      THEN 4
      WHEN bilirubin_max >= 6.0
      THEN 9
    END AS bilirubin_score,
    CASE
      WHEN mingcs IS NULL
      THEN NULL
      WHEN mingcs < 3
      THEN NULL
      WHEN mingcs < 6
      THEN 26
      WHEN mingcs < 9
      THEN 13
      WHEN mingcs < 11
      THEN 7
      WHEN mingcs < 14
      THEN 5
      WHEN mingcs >= 14 AND mingcs <= 15
      THEN 0
    END AS gcs_score,
    CASE WHEN aids = 1 THEN 17 WHEN hem = 1 THEN 10 WHEN mets = 1 THEN 9 ELSE 0 END AS comorbidity_score,
    CASE
      WHEN admissiontype = 'ScheduledSurgical'
      THEN 0
      WHEN admissiontype = 'Medical'
      THEN 6
      WHEN admissiontype = 'UnscheduledSurgical'
      THEN 8
      ELSE NULL
    END AS admissiontype_score
  FROM cohort
), score AS (
  SELECT
    s.*,
    COALESCE(age_score, 0) + COALESCE(hr_score, 0) + COALESCE(sysbp_score, 0) + COALESCE(temp_score, 0) + COALESCE(pao2fio2_score, 0) + COALESCE(uo_score, 0) + COALESCE(bun_score, 0) + COALESCE(wbc_score, 0) + COALESCE(potassium_score, 0) + COALESCE(sodium_score, 0) + COALESCE(bicarbonate_score, 0) + COALESCE(bilirubin_score, 0) + COALESCE(gcs_score, 0) + COALESCE(comorbidity_score, 0) + COALESCE(admissiontype_score, 0) AS sapsii
  FROM scorecomp AS s
)
SELECT
  s.subject_id,
  s.hadm_id,
  s.stay_id,
  s.starttime,
  s.endtime,
  sapsii,
  1 / (
    1 + EXP(-(
      -7.7631 + 0.0737 * (
        sapsii
      ) + 0.9971 * (
        LN(sapsii + 1)
      )
    ))
  ) AS sapsii_prob,
  age_score,
  hr_score,
  sysbp_score,
  temp_score,
  pao2fio2_score,
  uo_score,
  bun_score,
  wbc_score,
  potassium_score,
  sodium_score,
  bicarbonate_score,
  bilirubin_score,
  gcs_score,
  comorbidity_score,
  admissiontype_score
FROM score AS s|'''[1:-1]

FILES['analysis/derived/sql/sepsis3.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.sepsis3; CREATE TABLE mimiciv_derived.sepsis3 AS
WITH sofa AS (
  SELECT
    stay_id,
    starttime,
    endtime,
    respiration_24hours AS respiration,
    coagulation_24hours AS coagulation,
    liver_24hours AS liver,
    cardiovascular_24hours AS cardiovascular,
    cns_24hours AS cns,
    renal_24hours AS renal,
    sofa_24hours AS sofa_score
  FROM mimiciv_derived.sofa
  WHERE
    sofa_24hours >= 2
), s1 AS (
  SELECT
    soi.subject_id,
    soi.stay_id,
    soi.ab_id,
    soi.antibiotic,
    soi.antibiotic_time,
    soi.culture_time,
    soi.suspected_infection,
    soi.suspected_infection_time,
    soi.specimen,
    soi.positive_culture,
    starttime,
    endtime,
    respiration,
    coagulation,
    liver,
    cardiovascular,
    cns,
    renal,
    sofa_score,
    sofa_score >= 2 AND suspected_infection = 1 AS sepsis3,
    ROW_NUMBER() OVER (
      PARTITION BY soi.stay_id
      ORDER BY suspected_infection_time NULLS FIRST, antibiotic_time NULLS FIRST, culture_time NULLS FIRST, endtime NULLS FIRST
    ) AS rn_sus
  FROM mimiciv_derived.suspicion_of_infection AS soi
  INNER JOIN sofa
    ON soi.stay_id = sofa.stay_id
    AND sofa.endtime >= soi.suspected_infection_time - INTERVAL '48' HOUR
    AND sofa.endtime <= soi.suspected_infection_time + INTERVAL '24' HOUR
  WHERE
    NOT soi.stay_id IS NULL
)
SELECT
  subject_id,
  stay_id,
  antibiotic_time,
  culture_time,
  suspected_infection_time,
  endtime AS sofa_time,
  sofa_score,
  respiration,
  coagulation,
  liver,
  cardiovascular,
  cns,
  renal,
  sepsis3
FROM s1
WHERE
  rn_sus = 1|'''[1:-1]

FILES['analysis/derived/sql/sofa.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.sofa; CREATE TABLE mimiciv_derived.sofa AS
WITH co AS (
  SELECT
    ih.stay_id,
    ie.hadm_id,
    hr,
    ih.endtime - INTERVAL '1' HOUR AS starttime,
    ih.endtime
  FROM mimiciv_derived.icustay_hourly AS ih
  INNER JOIN mimiciv_icu.icustays AS ie
    ON ih.stay_id = ie.stay_id
), pafi AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    CASE WHEN vd.stay_id IS NULL THEN pao2fio2ratio ELSE NULL END AS pao2fio2ratio_novent,
    CASE WHEN NOT vd.stay_id IS NULL THEN pao2fio2ratio ELSE NULL END AS pao2fio2ratio_vent
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.bg AS bg
    ON ie.subject_id = bg.subject_id
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  WHERE
    specimen = 'ART.'
), vs AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(vs.mbp) AS meanbp_min
  FROM co
  LEFT JOIN mimiciv_derived.vitalsign AS vs
    ON co.stay_id = vs.stay_id
    AND co.starttime < vs.charttime
    AND co.endtime >= vs.charttime
  GROUP BY
    co.stay_id,
    co.hr
), gcs AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(gcs.gcs) AS gcs_min
  FROM co
  LEFT JOIN mimiciv_derived.gcs AS gcs
    ON co.stay_id = gcs.stay_id
    AND co.starttime < gcs.charttime
    AND co.endtime >= gcs.charttime
  GROUP BY
    co.stay_id,
    co.hr
), bili AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(enz.bilirubin_total) AS bilirubin_max
  FROM co
  LEFT JOIN mimiciv_derived.enzyme AS enz
    ON co.hadm_id = enz.hadm_id
    AND co.starttime < enz.charttime
    AND co.endtime >= enz.charttime
  GROUP BY
    co.stay_id,
    co.hr
), cr AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(chem.creatinine) AS creatinine_max
  FROM co
  LEFT JOIN mimiciv_derived.chemistry AS chem
    ON co.hadm_id = chem.hadm_id
    AND co.starttime < chem.charttime
    AND co.endtime >= chem.charttime
  GROUP BY
    co.stay_id,
    co.hr
), plt AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(cbc.platelet) AS platelet_min
  FROM co
  LEFT JOIN mimiciv_derived.complete_blood_count AS cbc
    ON co.hadm_id = cbc.hadm_id
    AND co.starttime < cbc.charttime
    AND co.endtime >= cbc.charttime
  GROUP BY
    co.stay_id,
    co.hr
), pf AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(pafi.pao2fio2ratio_novent) AS pao2fio2ratio_novent,
    MIN(pafi.pao2fio2ratio_vent) AS pao2fio2ratio_vent
  FROM co
  LEFT JOIN pafi
    ON co.stay_id = pafi.stay_id
    AND co.starttime < pafi.charttime
    AND co.endtime >= pafi.charttime
  GROUP BY
    co.stay_id,
    co.hr
), uo AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(
      CASE
        WHEN uo.uo_tm_24hr >= 22 AND uo.uo_tm_24hr <= 30
        THEN uo.urineoutput_24hr / uo.uo_tm_24hr * 24
      END
    ) AS uo_24hr
  FROM co
  LEFT JOIN mimiciv_derived.urine_output_rate AS uo
    ON co.stay_id = uo.stay_id
    AND co.starttime < uo.charttime
    AND co.endtime >= uo.charttime
  GROUP BY
    co.stay_id,
    co.hr
), vaso AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(epi.vaso_rate) AS rate_epinephrine,
    MAX(nor.vaso_rate) AS rate_norepinephrine,
    MAX(dop.vaso_rate) AS rate_dopamine,
    MAX(dob.vaso_rate) AS rate_dobutamine
  FROM co
  LEFT JOIN mimiciv_derived.epinephrine AS epi
    ON co.stay_id = epi.stay_id
    AND co.endtime > epi.starttime
    AND co.endtime <= epi.endtime
  LEFT JOIN mimiciv_derived.norepinephrine AS nor
    ON co.stay_id = nor.stay_id
    AND co.endtime > nor.starttime
    AND co.endtime <= nor.endtime
  LEFT JOIN mimiciv_derived.dopamine AS dop
    ON co.stay_id = dop.stay_id
    AND co.endtime > dop.starttime
    AND co.endtime <= dop.endtime
  LEFT JOIN mimiciv_derived.dobutamine AS dob
    ON co.stay_id = dob.stay_id
    AND co.endtime > dob.starttime
    AND co.endtime <= dob.endtime
  WHERE
    NOT epi.stay_id IS NULL
    OR NOT nor.stay_id IS NULL
    OR NOT dop.stay_id IS NULL
    OR NOT dob.stay_id IS NULL
  GROUP BY
    co.stay_id,
    co.hr
), scorecomp AS (
  SELECT
    co.stay_id,
    co.hr,
    co.starttime,
    co.endtime,
    pf.pao2fio2ratio_novent,
    pf.pao2fio2ratio_vent,
    vaso.rate_epinephrine,
    vaso.rate_norepinephrine,
    vaso.rate_dopamine,
    vaso.rate_dobutamine,
    vs.meanbp_min,
    gcs.gcs_min,
    uo.uo_24hr,
    bili.bilirubin_max,
    cr.creatinine_max,
    plt.platelet_min
  FROM co
  LEFT JOIN vs
    ON co.stay_id = vs.stay_id AND co.hr = vs.hr
  LEFT JOIN gcs
    ON co.stay_id = gcs.stay_id AND co.hr = gcs.hr
  LEFT JOIN bili
    ON co.stay_id = bili.stay_id AND co.hr = bili.hr
  LEFT JOIN cr
    ON co.stay_id = cr.stay_id AND co.hr = cr.hr
  LEFT JOIN plt
    ON co.stay_id = plt.stay_id AND co.hr = plt.hr
  LEFT JOIN pf
    ON co.stay_id = pf.stay_id AND co.hr = pf.hr
  LEFT JOIN uo
    ON co.stay_id = uo.stay_id AND co.hr = uo.hr
  LEFT JOIN vaso
    ON co.stay_id = vaso.stay_id AND co.hr = vaso.hr
), scorecalc AS (
  SELECT
    scorecomp.*,
    CASE
      WHEN pao2fio2ratio_vent < 100
      THEN 4
      WHEN pao2fio2ratio_vent < 200
      THEN 3
      WHEN pao2fio2ratio_novent < 300
      THEN 2
      WHEN pao2fio2ratio_vent < 300
      THEN 2
      WHEN pao2fio2ratio_novent < 400
      THEN 1
      WHEN pao2fio2ratio_vent < 400
      THEN 1
      WHEN COALESCE(pao2fio2ratio_vent, pao2fio2ratio_novent) IS NULL
      THEN NULL
      ELSE 0
    END AS respiration,
    CASE
      WHEN platelet_min < 20
      THEN 4
      WHEN platelet_min < 50
      THEN 3
      WHEN platelet_min < 100
      THEN 2
      WHEN platelet_min < 150
      THEN 1
      WHEN platelet_min IS NULL
      THEN NULL
      ELSE 0
    END AS coagulation,
    CASE
      WHEN bilirubin_max >= 12.0
      THEN 4
      WHEN bilirubin_max >= 6.0
      THEN 3
      WHEN bilirubin_max >= 2.0
      THEN 2
      WHEN bilirubin_max >= 1.2
      THEN 1
      WHEN bilirubin_max IS NULL
      THEN NULL
      ELSE 0
    END AS liver,
    CASE
      WHEN rate_dopamine > 15 OR rate_epinephrine > 0.1 OR rate_norepinephrine > 0.1
      THEN 4
      WHEN rate_dopamine > 5 OR rate_epinephrine <= 0.1 OR rate_norepinephrine <= 0.1
      THEN 3
      WHEN rate_dopamine > 0 OR rate_dobutamine > 0
      THEN 2
      WHEN meanbp_min < 70
      THEN 1
      WHEN COALESCE(meanbp_min, rate_dopamine, rate_dobutamine, rate_epinephrine, rate_norepinephrine) IS NULL
      THEN NULL
      ELSE 0
    END AS cardiovascular,
    CASE
      WHEN (
        gcs_min >= 13 AND gcs_min <= 14
      )
      THEN 1
      WHEN (
        gcs_min >= 10 AND gcs_min <= 12
      )
      THEN 2
      WHEN (
        gcs_min >= 6 AND gcs_min <= 9
      )
      THEN 3
      WHEN gcs_min < 6
      THEN 4
      WHEN gcs_min IS NULL
      THEN NULL
      ELSE 0
    END AS cns,
    CASE
      WHEN (
        creatinine_max >= 5.0
      )
      THEN 4
      WHEN uo_24hr < 200
      THEN 4
      WHEN (
        creatinine_max >= 3.5 AND creatinine_max < 5.0
      )
      THEN 3
      WHEN uo_24hr < 500
      THEN 3
      WHEN (
        creatinine_max >= 2.0 AND creatinine_max < 3.5
      )
      THEN 2
      WHEN (
        creatinine_max >= 1.2 AND creatinine_max < 2.0
      )
      THEN 1
      WHEN COALESCE(uo_24hr, creatinine_max) IS NULL
      THEN NULL
      ELSE 0
    END AS renal
  FROM scorecomp
), score_final AS (
  SELECT
    s.*,
    COALESCE(MAX(respiration) OVER w, 0) AS respiration_24hours,
    COALESCE(MAX(coagulation) OVER w, 0) AS coagulation_24hours,
    COALESCE(MAX(liver) OVER w, 0) AS liver_24hours,
    COALESCE(MAX(cardiovascular) OVER w, 0) AS cardiovascular_24hours,
    COALESCE(MAX(cns) OVER w, 0) AS cns_24hours,
    COALESCE(MAX(renal) OVER w, 0) AS renal_24hours,
    COALESCE(MAX(respiration) OVER w, 0) + COALESCE(MAX(coagulation) OVER w, 0) + COALESCE(MAX(liver) OVER w, 0) + COALESCE(MAX(cardiovascular) OVER w, 0) + COALESCE(MAX(cns) OVER w, 0) + COALESCE(MAX(renal) OVER w, 0) AS sofa_24hours
  FROM scorecalc AS s
  WINDOW w AS (
    PARTITION BY stay_id
    ORDER BY hr NULLS FIRST
    ROWS BETWEEN 23 PRECEDING AND 0 FOLLOWING
  )
)
SELECT
  *
FROM score_final
WHERE
  hr >= 0|'''[1:-1]

FILES['analysis/derived/sql/suspicion_of_infection.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.suspicion_of_infection; CREATE TABLE mimiciv_derived.suspicion_of_infection AS
WITH ab_tbl AS (
  SELECT
    abx.subject_id,
    abx.hadm_id,
    abx.stay_id,
    abx.antibiotic,
    abx.starttime AS antibiotic_time,
    DATE_TRUNC('DAY', CAST(abx.starttime AS TIMESTAMP)) AS antibiotic_date,
    abx.stoptime AS antibiotic_stoptime,
    ROW_NUMBER() OVER (
      PARTITION BY subject_id
      ORDER BY starttime NULLS FIRST, stoptime NULLS FIRST, antibiotic NULLS FIRST, hadm_id NULLS FIRST, stay_id NULLS FIRST
    ) AS ab_id
  FROM mimiciv_derived.antibiotic AS abx
), me AS (
  SELECT
    micro_specimen_id,
    MAX(subject_id) AS subject_id,
    MAX(hadm_id) AS hadm_id,
    CAST(MAX(chartdate) AS DATE) AS chartdate,
    MAX(charttime) AS charttime,
    MAX(spec_type_desc) AS spec_type_desc,
    MAX(
      CASE
        WHEN NOT org_name IS NULL
        AND NOT org_itemid IN (90856, 90760)
        AND org_name <> ''
        AND org_name <> 'CANCELLED'
        THEN 1
        ELSE 0
      END
    ) AS positiveculture
  FROM mimiciv_hosp.microbiologyevents
  GROUP BY
    micro_specimen_id
), me_then_ab AS (
  SELECT
    ab_tbl.subject_id,
    ab_tbl.hadm_id,
    ab_tbl.stay_id,
    ab_tbl.ab_id,
    me72.micro_specimen_id,
    COALESCE(me72.charttime, CAST(me72.chartdate AS TIMESTAMP)) AS last72_charttime,
    me72.positiveculture AS last72_positiveculture,
    me72.spec_type_desc AS last72_specimen,
    ROW_NUMBER() OVER (
      PARTITION BY ab_tbl.subject_id, ab_tbl.ab_id
      ORDER BY me72.chartdate NULLS FIRST, me72.charttime, me72.positiveculture DESC, me72.micro_specimen_id NULLS FIRST
    ) AS micro_seq
  FROM ab_tbl
  LEFT JOIN me AS me72
    ON ab_tbl.subject_id = me72.subject_id
    AND (
      (
        NOT me72.charttime IS NULL
        AND ab_tbl.antibiotic_time > me72.charttime
        AND ab_tbl.antibiotic_time <= me72.charttime + INTERVAL '72' HOUR
      )
      OR (
        me72.charttime IS NULL
        AND antibiotic_date >= me72.chartdate
        AND antibiotic_date <= me72.chartdate + INTERVAL '3' DAY
      )
    )
), ab_then_me AS (
  SELECT
    ab_tbl.subject_id,
    ab_tbl.hadm_id,
    ab_tbl.stay_id,
    ab_tbl.ab_id,
    me24.micro_specimen_id,
    COALESCE(me24.charttime, CAST(me24.chartdate AS TIMESTAMP)) AS next24_charttime,
    me24.positiveculture AS next24_positiveculture,
    me24.spec_type_desc AS next24_specimen,
    ROW_NUMBER() OVER (
      PARTITION BY ab_tbl.subject_id, ab_tbl.ab_id
      ORDER BY me24.chartdate NULLS FIRST, me24.charttime, me24.positiveculture DESC, me24.micro_specimen_id NULLS FIRST
    ) AS micro_seq
  FROM ab_tbl
  LEFT JOIN me AS me24
    ON ab_tbl.subject_id = me24.subject_id
    AND (
      (
        NOT me24.charttime IS NULL
        AND ab_tbl.antibiotic_time >= me24.charttime - INTERVAL '24' HOUR
        AND ab_tbl.antibiotic_time < me24.charttime
      )
      OR (
        me24.charttime IS NULL
        AND ab_tbl.antibiotic_date >= me24.chartdate - INTERVAL '1' DAY
        AND ab_tbl.antibiotic_date <= me24.chartdate
      )
    )
)
SELECT
  ab_tbl.subject_id,
  ab_tbl.stay_id,
  ab_tbl.hadm_id,
  ab_tbl.ab_id,
  ab_tbl.antibiotic,
  ab_tbl.antibiotic_time,
  CASE WHEN last72_specimen IS NULL AND next24_specimen IS NULL THEN 0 ELSE 1 END AS suspected_infection,
  CASE
    WHEN last72_specimen IS NULL AND next24_specimen IS NULL
    THEN NULL
    ELSE COALESCE(last72_charttime, antibiotic_time)
  END AS suspected_infection_time,
  COALESCE(last72_charttime, next24_charttime) AS culture_time,
  COALESCE(last72_specimen, next24_specimen) AS specimen,
  COALESCE(last72_positiveculture, next24_positiveculture) AS positive_culture
FROM ab_tbl
LEFT JOIN ab_then_me AS ab2me
  ON ab_tbl.subject_id = ab2me.subject_id
  AND ab_tbl.ab_id = ab2me.ab_id
  AND ab2me.micro_seq = 1
LEFT JOIN me_then_ab AS me2ab
  ON ab_tbl.subject_id = me2ab.subject_id
  AND ab_tbl.ab_id = me2ab.ab_id
  AND me2ab.micro_seq = 1|'''[1:-1]

FILES['analysis/derived/sql/upstream.json'] = r'''|{
  "comorbidity/charlson.sql": "72e141d2e5504c06eaeaeedf3a6e5e63df80e1b17e1b41ab23a5a9b9c78fb029",
  "demographics/age.sql": "39666414728a21c9ed3efc4407ac2afe29b184847178895c55202ec9735baa27",
  "demographics/icustay_hourly.sql": "81455a58f9a4b9abfee9bdeaa0b4bd5f8fbd9169e646027301d884ac29688df4",
  "demographics/icustay_times.sql": "8d13e38fac6cd0b106e025b0bedadd1069b2c6728b4b919e4a2ae8a21e783451",
  "demographics/weight_durations.sql": "b9c4cf351b3b8e7e671ffab70c3b163ffb6e23bee1ec45b252ac177c85812205",
  "firstday/first_day_gcs.sql": "43810b889deeaa4104e7958bc2042bfe6a195954d2fdd889556b0c22d6e7ec07",
  "firstday/first_day_lab.sql": "1166d567e3773389136bf95bb2951a6cdce8a65f69adc7260ae2b2d9098561d0",
  "firstday/first_day_sofa.sql": "81b5afffa2634d99000819cab717979b003e070d10b7d68ac3106d10fbc813fb",
  "firstday/first_day_urine_output.sql": "6d46386e04fa44683e76c15c5696198ddc64100e7103222eea99d69fdcee0f95",
  "firstday/first_day_vitalsign.sql": "432b55a76286843cdcccc50efbf18e6af2f40bdc8ea49f293ec36f0f4b18f46e",
  "measurement/bg.sql": "4b577c08f5c7d72d45da08a5ef16c7aa07fba4b13af5af14e665be6ae2511f52",
  "measurement/chemistry.sql": "b3702e5b85ec1116e0013e0ba646291ae7d9e5a95e94125ef407c80895d0a513",
  "measurement/complete_blood_count.sql": "d5de5c0f8df5d58a726526811240bb13bf775f1319acf1da24df14368995001a",
  "measurement/enzyme.sql": "19372275662b2330963902cc19dd96b295d61d4db7145de52f7ee36ac9fdd927",
  "measurement/gcs.sql": "ebea0def4a33a76ce18ea172a2187e0f25a97dac47f65c744d0e8c8672e72c34",
  "measurement/oxygen_delivery.sql": "1711e59b7feebfab31647667cf79c4383fafaee02eaa6153ad8578cd54068165",
  "measurement/urine_output.sql": "9b9c5fd0fa1ae9cf676868bd7f1c6b248c57613e9874dc38dc2951f7db94231a",
  "measurement/urine_output_rate.sql": "70a70f6014ef701feed8e474ecae39e344511dcac621044daf3d8999febdb100",
  "measurement/ventilator_setting.sql": "9528bc6180a9ef2a559298eb3be7b1e485db874711eafa5f25380d484b2e51a7",
  "measurement/vitalsign.sql": "0d28672f3a1081cd81a5e7f1a7d0413fc8e4ecc8cac9146e93222789ef0d8900",
  "medication/antibiotic.sql": "1b2f97d6069ceb650690ce64b3e88371ac8274e296f8785f36f77d1faf084034",
  "medication/dobutamine.sql": "f514b7e2ade37032e98c51ba82bf592244d1f1d5384b63b541d455f957b33df0",
  "medication/dopamine.sql": "75284fe0209c7a19b0c859d11d2658e56385430bad38c9aaa75174667ea861ec",
  "medication/epinephrine.sql": "b021cd639961440438faa0e0573363b35be10f3c2b9c8da041b79e1431d470a0",
  "medication/norepinephrine.sql": "4085001f87dcdeeccde5877eb0dd3cc9718c7a8aab2bb57c2a6ab41c063ffabd",
  "score/apsiii.sql": "b6a31eed363582f20580de13406494699a1b4c68edc1bc3e45c2f421037a17f8",
  "score/oasis.sql": "67dd3c13b6c75ee3b3566bbf60fac30f89d332d5a10418d7d63b43421210a646",
  "score/sapsii.sql": "af07e7d0ea85d0b4e3ad4620e03ed15a90638d7d09f507f7d8c1d15954b5c9e9",
  "score/sofa.sql": "35543af4d55720e15e9da6e410f33fb1208a10b9c11879fc7e2a18f1f38af6f5",
  "sepsis/sepsis3.sql": "3ba6b0f7008faab62fddb2f4b2a73b818330ed7afa268b4e6480ab03335882cd",
  "sepsis/suspicion_of_infection.sql": "4f0990791396624b4f6e70eaf1c59f1cf8ed194c3839cd3472c12d419cc97088",
  "treatment/ventilation.sql": "2100128a7e2613102ba8ef6dc628c4f52669911550327f378fc33cb169de3a9d"
}
|'''[1:-1]

FILES['analysis/derived/sql/urine_output.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.urine_output; CREATE TABLE mimiciv_derived.urine_output AS
WITH uo AS (
  SELECT
    oe.stay_id,
    oe.charttime,
    CASE WHEN oe.itemid = 227488 AND oe.value > 0 THEN -1 * oe.value ELSE oe.value END AS urineoutput
  FROM mimiciv_icu.outputevents AS oe
  WHERE
    itemid IN (
      226559,
      226560,
      226561,
      226584,
      226563,
      226564,
      226565,
      226567,
      226557,
      226558,
      227488,
      227489
    )
)
SELECT
  stay_id,
  charttime,
  SUM(urineoutput) AS urineoutput
FROM uo
GROUP BY
  stay_id,
  charttime|'''[1:-1]

FILES['analysis/derived/sql/urine_output_rate.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.urine_output_rate; CREATE TABLE mimiciv_derived.urine_output_rate AS
WITH tm AS (
  SELECT
    ie.stay_id,
    MIN(charttime) AS intime_hr,
    MAX(charttime) AS outtime_hr
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_icu.chartevents AS ce
    ON ie.stay_id = ce.stay_id
    AND ce.itemid = 220045
    AND ce.charttime > ie.intime - INTERVAL '1' MONTH
    AND ce.charttime < ie.outtime + INTERVAL '1' MONTH
  GROUP BY
    ie.stay_id
), uo_tm AS (
  SELECT
    tm.stay_id,
    CASE
      WHEN LAG(charttime) OVER w IS NULL
      THEN DATE_DIFF('MINUTE', intime_hr, charttime)
      ELSE DATE_DIFF('MINUTE', LAG(charttime) OVER w, charttime)
    END AS tm_since_last_uo,
    uo.charttime,
    uo.urineoutput
  FROM tm
  INNER JOIN mimiciv_derived.urine_output AS uo
    ON tm.stay_id = uo.stay_id
  WINDOW w AS (PARTITION BY tm.stay_id ORDER BY charttime NULLS FIRST)
), ur_stg AS (
  SELECT
    io.stay_id,
    io.charttime,
    SUM(DISTINCT io.urineoutput) AS uo,
    SUM(
      CASE
        WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 5
        THEN iosum.urineoutput
        ELSE NULL
      END
    ) AS urineoutput_6hr,
    ROUND(
      CAST(SUM(
        CASE
          WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 5
          THEN iosum.tm_since_last_uo
          ELSE NULL
        END
      ) / 60.0 AS DECIMAL(38, 9)),
      6
    ) AS uo_tm_6hr,
    SUM(
      CASE
        WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 11
        THEN iosum.urineoutput
        ELSE NULL
      END
    ) AS urineoutput_12hr,
    ROUND(
      CAST(SUM(
        CASE
          WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 11
          THEN iosum.tm_since_last_uo
          ELSE NULL
        END
      ) / 60.0 AS DECIMAL(38, 9)),
      6
    ) AS uo_tm_12hr,
    SUM(iosum.urineoutput) AS urineoutput_24hr,
    ROUND(CAST(SUM(iosum.tm_since_last_uo) / 60.0 AS DECIMAL(38, 9)), 6) AS uo_tm_24hr
  FROM uo_tm AS io
  LEFT JOIN uo_tm AS iosum
    ON io.stay_id = iosum.stay_id
    AND io.charttime >= iosum.charttime
    AND io.charttime <= (
      iosum.charttime + INTERVAL '23' HOUR
    )
  GROUP BY
    io.stay_id,
    io.charttime
)
SELECT
  ur.stay_id,
  ur.charttime,
  wd.weight,
  ur.uo,
  ur.urineoutput_6hr,
  ur.urineoutput_12hr,
  ur.urineoutput_24hr,
  CASE
    WHEN uo_tm_6hr >= 6
    THEN ROUND(CAST((
      ur.urineoutput_6hr / wd.weight / uo_tm_6hr
    ) AS DECIMAL(38, 9)), 4)
  END AS uo_mlkghr_6hr,
  CASE
    WHEN uo_tm_12hr >= 12
    THEN ROUND(CAST((
      ur.urineoutput_12hr / wd.weight / uo_tm_12hr
    ) AS DECIMAL(38, 9)), 4)
  END AS uo_mlkghr_12hr,
  CASE
    WHEN uo_tm_24hr >= 24
    THEN ROUND(CAST((
      ur.urineoutput_24hr / wd.weight / uo_tm_24hr
    ) AS DECIMAL(38, 9)), 4)
  END AS uo_mlkghr_24hr,
  ROUND(CAST(uo_tm_6hr AS DECIMAL(38, 9)), 2) AS uo_tm_6hr,
  ROUND(CAST(uo_tm_12hr AS DECIMAL(38, 9)), 2) AS uo_tm_12hr,
  ROUND(CAST(uo_tm_24hr AS DECIMAL(38, 9)), 2) AS uo_tm_24hr
FROM ur_stg AS ur
LEFT JOIN mimiciv_derived.weight_durations AS wd
  ON ur.stay_id = wd.stay_id
  AND ur.charttime > wd.starttime
  AND ur.charttime <= wd.endtime
  AND wd.weight > 0|'''[1:-1]

FILES['analysis/derived/sql/ventilation.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.ventilation; CREATE TABLE mimiciv_derived.ventilation AS
WITH tm AS (
  SELECT
    stay_id,
    charttime
  FROM mimiciv_derived.ventilator_setting
  UNION
  SELECT
    stay_id,
    charttime
  FROM mimiciv_derived.oxygen_delivery
), vs AS (
  SELECT
    tm.stay_id,
    tm.charttime,
    o2_delivery_device_1,
    COALESCE(ventilator_mode, ventilator_mode_hamilton) AS vent_mode,
    CASE
      WHEN o2_delivery_device_1 IN ('Tracheostomy tube', 'Trach mask ')
      THEN 'Tracheostomy'
      WHEN o2_delivery_device_1 IN ('Endotracheal tube')
      OR ventilator_mode IN (
        '(S) CMV',
        'APRV',
        'APRV/Biphasic+ApnPress',
        'APRV/Biphasic+ApnVol',
        'APV (cmv)',
        'Ambient',
        'Apnea Ventilation',
        'CMV',
        'CMV/ASSIST',
        'CMV/ASSIST/AutoFlow',
        'CMV/AutoFlow',
        'CPAP/PPS',
        'CPAP/PSV',
        'CPAP/PSV+Apn TCPL',
        'CPAP/PSV+ApnPres',
        'CPAP/PSV+ApnVol',
        'MMV',
        'MMV/AutoFlow',
        'MMV/PSV',
        'MMV/PSV/AutoFlow',
        'P-CMV',
        'PCV+',
        'PCV+/PSV',
        'PCV+Assist',
        'PRES/AC',
        'PRVC/AC',
        'PRVC/SIMV',
        'PSV/SBT',
        'SIMV',
        'SIMV/AutoFlow',
        'SIMV/PRES',
        'SIMV/PSV',
        'SIMV/PSV/AutoFlow',
        'SIMV/VOL',
        'SYNCHRON MASTER',
        'SYNCHRON SLAVE',
        'VOL/AC'
      )
      OR ventilator_mode_hamilton IN (
        'APRV',
        'APV (cmv)',
        'Ambient',
        '(S) CMV',
        'P-CMV',
        'SIMV',
        'APV (simv)',
        'P-SIMV',
        'VS',
        'ASV'
      )
      THEN 'InvasiveVent'
      WHEN o2_delivery_device_1 IN ('Bipap mask ', 'CPAP mask ')
      OR o2_delivery_device_2 IN ('Bipap mask ', 'CPAP mask ')
      OR o2_delivery_device_3 IN ('Bipap mask ', 'CPAP mask ')
      OR o2_delivery_device_4 IN ('Bipap mask ', 'CPAP mask ')
      OR ventilator_mode_hamilton IN ('DuoPaP', 'NIV', 'NIV-ST')
      THEN 'NonInvasiveVent'
      WHEN o2_delivery_device_1 IN ('High flow nasal cannula')
      THEN 'HFNC'
      WHEN o2_delivery_device_1 IN (
        'Non-rebreather',
        'Face tent',
        'Aerosol-cool',
        'Venti mask ',
        'Medium conc mask ',
        'Ultrasonic neb',
        'Vapomist',
        'Oxymizer',
        'High flow neb',
        'Nasal cannula'
      )
      THEN 'SupplementalOxygen'
      WHEN o2_delivery_device_1 IN ('None')
      THEN 'None'
      ELSE NULL
    END AS ventilation_status
  FROM tm
  LEFT JOIN mimiciv_derived.ventilator_setting AS vs
    ON tm.stay_id = vs.stay_id AND tm.charttime = vs.charttime
  LEFT JOIN mimiciv_derived.oxygen_delivery AS od
    ON tm.stay_id = od.stay_id AND tm.charttime = od.charttime
), vd0 AS (
  SELECT
    stay_id,
    charttime,
    LAG(charttime, 1) OVER (PARTITION BY stay_id, ventilation_status ORDER BY charttime NULLS FIRST) AS charttime_lag,
    LEAD(charttime, 1) OVER w AS charttime_lead,
    ventilation_status,
    LAG(ventilation_status, 1) OVER w AS ventilation_status_lag
  FROM vs
  WHERE
    NOT ventilation_status IS NULL
  WINDOW w AS (PARTITION BY stay_id ORDER BY charttime NULLS FIRST)
), vd1 AS (
  SELECT
    stay_id,
    charttime,
    charttime_lag,
    charttime_lead,
    ventilation_status,
    DATE_DIFF('MINUTE', charttime_lag, charttime) / 60 AS ventduration,
    CASE
      WHEN ventilation_status_lag IS NULL
      THEN 1
      WHEN DATE_DIFF('HOUR', charttime_lag, charttime) >= 14
      THEN 1
      WHEN ventilation_status_lag <> ventilation_status
      THEN 1
      ELSE 0
    END AS new_ventilation_event
  FROM vd0
), vd2 AS (
  SELECT
    vd1.stay_id,
    vd1.charttime,
    vd1.charttime_lead,
    vd1.ventilation_status,
    ventduration,
    new_ventilation_event,
    SUM(new_ventilation_event) OVER (PARTITION BY stay_id ORDER BY charttime NULLS FIRST) AS vent_seq
  FROM vd1
)
SELECT
  stay_id,
  MIN(charttime) AS starttime,
  MAX(
    CASE
      WHEN charttime_lead IS NULL OR DATE_DIFF('HOUR', charttime, charttime_lead) >= 14
      THEN charttime
      ELSE charttime_lead
    END
  ) AS endtime,
  MAX(ventilation_status) AS ventilation_status
FROM vd2
GROUP BY
  stay_id,
  vent_seq
HAVING
  MIN(charttime) <> MAX(charttime)|'''[1:-1]

FILES['analysis/derived/sql/ventilator_setting.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.ventilator_setting; CREATE TABLE mimiciv_derived.ventilator_setting AS
WITH ce AS (
  SELECT
    ce.subject_id,
    ce.stay_id,
    ce.charttime,
    itemid,
    value,
    CASE
      WHEN itemid = 223835
      THEN CASE
        WHEN valuenum >= 0.20 AND valuenum <= 1
        THEN valuenum * 100
        WHEN valuenum > 1 AND valuenum < 20
        THEN NULL
        WHEN valuenum >= 20 AND valuenum <= 100
        THEN valuenum
        ELSE NULL
      END
      WHEN itemid IN (220339, 224700)
      THEN CASE WHEN valuenum > 100 THEN NULL WHEN valuenum < 0 THEN NULL ELSE valuenum END
      ELSE valuenum
    END AS valuenum,
    valueuom,
    storetime
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    NOT ce.value IS NULL
    AND NOT ce.stay_id IS NULL
    AND ce.itemid IN (
      224688,
      224689,
      224690,
      224687,
      224685,
      224684,
      224686,
      224696,
      220339,
      224700,
      223835,
      223849,
      229314,
      223848,
      224691
    )
)
SELECT
  subject_id,
  MAX(stay_id) AS stay_id,
  charttime,
  MAX(CASE WHEN itemid = 224688 THEN valuenum ELSE NULL END) AS respiratory_rate_set,
  MAX(CASE WHEN itemid = 224690 THEN valuenum ELSE NULL END) AS respiratory_rate_total,
  MAX(CASE WHEN itemid = 224689 THEN valuenum ELSE NULL END) AS respiratory_rate_spontaneous,
  MAX(CASE WHEN itemid = 224687 THEN valuenum ELSE NULL END) AS minute_volume,
  MAX(CASE WHEN itemid = 224684 THEN valuenum ELSE NULL END) AS tidal_volume_set,
  MAX(CASE WHEN itemid = 224685 THEN valuenum ELSE NULL END) AS tidal_volume_observed,
  MAX(CASE WHEN itemid = 224686 THEN valuenum ELSE NULL END) AS tidal_volume_spontaneous,
  MAX(CASE WHEN itemid = 224696 THEN valuenum ELSE NULL END) AS plateau_pressure,
  MAX(CASE WHEN itemid IN (220339, 224700) THEN valuenum ELSE NULL END) AS peep,
  MAX(CASE WHEN itemid = 223835 THEN valuenum ELSE NULL END) AS fio2,
  MAX(CASE WHEN itemid = 224691 THEN valuenum ELSE NULL END) AS flow_rate,
  MAX(CASE WHEN itemid = 223849 THEN value ELSE NULL END) AS ventilator_mode,
  MAX(CASE WHEN itemid = 229314 THEN value ELSE NULL END) AS ventilator_mode_hamilton,
  MAX(CASE WHEN itemid = 223848 THEN value ELSE NULL END) AS ventilator_type
FROM ce
GROUP BY
  subject_id,
  charttime|'''[1:-1]

FILES['analysis/derived/sql/vitalsign.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.vitalsign; CREATE TABLE mimiciv_derived.vitalsign AS
SELECT
  ce.subject_id,
  ce.stay_id,
  ce.charttime,
  AVG(
    CASE WHEN itemid IN (220045) AND valuenum > 0 AND valuenum < 300 THEN valuenum END
  ) AS heart_rate,
  AVG(
    CASE
      WHEN itemid IN (220179, 220050, 225309) AND valuenum > 0 AND valuenum < 400
      THEN valuenum
    END
  ) AS sbp,
  AVG(
    CASE
      WHEN itemid IN (220180, 220051, 225310) AND valuenum > 0 AND valuenum < 300
      THEN valuenum
    END
  ) AS dbp,
  AVG(
    CASE
      WHEN itemid IN (220052, 220181, 225312) AND valuenum > 0 AND valuenum < 300
      THEN valuenum
    END
  ) AS mbp,
  AVG(CASE WHEN itemid = 220179 AND valuenum > 0 AND valuenum < 400 THEN valuenum END) AS sbp_ni,
  AVG(CASE WHEN itemid = 220180 AND valuenum > 0 AND valuenum < 300 THEN valuenum END) AS dbp_ni,
  AVG(CASE WHEN itemid = 220181 AND valuenum > 0 AND valuenum < 300 THEN valuenum END) AS mbp_ni,
  AVG(
    CASE
      WHEN itemid IN (220210, 224690) AND valuenum > 0 AND valuenum < 70
      THEN valuenum
    END
  ) AS resp_rate,
  ROUND(
    CAST(AVG(
      CASE
        WHEN itemid IN (223761) AND valuenum > 70 AND valuenum < 120
        THEN (
          valuenum - 32
        ) / 1.8
        WHEN itemid IN (223762) AND valuenum > 10 AND valuenum < 50
        THEN valuenum
      END
    ) AS DECIMAL(38, 9)),
    2
  ) AS temperature,
  MAX(CASE WHEN itemid = 224642 THEN value END) AS temperature_site,
  AVG(
    CASE WHEN itemid IN (220277) AND valuenum > 0 AND valuenum <= 100 THEN valuenum END
  ) AS spo2,
  AVG(CASE WHEN itemid IN (225664, 220621, 226537) AND valuenum > 0 THEN valuenum END) AS glucose
FROM mimiciv_icu.chartevents AS ce
WHERE
  NOT ce.stay_id IS NULL
  AND ce.itemid IN (
    220045,
    225309,
    225310,
    225312,
    220050,
    220051,
    220052,
    220179,
    220180,
    220181,
    220210,
    224690,
    220277,
    225664,
    220621,
    226537,
    223762,
    223761,
    224642
  )
GROUP BY
  ce.subject_id,
  ce.stay_id,
  ce.charttime|'''[1:-1]

FILES['analysis/derived/sql/weight_durations.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.weight_durations; CREATE TABLE mimiciv_derived.weight_durations AS
WITH wt_stg AS (
  SELECT
    c.stay_id,
    c.charttime,
    CASE WHEN c.itemid = 226512 THEN 'admit' ELSE 'daily' END AS weight_type,
    ROUND(CAST(c.valuenum AS DECIMAL(38, 9)), 3) AS weight
  FROM mimiciv_icu.chartevents AS c
  WHERE
    NOT c.valuenum IS NULL
    AND c.itemid IN (226512, 224639)
    AND c.valuenum > 0
    AND c.valuenum < 1500
), wt_stg1 AS (
  SELECT
    stay_id,
    charttime,
    weight_type,
    weight,
    ROW_NUMBER() OVER (PARTITION BY stay_id, weight_type ORDER BY charttime NULLS FIRST) AS rn
  FROM wt_stg
  WHERE
    NOT weight IS NULL
), wt_stg2 AS (
  SELECT
    wt_stg1.stay_id,
    ie.intime,
    ie.outtime,
    wt_stg1.weight_type,
    CASE
      WHEN wt_stg1.weight_type = 'admit' AND wt_stg1.rn = 1
      THEN ie.intime - INTERVAL '2' HOUR
      ELSE wt_stg1.charttime
    END AS starttime,
    wt_stg1.weight
  FROM wt_stg1
  INNER JOIN mimiciv_icu.icustays AS ie
    ON ie.stay_id = wt_stg1.stay_id
), wt_stg3 AS (
  SELECT
    stay_id,
    intime,
    outtime,
    starttime,
    COALESCE(
      LEAD(starttime) OVER (PARTITION BY stay_id ORDER BY starttime NULLS FIRST),
      outtime + INTERVAL '2' HOUR
    ) AS endtime,
    weight,
    weight_type
  FROM wt_stg2
), wt1 AS (
  SELECT
    stay_id,
    starttime,
    COALESCE(
      endtime,
      LEAD(starttime) OVER (PARTITION BY stay_id ORDER BY starttime NULLS FIRST),
      outtime + INTERVAL '2' HOUR
    ) AS endtime,
    weight,
    weight_type
  FROM wt_stg3
), wt_fix AS (
  SELECT
    ie.stay_id,
    ie.intime - INTERVAL '2' HOUR AS starttime,
    wt.starttime AS endtime,
    wt.weight,
    wt.weight_type
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN (
    SELECT
      wt1.stay_id,
      wt1.starttime,
      wt1.weight,
      weight_type,
      ROW_NUMBER() OVER (PARTITION BY wt1.stay_id ORDER BY wt1.starttime NULLS FIRST) AS rn
    FROM wt1
  ) AS wt
    ON ie.stay_id = wt.stay_id AND wt.rn = 1 AND ie.intime < wt.starttime
)
SELECT
  wt1.stay_id,
  wt1.starttime,
  wt1.endtime,
  wt1.weight,
  wt1.weight_type
FROM wt1
UNION ALL
SELECT
  wt_fix.stay_id,
  wt_fix.starttime,
  wt_fix.endtime,
  wt_fix.weight,
  wt_fix.weight_type
FROM wt_fix|'''[1:-1]

FILES['analysis/external/analysis.py'] = r'''|"""Site coverage, discrete competing events and within-population standardization."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t as student
from model import train, prob, interval, influence

HERE=Path(__file__).resolve().parent
CAUSES=['positive','negative','deeper','death','transfer']
TARGETS=['valid','positive','negative','deeper']
FEATURES=['mvproxy','tx6','air6','feed2','vaso2','prop2','dex2','benzo2','opioid2','nmba6']
FIELDS=['mv6','tube6','feed6',*FEATURES]

def hide(value):
    return '<11' if 0<int(value)<11 else int(value)

def group_counts(d):
    dem=dict(n=hide(len(d)),sites=hide(d.h.nunique()),covered=hide(d.covered.sum()),
             absent=hide((~d.covered).sum()),explicit_result=hide(d.explicit_result.sum()),
             na_alone=hide((d.has_na & ~d.explicit_result).sum()))
    for ep in 'ab':
        y=d['outcome_'+ep]
        dem[ep]={v:hide((y==v).sum()) for v in [*CAUSES,'uta_only','unmapped','unqualified']}
        dem[ep]['valid']=hide(y.isin(CAUSES[:2]).sum())
    return dem

def coverage(con):
    a=con.execute('SELECT * EXCLUDE(sid) FROM f0').df()
    if not len(a) or not a.risk.sum() or a.h.nunique()<2:
        raise ValueError('cohort mismatch')
    if not (a.prev_score.isin([-4,-5]) & (a.t0-a.prev).between(1,360)).all():
        raise ValueError('transition mismatch')
    data={}
    for cutoff in [0,70,80]:
        s=a.loc[100*a.n_map>=cutoff*a.n_site]
        r=s.loc[s.risk]
        item=dict(sites=int(s.h.nunique()),transitions=hide(len(s)),covered=hide(s.covered.sum()),
                  explicit_result=hide(s.explicit_result.sum()),na_alone=hide((s.has_na & ~s.explicit_result).sum()),
                  at_index=hide((~s.risk).sum()),absent=hide((~s.covered).sum()),risk=group_counts(r),
                  minus3=group_counts(r.loc[r.score==-3]),higher=group_counts(r.loc[r.score>=-2]))
        item['risk_sites']=int(r.h.nunique())
        item['mixed_sites']=int((r.groupby('h').depth.nunique()==2).sum())
        data[str(cutoff)]=item
    rows=[]
    for _,g in a.groupby('h'):
        risk=g.loc[g.risk]
        m=int(g.covered.sum())
        l=len(g)
        rate=100*m/l
        band='80+' if 100*m>=80*l else ('70–<80' if 100*m>=70*l else '<70')
        # Mask small counts and omit the rate if either cell is withheld.
        shown=(m==0 or m>=11) and (l-m==0 or l-m>=11) and l>=11
        row=dict(transitions=hide(l),covered=hide(m) if shown or m<11 else '—',
                 percent=round(rate,2) if shown else '—',band=band,risk=hide(len(risk)))
        rows.append(row)
    rows.sort(key=lambda x:(x['band'],str(x['transitions']),str(x['covered']),str(x['risk'])))
    return data,rows

def features(d):
    for col in ['age0','prev5','gap','t0','unit','sex','h',*FEATURES]:
        if d[col].isna().any():raise ValueError('Missing analytic variable')
    result={}
    for field in FIELDS+['iv','iv_a','at24','ap_late','unknown_sex']:
        if field in ('iv','iv_a'):flag=d[field].notna()
        elif field=='at24':flag=d.t0>=1440
        elif field=='ap_late':flag=(d.t0>=1440)&d.iv_a.notna()
        elif field=='unknown_sex':flag=d.sex=='Other/unknown'
        else:flag=d[field]>0
        result[field]=[hide(flag.sum()),hide(d.loc[flag,'h'].nunique()),
                       hide((flag & (d.minus3==1)).sum()),hide((flag & (d.minus3==0)).sum())]
    return result

def matrix(d,spec):
    z={'constant':np.ones(len(d)), 'minus3':d.minus3, 'age10':(d.age0-65)/10,
       'prev5':d.prev5, 'gap2':(d.gap-2)/2, 'time_log':np.log1p(d.t0/60)-3}
    extra=[] if spec=='basic' else FEATURES
    if spec=='ap':z['apache_iva']=(d.iv_a-60)/20
    for name in extra:
        if d[name].nunique()>1:z[name]=d[name]
    x=np.column_stack(list(z.values())).astype(float)
    # All levels are penalized symmetrically. No arbitrary reference hospital is selected.
    fac=pd.get_dummies(d[['h','unit','sex']].astype(str),dtype=float)
    return np.column_stack((x,fac.to_numpy())), list(z)

def predict(x,b,w):
    hist=[]
    surv=np.ones(len(x))
    for k in range(6):
        a=interval(x,k,6)
        p=prob(a,b)
        hist.append((a,p,surv))
        surv=surv*p[:,-1]
    risks=np.zeros((len(x),len(w)))
    gradient=np.zeros((len(w),b.size))
    for a,p,s in reversed(hist):
        risks=p[:,:-1]@w.T + p[:,[-1]]*risks
        for j in range(len(w)):
            derivative=(w[j]-risks[:,[j]])*p[:,:-1]*s[:,None]
            gradient[j]+=(derivative.T@a).ravel()/len(x)
    return risks,gradient

def fit(d,ep,spec='full',ridge=.5):
    d=d.reset_index(drop=True)
    n=len(d)
    sites,ix=np.unique(d.h,return_inverse=True)
    ng=len(sites)
    info=dict(n=hide(n),sites=ng,minus3=hide(d.minus3.sum()),higher=hide(n-d.minus3.sum()),
              both=int((d.groupby('h').minus3.nunique()==2).sum()),ridge=ridge)
    if n==0 or min(d.minus3.sum(),n-d.minus3.sum())<11 or not info['both']:
        return dict(**info,status='insufficient_overlap')
    x,terms=matrix(d,spec)
    events=d['outcome_'+ep].to_numpy()
    times=d['minute_'+ep].fillna(720).to_numpy(dtype=float)
    obs,k=np.where(times[:,None]>np.arange(0,720,120))
    a=interval(x[obs],k,6)
    observed=times[obs]<=(k+1)*120
    active=[c for c in CAUSES if np.any(events==c)]
    if not active:return dict(**info,status='no_events')
    y=np.column_stack([(events[obs]==c)&observed for c in active]).astype(float)
    if y.sum()!=np.isin(events,CAUSES).sum():raise ValueError('Repeated event')
    b,h,res,diag=train(a,y,ridge)
    w=np.array([[int(c in ('positive','negative') if t=='valid' else c==t)
                 for c in active] for t in TARGETS])
    x1=x.copy();x1[:,1]=1
    x2=x.copy();x2[:,1]=0
    p,g=predict(x1,b,w)
    q,r=predict(x2,b,w)
    diff=p-q
    phi=influence(a,h,res,g-r,obs,n)+(diff-diff.mean(0))/n
    cluster=np.array([np.bincount(ix,weights=z) for z in phi.T])
    out={}
    for j,tag in enumerate(TARGETS):
        # Suppress model estimates based on small event counts.
        flag=np.isin(events,CAUSES[:2]) if tag=='valid' else events==tag
        counts=[int((flag&(d.minus3.to_numpy()==z)).sum()) for z in (1,0)]
        if any(c<11 for c in counts):
            out[tag]=None
            continue
        z=float(diff[:,j].mean())
        se=lo=hi=None
        if ng>1:
            sd=np.std(cluster[j],ddof=1)*np.sqrt(ng)
            width=student.ppf(.975,ng-1)*sd
            se,lo,hi=map(float,[sd,z-width,z+width])
        out[tag]=[float(p[:,j].mean()),float(q[:,j].mean()),z,se,lo,hi]
    return dict(**info,status='estimated',cluster_warning=ng<10,terms=terms,diagnostics=diag,estimates=out)

def model_set(d):
    result={}
    late=d.loc[(d.t0>=1440)&d.iv_a.notna()]
    mixed=d.groupby('h').minus3.transform('nunique')==2
    for key,spec,g,ridge in [('full','full',d,.5),('basic','basic',d,.5),('low_penalty','full',d,.1),
                            ('mixed','full',d.loc[mixed],.5),('late','full',late,.5),('apache','ap',late,.5)]:
        if spec=='ap' and (len(late)==0 or late.iv_a.isna().any() or late.t0.min()<1440):
            if len(late)>0:raise ValueError('Apache time alignment')
        result[key]={ep:fit(g,ep,spec,ridge) for ep in 'ab'}
    return result

def analyze(con):
    cohorts,sites=coverage(con)
    for stmt in (HERE/'features.sql').read_text(encoding='utf8').split(';'):
        if stmt.strip():con.execute(stmt)
    d=con.execute('SELECT * FROM analytic ORDER BY h,t0,score,age0,gap').df()
    if not len(d):raise ValueError('Denominator mismatch')
    print('Feature extraction complete.',flush=True)
    out=dict(coverage=cohorts,sites=sites,features={},models={})
    for key in ('0','70','80'):
        pop=d.loc[100*d.n_map>=int(key)*d.n_site]
        out['features'][key]=features(pop)
        out['models'][key]=model_set(pop)
        print('Threshold complete',key,flush=True)
    return out
|'''[1:-1]

FILES['analysis/external/features.sql'] = r'''|-- Baseline action records at or before the index transition. No outcomes or later administration times.
CREATE TEMP TABLE base0 AS
SELECT f.*, CASE WHEN age='> 89' THEN 90 ELSE try_cast(age AS INTEGER) END AS age0,
       CASE WHEN gender IN ('Female','Male') THEN gender ELSE 'Other/unknown' END AS sex,
       coalesce(unittype,'Unknown') AS unit
FROM f0 f JOIN e_patient p ON f.sid=p.patientunitstayid::INTEGER WHERE risk;

CREATE TEMP TABLE tx AS
SELECT sid,
       bool_or(regexp_matches(lower(treatmentstring),'[|]mechanical ventilation([|]|$)')) AS mv
FROM e_treatment t JOIN base0 b ON b.sid=t.patientunitstayid::INTEGER
WHERE treatmentoffset::INTEGER BETWEEN greatest(t0-360,0) AND t0
GROUP BY sid;

CREATE TEMP TABLE air AS
SELECT sid,
       bool_or(airwaytype IN ('Oral ETT','Nasal ETT','Tracheostomy')) AS tube
FROM e_respiratoryCare r JOIN base0 b ON b.sid=r.patientunitstayid::INTEGER
WHERE respcarestatusoffset::INTEGER BETWEEN greatest(t0-360,0) AND t0
GROUP BY sid;

CREATE TEMP TABLE rx AS
WITH i AS (
 SELECT sid, lower(trim(drugname)) AS med, infusionoffset::INTEGER AS t, t0,
        try_cast(drugrate AS DOUBLE) AS dose, try_cast(infusionrate AS DOUBLE) AS flow
 FROM e_infusionDrug d JOIN base0 b ON d.patientunitstayid::INTEGER=b.sid
 WHERE infusionoffset::INTEGER BETWEEN greatest(0,t0-360) AND t0
), doses AS (
 SELECT *, t>=t0-120 AS recent,
 ((dose IS NOT NULL AND isfinite(dose) AND dose>0)
    OR (dose IS NULL AND isfinite(flow) AND flow>0)) AND NOT regexp_matches(med,'volume|ivf infused|flush') AS running
 FROM i
)
SELECT sid,
       bool_or(recent) AS feed2,
       bool_or(recent AND running AND regexp_matches(med,'^(norepinephrine|noradrenaline|levophed|epinephrine|adrenaline|phenylephrine|neo-synephrine|vasopressin|dopamine|dobutamine|milrinone)([^a-z]|$)')) AS vaso,
       bool_or(recent AND running AND regexp_matches(med,'^(propofol|diprivan)([^a-z]|$)')) AS prop,
       bool_or(recent AND running AND regexp_matches(med,'^(dexmedetomidine|precedex)([^a-z]|$)')) AS dex,
       bool_or(recent AND running AND regexp_matches(med,'^(midazolam|versed|lorazepam|ativan)([^a-z]|$)')) AS benzo,
       bool_or(recent AND running AND regexp_matches(med,'^(fentanyl|sublimaze|morphine|hydromorphone|dilaudid)([^a-z]|$)')) AS opioid,
       bool_or(running AND regexp_matches(med,'^(cisatracurium|nimbex|vecuronium|rocuronium)([^a-z]|$)')) AS nmba
FROM doses GROUP BY sid;

CREATE TEMP TABLE ap AS
SELECT sid,
       CASE WHEN count(distinct try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IVa')=1
            THEN max(try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IVa') END AS score4a,
       CASE WHEN count(distinct try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IV')=1
            THEN max(try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IV') END AS score4
FROM e_apachePatientResult a JOIN base0 b ON a.patientunitstayid::INTEGER=b.sid
GROUP BY sid;

CREATE TEMP TABLE analytic AS
SELECT b.* EXCLUDE(sid), (b.score=-3)::INTEGER AS minus3,
       (b.prev_score=-5)::INTEGER AS prev5, (b.t0-b.prev)/60. AS gap,
       (tx.sid IS NOT NULL)::INTEGER AS tx6, (air.sid IS NOT NULL)::INTEGER AS air6,
       coalesce(tx.mv,false)::INTEGER AS mv6, coalesce(air.tube,false)::INTEGER AS tube6,
       (coalesce(tx.mv,false) OR coalesce(air.tube,false))::INTEGER AS mvproxy,
       (rx.sid IS NOT NULL)::INTEGER AS feed6, coalesce(rx.feed2,false)::INTEGER AS feed2,
       coalesce(rx.vaso,false)::INTEGER AS vaso2, coalesce(rx.prop,false)::INTEGER AS prop2,
       coalesce(rx.dex,false)::INTEGER AS dex2,coalesce(rx.benzo,false)::INTEGER AS benzo2,
       coalesce(rx.opioid,false)::INTEGER AS opioid2, coalesce(rx.nmba,false)::INTEGER AS nmba6,
       CASE WHEN score4a>=0 THEN score4a END AS iv_a,
       CASE WHEN score4>=0 THEN score4 END AS iv
FROM base0 b LEFT JOIN tx USING(sid) LEFT JOIN air USING(sid) LEFT JOIN rx USING(sid)
LEFT JOIN ap USING(sid);
|'''[1:-1]

FILES['analysis/external/scan.py'] = r'''|"""Run against licensed inputs locally. Only aggregate statistics leave the analysis process."""
import argparse
from pathlib import Path
import os, sys, json, time, tempfile, hashlib
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'
HERE=Path(__file__).resolve().parent
PRIOR=HERE.parent/'core'
sys.path[:0]=[str(PRIOR/'eicu'),str(PRIOR/'main')]
def view(con, data, name):
    file=(data/(name+'.csv.gz')).resolve().as_posix().replace("'","''")
    con.execute(f"""CREATE VIEW e_{name} AS SELECT * FROM read_csv('{file}',
       header=true, all_varchar=true, delim=',', quote='"', escape='"', sample_size=1000,strict_mode=true)""")

def setup(con, data):
    from recompute import summarize
    for name in ['patient','nurseCharting','treatment','respiratoryCare','infusionDrug','apachePatientResult']:
        view(con,data,name)
    for file in ('cohort.sql','endpoints.sql'):
        con.execute((PRIOR/'eicu'/file).read_text(encoding='utf-8-sig'))
    observed=summarize(con)
    if not observed['selection']:raise ValueError('Empty cohort')
    print('Cohort selection',observed['selection'],flush=True)
    con.execute("""CREATE TEMP TABLE keys0 AS
       SELECT p.sid,p.h,p.t0,p.score,p.depth,p.landmark AS risk,p.followup,
       p.minute_a,p.minute_b,p.outcome_a,p.outcome_b,
       p.origin IN ('yes','no') OR p.valid_a IS NOT NULL AS explicit_result,
       p.at_na OR p.na_time IS NOT NULL AS has_na,
       explicit_result OR has_na AS covered,
       max(m.t) AS prev,arg_max(m.score,m.t) AS prev_score
       FROM paths p JOIN mapped m ON p.sid=m.sid AND m.t<p.t0 AND m.score BETWEEN -5 AND 4
       GROUP BY ALL""")
    con.execute("""CREATE TEMP TABLE f0 AS SELECT *,
       countif(covered) OVER(PARTITION BY h) AS n_map,
       count(*) OVER(PARTITION BY h) AS n_site FROM keys0""")
    con.execute("DROP TABLE mapped")
    for cutoff in (0,70,80):
        r=con.execute(f"""SELECT count(distinct h), count(*), countif(covered), countif(risk),
        countif(risk AND outcome_a='unmapped'),countif(risk AND NOT covered)
        FROM f0 WHERE 100*n_map>={cutoff}*n_site""").fetchone()
        print('Threshold',cutoff,[x if x==0 or x>=11 else '<11' for x in r],flush=True)

def run():
    import duckdb
    ap=argparse.ArgumentParser()
    ap.add_argument('--data',type=Path,required=True)
    ap.add_argument('--scratch',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--prepare',action='store_true',help='Stop after checking the original cohort')
    arg=ap.parse_args()
    if arg.output.exists():raise FileExistsError('Use a new output file')
    started=time.time()
    with tempfile.TemporaryDirectory(prefix='ec_',dir=arg.scratch) as tmp:
        with duckdb.connect(':memory:', config={'memory_limit':'1100MB','threads':2,'temp_directory':tmp,
                                  'preserve_insertion_order':False}) as db:
            db.execute('SET enable_progress_bar=false')
            print('Started licensed cohort scan',flush=True)
            setup(db,arg.data)
            print('Cohort checked at',round(time.time()-started),'seconds',flush=True)
            if not arg.prepare:
                from analysis import analyze
                out=analyze(db)
                arg.output.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=1),encoding='utf8')
                print('Completed in',round(time.time()-started),'seconds')

if __name__=='__main__':
    try:
        run()
    except Exception as error:
        import traceback
        print(type(error).__name__,'during local computation. Source content suppressed.',
              [(Path(f.filename).name,f.lineno) for f in traceback.extract_tb(error.__traceback__)])
        raise SystemExit(1)
|'''[1:-1]

FILES['analysis/external/synthetic_test.py'] = r'''|"""Fabricated checks for timing, coverage grouping, model gradients and small samples."""
import scan
import analysis as a
import duckdb
import numpy as np
import pandas as pd

def test_sql():
    with duckdb.connect(':memory:') as db:
        db.execute("""
        CREATE TEMP TABLE f0 AS SELECT 1 sid, 150 t0, true risk;
        CREATE TEMP TABLE e_patient AS SELECT 1 patientunitstayid, '60' age, 'Female' gender, 'Surgical' unittype;
        CREATE TEMP TABLE e_treatment AS SELECT 1 patientunitstayid, 0 treatmentoffset, 'pulmonary|ventilation and oxygenation|non-invasive ventilation' treatmentstring;
        CREATE TEMP TABLE e_respiratoryCare AS SELECT 1 patientunitstayid, 151 respcarestatusoffset, 'Oral ETT' airwaytype;
        CREATE TEMP TABLE e_apachePatientResult AS SELECT 1 patientunitstayid, 'IVa' apacheversion, '70' apachescore;
        CREATE TEMP TABLE e_infusionDrug(patientunitstayid INTEGER, infusionoffset INTEGER, drugname VARCHAR, drugrate VARCHAR, infusionrate VARCHAR);
        INSERT INTO e_infusionDrug VALUES (1,30,'Norepinephrine (mcg/min)','5',NULL),
          (1,29,'Propofol (mcg/kg/min)','5',NULL),(1,151,'Propofol (mcg/kg/min)','15',NULL),
          (1,50,'Lorazepam','0','20'),(1,150,'Precedex',NULL,'1.1'),(1,90,'Fentanyl volume','5',NULL);
        ALTER TABLE f0 ADD COLUMN score INTEGER DEFAULT -3;
        ALTER TABLE f0 ADD COLUMN prev INTEGER DEFAULT 15;
        ALTER TABLE f0 ADD COLUMN prev_score INTEGER DEFAULT -5;
        """)
        db.execute((a.HERE/'features.sql').read_text(encoding='utf8'))
        row=db.execute('SELECT mvproxy,vaso2,prop2,benzo2,dex2,opioid2,iv_a FROM analytic').fetchone()
        assert row==(0,1,0,0,1,0,70)

def test_regression():
    rng=np.random.default_rng(1729)
    n=640
    x=pd.DataFrame(dict(h=np.arange(n)%12,sex=np.where(rng.integers(2,size=n),'Female','Male'),
      unit=np.where(rng.integers(2,size=n),'icu','other'),minus3=rng.integers(2,size=n),
      age0=rng.integers(18,91,size=n),prev5=rng.integers(2,size=n),gap=rng.uniform(.1,6,n),
      t0=rng.integers(10,4800,size=n),iv_a=rng.normal(90,8,size=n)))
    for k in a.FEATURES:x[k]=rng.integers(2,size=n)
    for ep in 'ab':
        x['minute_'+ep]=rng.choice([1,120,121,360,601,720],n)
        x['outcome_'+ep]=rng.choice(a.CAUSES+['unmapped'],size=n)
    fit=a.fit(x,'a')['estimates']
    assert np.allclose(np.array(fit['positive'][:3])+fit['negative'][:3],fit['valid'][:3])
    assert a.fit(x.iloc[0:0],'a')['status']=='insufficient_overlap'
    assert a.fit(x.assign(h=1),'a')['estimates']['valid'][3:] == [None]*3
    assert a.model_set(x)['apache']['b']['n']==(x.t0>=1440).sum()
    # The gradient of the standardized cumulative incidence includes prior survival.
    xx,_=a.matrix(x.iloc[:60],'basic')
    b=rng.normal(0,.06,(4,xx.shape[1]+10))
    w=np.eye(4)
    _,grad=a.predict(xx,b,w)
    eps=1e-6
    for i in (0,8,22,b.size-1):
        step=np.zeros_like(b)
        step.flat[i]=eps
        diff=(a.predict(xx,b+step,w)[0]-a.predict(xx,b-step,w)[0]).mean(0)/(2*eps)
        assert np.max(abs(diff-grad[:,i]))<1e-7

if __name__=='__main__':
    test_sql()
    test_regression()
    print('PASS: synthetic timing, mapping, sparse groups, clustered estimates and gradients.')
|'''[1:-1]

FILES['analysis/extract.py'] = r'''|"""Build the analysis cohort in protected storage."""
from pathlib import Path
import sys, argparse, duckdb, time
HERE=Path(__file__).resolve().parent
P=HERE/'core'
def setup():
    a=argparse.ArgumentParser()
    a.add_argument('--root',type=Path,required=True)
    a.add_argument('--private',type=Path,required=True)
    a.add_argument('--part',choices=['cohort','lab','support','all'],default='all')
    args=a.parse_args()
    local=args.private.resolve()
    assert not local.is_relative_to(HERE)
    local.mkdir(exist_ok=True,parents=True)
    db=duckdb.connect(config={'memory_limit':'2600MB','threads':3,'preserve_insertion_order':False,'temp_directory':(local/'spill').as_posix()})
    db.execute("set enable_progress_bar=false")
    for part,ts in [('icu','chartevents icustays inputevents procedureevents outputevents d_items'),('hosp','admissions services patients diagnoses_icd labevents d_labitems')]:
        for t in ts.split():
            f=(args.root/part/(t+'.csv.gz')).as_posix().replace("'","''")
            db.execute(f"""create view m_{t} as select * from read_csv('{f}', all_varchar=true,header=true,delim=',',quote='"',escape='"',sample_size=1000)""")
    return db, local,args.part
def run():
    db,d,part=setup()
    start=time.time()
    def log(s):print(round(time.time()-start),s,flush=True)
    def export(q,f):
        path=(d/(f+'.parquet')).as_posix().replace("'","''")
        db.execute(f"copy ({q}) to '{path}' (format parquet,compression zstd)")
        log('Saved restricted '+f)
    if part in ('all','cohort'):
        items="220181 220052 220339 223835 220224 220277 223901 223900 220739 220179 224700 224695 220045 220210 224690 223761 223762 220050 220051 220180 225312 224685 224686 224687 224688 224689 223849 229314 223848 224792 224794 224795 224797 224799 224800 226512 224639 226707 226730 220621 225664 226732 224680 227582 227583 225690 229315 229316 229317 224696 224697 229314"
        codes=','.join("'"+i+"'" for i in sorted(set(items.split())))
        q=(P/'main/source.sql').read_text().replace("'226732');","'226732',"+codes+");").replace('TEMP TABLE ce AS','TEMP TABLE allce AS')
        db.execute(q.split(';')[0])
        db.execute("create temp table ce as select * from allce where i in(228096,228332,223902,228414,226732)")
        export("select * from allce where i not in (228096,228332,223902,228414)",'phys')
        db.execute("drop table allce")
        db.execute(q.split(';',1)[1]);log('Source ready')
        db.execute((P/'main/derive.sql').read_text())
        export("select * from cm where lo between 2014 and 2022",'index')
        assert db.execute("select count(*)>=sum(lm) and sum(lm)>0 from cm where lo<=2022").fetchone()[0]
        db.execute((P/'med/medication.sql').read_text(encoding='utf-8-sig'))
        db.execute((P/'main/followup.sql').read_text())
        export('select * from landmarks where lo<=2022','risk')
        export('select * from visits','visits')
        export('select * from cam','cam')
        export('select * from vent','vent')
    if part in ('all','lab'):
        export("""select subject_id::int s, hadm_id::int hadm,charttime::timestamp t,storetime::timestamp entered,itemid::int i,try_cast(valuenum as double) n,
              case when itemid='52033' then value end as specimen, specimen_id::bigint specimen_id
              from m_labevents where itemid in ('50912','51265','50885','50821','50816','52033','50813','50820','50818','50882','50971','50983','51006','51300','51301','51221','50931','50862','50893','50902','50809','50822','50824','50810','50811','50817','50802','51222','50868')""",'labs')
    if part in ('all','support'):
        export("""select stay_id::int id,itemid::int i,starttime::timestamp st,endtime::timestamp en,storetime::timestamp entered,
        case when itemid='221906' and rateuom='mg/kg/min' and try_cast(patientweight as double) is distinct from 1 then try_cast(rate as double)*1000 else try_cast(rate as double) end as rate,
        case when itemid='221906' and rateuom='mg/kg/min' then 'mcg/kg/min' else rateuom end as rateuom,rateuom as original_uom, try_cast(amount as double) amount, statusdescription status,ordercategorydescription cat
        from m_inputevents where itemid in ('221906','221289','222315','221749','221662','221653','222168','225150','229420','221668','221385','221744','225942','225972','221833','225154','221555','222062','229233')""",'press')
        export("""select stay_id::int id,charttime::timestamp t,storetime::timestamp entered,itemid::int i,try_cast(value as double) n from m_outputevents""",'outputs')
    db.close()
if __name__=='__main__':run()
|'''[1:-1]

FILES['analysis/prepare_features.py'] = r'''|"""Private data joins. Keep every parquet in the credentialed environment."""
from extract import setup,HERE,P
import time
def main():
    db,d,part=setup()
    def use(name,file):
        path=(d/(file+'.parquet')).as_posix().replace("'","''")
        db.execute(f"create view {name} as select * from read_parquet('{path}')")
    def save(q,name):
        path=(d/(name+'.parquet')).as_posix().replace("'","''")
        db.execute(f"copy ({q}) to '{path}' (format parquet)")
    for name in ['index','phys','labs','press','outputs','vent','cam','visits']:
        use('idx' if name=='index' else name,name)
    for q in (HERE/'clinical.sql').read_text(encoding='utf8').split(';'):
        if q.strip():
            db.execute(q)
            print('Completed',q.split('create temp table ')[-1].split()[0],flush=True)
    assert db.execute('select count(*)=count(distinct id) and count(*)=(select count(*) from idx) from features').fetchone()[0]
    save('select * from features','organs')
    db.execute("""create temp table audit as with c as(
    select a.id,
     bool_or(x.val in ('Positive','Negative')) as any12,
     bool_or(x.val in ('Positive','Negative') and x.rnow>=-2) as anystrict,
     bool_or(x.val='UTA') as anyuta,
     min(x.t) filter(x.val in ('Positive','Negative') and x.t>a.t0) as firstread
    from idx a left join cam x on x.id=a.id and x.t between a.t0 and least(a.t0+interval 12 hour,a.exit_icu, a.died48)
    group by a.id), v as(
    select id, count(*) filter (before_departure and observed and current_score>=-3) as eligible,
     count(*) filter (before_departure and observed and current_score>=-3 and val in ('Positive','Negative')) as paired,
     count(*) filter (before_departure and observed and current_score=-3) as boundary,
     count(*) filter (before_departure and observed and current_score>=-3 and val='UTA') as unable
    from visits group by id)
    select c.* exclude(firstread),coalesce(eligible,0) eligible,coalesce(paired,0) paired,coalesce(boundary,0) boundary,coalesce(unable,0) unable
    from c left join v using(id)""")
    save('select * from audit','audit')
    db.execute('create view recovery as select * from idx')
    db.execute((P/'med/medication.sql').read_text(encoding='utf-8-sig'))
    save('select * from meds','allmeds')
    db.close()
if __name__=='__main__':main()
|'''[1:-1]

FILES['analysis/recorded.py'] = r'''|"""Restrict clinical support markers to available entries, as a separate time audit."""
from extract import setup,P,HERE
from analysis import fit,conditional,save,desc
import pandas as pd
def main():
    db,d,_=setup()
    for t in ['index','risk','press','phys','derived','organs','visits']:
        db.execute("create view x"+t+" as select * from read_parquet('"+(d/(t+'.parquet')).as_posix().replace("'","''")+"')")
    db.execute('create view recovery as select * from xrisk')
    q=(P/'med/medication.sql').read_text(encoding='utf-8-sig')
    assert q.count('FROM m_inputevents e')==1
    db.execute(q.replace('FROM m_inputevents e','FROM m_inputevents e JOIN xrisk x ON e.stay_id::int=x.id AND e.storetime::timestamp<=x.t0'))
    db.execute("""create temp table vs as
    with mv as (select distinct x.id from xrisk x join m_procedureevents e on e.stay_id::int=x.id
     where e.itemid='225792' and e.statusdescription<>'Rewritten' and e.starttime::timestamp<=x.t0 and e.endtime::timestamp>x.t0 and e.storetime::timestamp<=x.t0
     union select distinct x.id from xrisk x join xphys e using(id) where e.i=226732 and e.entered<=x.t0 and trim(e.v)='Endotracheal tube'
     and e.t between greatest(x.t0-interval 6 hour,x.admit) and x.t0),
     dr as (select p.id,
     bool_or(p.i in (221555,222062,229233) and p.en>=a.t0-interval 6 hour) as nmb,
     max(rate) filter(i=221662 and rateuom='mcg/kg/min' and p.st<a.t0 and p.cat='Continuous Med' and p.status<>'Bolus') as dopamine,
     max(rate) filter(i in(221289,221906) and rateuom='mcg/kg/min' and p.st<a.t0 and p.cat='Continuous Med' and p.status<>'Bolus') as adr,
     max(rate) filter(i=221653 and p.st<a.t0 and p.cat='Continuous Med' and p.status<>'Bolus') as dobu
     from xpress p join xrisk a using(id) where p.st<=a.t0 and p.entered<=a.t0 and p.status<>'Rewritten' and p.amount>0
     and p.en>greatest(a.admit,a.t0-interval 24 hour) group by p.id)
    select a.id, mv.id is not null as mv_final,coalesce(dr.nmb,false) as nmb6,
    case when dopamine>15 or adr>.1 then 4 when dopamine>5 or adr>0 then 3 when dopamine>0 or dobu>0 then 2 when o.maplow<70 then 1 when o.maplow is not null then 0 end as scv
    from xrisk a join xorgans o using(id) left join mv using(id) left join dr using(id)""")
    t=db.execute("""select a.* exclude(nmb6,mv_final),m.* exclude(id),v.* exclude(id),f.* exclude(id),
      o.* exclude(id,vaso,scv),o.vasovis as vaso
      from xindex a join meds m using(id) join vs v using(id) join xderived f using(id) join xorgans o using(id)
      order by a.id""").df()
    v=db.execute("select * from xvisits order by id,h").df()
    assert len(t)>0
    db.close()
    r={'m':{ep:fit(t,'new',ep.lower()) for ep in 'AB'},'checks':conditional(t,v,'new'),
        'counts':{k:int(t[k].sum()) for k in ('mv_final','nmb6','prop_on','dex_on','benzo_on','opioid_on','vaso')}}
    save(HERE/'recorded.json',r)
    print('Recorded support sensitivity complete')
if __name__=='__main__':main()
|'''[1:-1]

FILES['analysis/requirements.txt'] = r'''|duckdb==2.0.1
numpy==2.5.5
pandas==3.1.2
scipy==1.18.1
|'''[1:-1]

FILES['analysis/unit_check.py'] = r'''|"""Aggregate unit audit. No identifiers are emitted."""
from pathlib import Path
import argparse,duckdb,json
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--private',type=Path,required=True)
    loc=p.parse_args().private
    c=duckdb.connect(config={'threads':2,'memory_limit':'1GB'})
    c.execute("set enable_progress_bar=false")
    for k in ('index','labs','press'):
        c.execute("create view x"+k+" as select * from read_parquet('"+(loc/(k+'.parquet')).as_posix().replace("'","''")+"')")
    counts=c.execute("""select count(*),count(*) filter(l.n between 0.2 and 1),count(*) filter(l.n between 20 and 100)
    from xlabs l join xindex a using(s) where l.i=50816 and l.t>=a.t0-interval 24 hour and l.t<a.t0 and l.entered<=a.t0 and l.n is not null""").fetchone()
    press=c.execute("""select p.i,original_uom,count(*) from xpress p join xindex a using(id)
      where p.i in(221662,221289,221906) and p.cat='Continuous Med' and rate>0 and isfinite(rate) and amount>0 and isfinite(amount) and p.status not in ('Rewritten','Bolus')
      and p.st<a.t0 and p.en>greatest(a.admit,a.t0-interval 24 hour) and p.st<p.en group by 1,2 order by 1,2""").fetchall()
    def safe(n):return '<11' if 0<n<11 else n
    x=dict(gas=[safe(k) for k in counts],pressor=[[a,b,safe(z)] for a,b,z in press])
    (Path(__file__).parent/'units.json').write_text(json.dumps(x,indent=2),encoding='utf8')
    print(x)
if __name__=='__main__':main()
|'''[1:-1]

FILES['curves.py'] = r'''|"""Authorized local recomputation of interval risks and active sedative strata."""
from pathlib import Path
import argparse,sys,os,json
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H/'analysis'))
from analysis import M,baseline,np,pd,duckdb,load,save
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--private',type=Path,required=True)
    ap.add_argument('--out',type=Path,default=H/'extra.json')
    args=ap.parse_args()
    assert not args.private.resolve().is_relative_to(H)
    db=duckdb.connect(config={'threads':2,'memory_limit':'1GB'})
    def get(k):return db.execute('select * from read_parquet(?) order by id',[(args.private/(k+'.parquet')).as_posix()]).df()
    d=get('risk')
    for key in ['derived','organs']:
        d=d.merge(get(key),on='id',validate='1:1')
    db.close()
    assert len(d)>0 and d.id.is_unique and d.score.min()>=-3
    reference=load('primary.json')
    r=dict(curves={},active={})
    orig=M.baseline
    M.baseline=lambda d,drugs='full',interaction='':baseline(d,drugs,interaction,'new')
    d['group']=M.group(d.assign(**{k+'_inf2':d[k+'_on'] for k in M.DRUGS[:3]}))
    for ep in 'AB':
        z={}
        z['0']={k:[0.]*6 for k in ['valid',*M.CAUSE]}
        x,names=baseline(d)
        ts=d['h'+ep.lower()].fillna(12).to_numpy()
        obs,k=np.where(ts[:,None]>np.arange(0,12,2))
        a=M.interval(x[obs],k,6)
        y=np.column_stack([(d['e'+ep.lower()].to_numpy()[obs]==v)&(ts[obs]<=(k+1)*2) for v in M.CAUSE]).astype(float)
        b,h,res,diag=M.train(a,y)
        for t in range(2,13,2):
            risk=[];grad=[]
            for lvl in (1,0):
                p,g,_=M.pred(M.set_depth(x,names,lvl),b,6,until=t//2)
                risk.append(p);grad.append(g)
            diff=risk[0]-risk[1]
            phi=M.influence(a,h,res,grad[0]-grad[1],obs,len(d))+(diff-diff.mean(0))/len(d)
            f=M.cluster(d,phi)
            z[str(t)]={k:[float(risk[0][:,i].mean()),float(risk[1][:,i].mean()),*M.ci(diff[:,i].mean(),f[i])] for i,k in enumerate(['valid',*M.CAUSE])}
        for k in z['12']:
            assert np.allclose(z['12'][k],reference['models']['new'][ep]['est'][k][:6],rtol=0,atol=1e-9),k
            if ep=='A':
                for tt in ('2','4'):assert np.allclose(z[tt][k],reference['early'][tt][k],rtol=0,atol=1e-9)
        r['curves'][ep]=z
        result=M.fit(d,ep.lower(),interaction='drug')[0]
        assert result['strata']['combo']['n']==int((d['group']=='combo').sum())
        r['active'][ep]=result
        print(ep,'all marginal risks agree with reference estimates',flush=True)
    M.baseline=orig
    save(args.out,r)
if __name__=='__main__':main()

|'''[1:-1]

FILES['verify_all.py'] = r'''|"""Check source integrity and exercise synthetic cohorts without clinical inputs."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def verify():
    if not __debug__:
        raise RuntimeError("Run without Python optimisation to enable assertions.")
    for item in (ROOT / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        digest, name = item.split("  ", 1)
        path = ROOT / name
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError("Checksum mismatch for " + name)
        if name.endswith(".py"):
            compile(raw, name, "exec")
    sql = ROOT / "analysis/derived/sql"
    for name, digest in json.loads((sql / "upstream.json").read_text()).items():
        path = sql / Path(name).name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("Upstream SQL mismatch for " + name)
    tests = [
        ["core/main/synthetic_test.py"],
        ["core/med/synthetic_test.py"],
        ["core/eicu/synthetic_test.py", "--sql"],
        ["external/synthetic_test.py"],
    ]
    for test in tests:
        subprocess.run([sys.executable, "-B", *test], cwd=ROOT / "analysis", check=True)
    print("Source integrity and synthetic tests passed.")

if __name__ == "__main__":
    verify()
|'''[1:-1]


if __name__ == "__main__":
    write_source(FILES)
"""Write the ICU assessment source tree and a matching ZIP using standard Python."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo


def write_source(files):
    folder = Path("src")
    archive = Path("src.zip")
    if folder.exists() or archive.exists():
        raise FileExistsError("Run in an empty working directory without src or src.zip.")
    contents = {key: value.encode("utf-8") for key, value in files.items()}
    for row in files["SHA256SUMS"].splitlines():
        expected, key = row.split("  ", 1)
        if sha256(contents[key]).hexdigest() != expected:
            raise ValueError("Source checksum mismatch for " + key)
    for key in contents:
        path = Path(key)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError("Invalid path")
    folder.mkdir()
    with ZipFile(archive, "x") as z:
        for name, data in sorted(contents.items()):
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(data)
            info = ZipInfo("src/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    print(len(contents), "files written to src and src.zip")
    print("SHA-256", sha256(archive.read_bytes()).hexdigest())


FILES = {}

FILES['SHA256SUMS'] = r'''|e5a5ca91f067bc48215172ecb24288d66dbe5d026cb612075a7faef385a4d3f7  analysis/analysis.py
a69475764bb513381b210c99917bd213be36492e79cdcd432c022ff475055125  analysis/clinical.sql
586386a1fa5014afdb6b1e04c8011643518b6078fcc64c8ac05d8c8e30558cb0  analysis/core/eicu/cohort.sql
ae006a4651f1f25dbbb35e55d286da8b9eb97bf43786f2a18b02fddd53971606  analysis/core/eicu/endpoints.sql
60c633a46ee239f8d504e778b397a7ac1d3b8a7b289adf3f81e295b024887353  analysis/core/eicu/recompute.py
933faf1c84544947b08e4d297699890741d3ce99e74d1943ae64874e8fc9dc26  analysis/core/eicu/synthetic_test.py
4ac79787536f6201cf884160c1608447696c3bf421bf45c34404fc98e0564cb9  analysis/core/main/census.py
d0d133af163b7723b79f70b71cbd6930cd62f4a5171fdfaaa00d0c66b02e1674  analysis/core/main/derive.sql
81f4a94e3c4c3bf11672eaf95f0ae9b94c6c047a8c5527c13afa11881ea06f58  analysis/core/main/fitting.py
5b079d0e4a923bdcd0a9b778edbf0bae948b68e3d2340d97fe1bc0c4312c3b15  analysis/core/main/followup.sql
429038b680f7de3f6f161d84ec4ea4b3c2c3ae38fa18b53fd00e8d3b2cd25171  analysis/core/main/model.py
b893e9f289de5712249d9f88c5149799e024e01a991fa085a18b7d3a5bc780e9  analysis/core/main/scan.py
8e53157cd262b400e5e12e90e5863f65d3e865344165e23292668602d74fdc86  analysis/core/main/source.sql
9b9526c46460ea513dc17840e931ff8a26be68aa2b6ab3e36b1fc07353d367c5  analysis/core/main/stress.py
34eedf10897c06d5040e53179383e0db5467ed9aed6f0481637bd5c4ffdaeff6  analysis/core/main/synthetic_test.py
a393ed91d52bbbc7ba9ecb998fe0e3599616b28d1ffb829aaf5816334b0ed2cc  analysis/core/med/medication.sql
14d23e34be8020a8f24400eda18c4a3ad7f9e45b25243ed720760a6972cb4939  analysis/core/med/synthetic_test.py
de5d181d5860e1fc40387348b354a29cc4234a9dcc97bc09923deae9c5404d59  analysis/derived/build_cache.py
5831e7b03682de2bef97082b279ca396df9bf7194b473f9f4e0204f365ae88d3  analysis/derived/scores.py
fa5b4187cc5da20dc4f27d76d59c8507d1389a76559b5f56ab48a222d1eb3bb5  analysis/derived/sql/LICENSE.txt
39666414728a21c9ed3efc4407ac2afe29b184847178895c55202ec9735baa27  analysis/derived/sql/age.sql
1b2f97d6069ceb650690ce64b3e88371ac8274e296f8785f36f77d1faf084034  analysis/derived/sql/antibiotic.sql
b6a31eed363582f20580de13406494699a1b4c68edc1bc3e45c2f421037a17f8  analysis/derived/sql/apsiii.sql
4b577c08f5c7d72d45da08a5ef16c7aa07fba4b13af5af14e665be6ae2511f52  analysis/derived/sql/bg.sql
72e141d2e5504c06eaeaeedf3a6e5e63df80e1b17e1b41ab23a5a9b9c78fb029  analysis/derived/sql/charlson.sql
b3702e5b85ec1116e0013e0ba646291ae7d9e5a95e94125ef407c80895d0a513  analysis/derived/sql/chemistry.sql
d5de5c0f8df5d58a726526811240bb13bf775f1319acf1da24df14368995001a  analysis/derived/sql/complete_blood_count.sql
f514b7e2ade37032e98c51ba82bf592244d1f1d5384b63b541d455f957b33df0  analysis/derived/sql/dobutamine.sql
75284fe0209c7a19b0c859d11d2658e56385430bad38c9aaa75174667ea861ec  analysis/derived/sql/dopamine.sql
19372275662b2330963902cc19dd96b295d61d4db7145de52f7ee36ac9fdd927  analysis/derived/sql/enzyme.sql
b021cd639961440438faa0e0573363b35be10f3c2b9c8da041b79e1431d470a0  analysis/derived/sql/epinephrine.sql
43810b889deeaa4104e7958bc2042bfe6a195954d2fdd889556b0c22d6e7ec07  analysis/derived/sql/first_day_gcs.sql
1166d567e3773389136bf95bb2951a6cdce8a65f69adc7260ae2b2d9098561d0  analysis/derived/sql/first_day_lab.sql
81b5afffa2634d99000819cab717979b003e070d10b7d68ac3106d10fbc813fb  analysis/derived/sql/first_day_sofa.sql
6d46386e04fa44683e76c15c5696198ddc64100e7103222eea99d69fdcee0f95  analysis/derived/sql/first_day_urine_output.sql
432b55a76286843cdcccc50efbf18e6af2f40bdc8ea49f293ec36f0f4b18f46e  analysis/derived/sql/first_day_vitalsign.sql
ebea0def4a33a76ce18ea172a2187e0f25a97dac47f65c744d0e8c8672e72c34  analysis/derived/sql/gcs.sql
81455a58f9a4b9abfee9bdeaa0b4bd5f8fbd9169e646027301d884ac29688df4  analysis/derived/sql/icustay_hourly.sql
8d13e38fac6cd0b106e025b0bedadd1069b2c6728b4b919e4a2ae8a21e783451  analysis/derived/sql/icustay_times.sql
4085001f87dcdeeccde5877eb0dd3cc9718c7a8aab2bb57c2a6ab41c063ffabd  analysis/derived/sql/norepinephrine.sql
67dd3c13b6c75ee3b3566bbf60fac30f89d332d5a10418d7d63b43421210a646  analysis/derived/sql/oasis.sql
1711e59b7feebfab31647667cf79c4383fafaee02eaa6153ad8578cd54068165  analysis/derived/sql/oxygen_delivery.sql
af07e7d0ea85d0b4e3ad4620e03ed15a90638d7d09f507f7d8c1d15954b5c9e9  analysis/derived/sql/sapsii.sql
3ba6b0f7008faab62fddb2f4b2a73b818330ed7afa268b4e6480ab03335882cd  analysis/derived/sql/sepsis3.sql
35543af4d55720e15e9da6e410f33fb1208a10b9c11879fc7e2a18f1f38af6f5  analysis/derived/sql/sofa.sql
4f0990791396624b4f6e70eaf1c59f1cf8ed194c3839cd3472c12d419cc97088  analysis/derived/sql/suspicion_of_infection.sql
98966304c25c8b57767251153a7da093494c0d9a2b6050386569137e155714da  analysis/derived/sql/upstream.json
9b9c5fd0fa1ae9cf676868bd7f1c6b248c57613e9874dc38dc2951f7db94231a  analysis/derived/sql/urine_output.sql
70a70f6014ef701feed8e474ecae39e344511dcac621044daf3d8999febdb100  analysis/derived/sql/urine_output_rate.sql
2100128a7e2613102ba8ef6dc628c4f52669911550327f378fc33cb169de3a9d  analysis/derived/sql/ventilation.sql
9528bc6180a9ef2a559298eb3be7b1e485db874711eafa5f25380d484b2e51a7  analysis/derived/sql/ventilator_setting.sql
0d28672f3a1081cd81a5e7f1a7d0413fc8e4ecc8cac9146e93222789ef0d8900  analysis/derived/sql/vitalsign.sql
b9c4cf351b3b8e7e671ffab70c3b163ffb6e23bee1ec45b252ac177c85812205  analysis/derived/sql/weight_durations.sql
84a122a14b6423e1ea4c7abdc046abdfc112812c3d1be2c0983dd7561bd35e98  analysis/external/analysis.py
bcc154bbfcaefed3239cad7e0b6e6f5c440641ee0ddf45db41ad8692913b33f1  analysis/external/features.sql
6a971d23212dea13698886465140efcd26332830df1c518c3f4c637149909952  analysis/external/scan.py
160c31c64e0ebb854fdbb320bd6d80e38bdc6d97e6ee8802bb75681c45c878fa  analysis/external/synthetic_test.py
8a729177465db9184c905aeb1cdb8bdc2749429926eaae70e950c0f8943e607c  analysis/extract.py
5faf4bf42a7e885e009bb09abe724def46c0c19ed3045d71ee602548aae8608f  analysis/prepare_features.py
a20b2650f83439f9ca00c18bef47d780205cabc400f0920e8332835de08b8f57  analysis/recorded.py
90acdc675f3aab48f63389f5198b177be43444b48b4f1b43bf6dddd0c5b0222b  analysis/requirements.txt
e521e8e75eed190185302b3e0b1e8fb69b75cd625293ac2827bb63fbc251130e  analysis/unit_check.py
ddc4a61168f5492c1a96aad04a4a57f3a7481e902a578ddeb2e3a4cc7bb63035  curves.py
ab60d233559a74a9125cd1fa17287b15eb28e9de7de3ea167c394d77a26140a8  verify_all.py
|'''[1:-1]

FILES['analysis/analysis.py'] = r'''|"""Estimate aggregate risks using authorised local extracts."""
import argparse,sys,json,math,os
from pathlib import Path
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import numpy as np,pandas as pd,duckdb
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H/'core/main'))
import model as M, census
from scipy.special import expit
def load(p):return json.loads((H/p).read_text(encoding='utf-8-sig'))
def native(z):
    if isinstance(z,np.generic):return z.item()
    raise TypeError(type(z).__name__)
def save(f,data):
    f.write_text(json.dumps(data,ensure_ascii=False,indent=1,default=native,allow_nan=False),encoding='utf8')
orig=M.baseline
def baseline(d,drugs='full',interaction='',kind='new'):
    X,names=orig(d,drugs,interaction)
    if kind=='old':return X,names
    v={}
    def add(key,s):
        a=s.astype(float)
        if a.isna().all():return
        if a.isna().any():v[key+'_missing']=a.isna().astype(float)
        v[key]=a.fillna(a.median())
    for k in ('elective','non_elective','unknown'):add('service_'+k,d.svc==k)
    add('priorCCI',d.cci_prior/3);add('prior_coding',d.prior_dx)
    for k in ['srsp','splt','sliv','scv','sren']:
        add(k,d[k])
    add('vasopressor',d.vasovis if kind=='visible' else d.vaso)
    add('fio2',(d.fiohigh-40)/20)
    add('peep',(d.peephigh-5)/5)
    if kind=='cns':add('cns',d.scns)
    if kind in ('oasis_pre','sofa_pre','apsiii_pre','sapsii_pre'):
        add(kind,d[kind]/10)
    if kind=='continuous':
        for k,scale in [('crhigh',2),('pltlow',100),('bili',3),('pfmin',100),('maplow',20)]:
            add(k,(d[k]-d[k].median())/scale)
    for k,a in v.items():
        if np.ptp(np.asarray(a))>0:
            X=np.column_stack((X,np.asarray(a)));names.append(k)
    assert np.isfinite(X).all()
    return X,names
def evalue(r):
    a=max(r,1/r)
    return a+math.sqrt(a*(a-1))
def fit(d,kind,ep='a',step=2):
    """Same ordered-event multinomial likelihood. Joint log risk ratio contrasts."""
    d=d.reset_index(drop=True)
    X,names=baseline(d,kind=kind)
    n=len(d);nt=12//step
    end=d['h'+ep].fillna(12).to_numpy()
    obs,k=np.where(end[:,None]>np.arange(0,12,step))
    a=M.interval(X[obs],k,nt)
    first=d['e'+ep].to_numpy()
    y=np.column_stack([(first[obs]==c)&(end[obs]<=(k+1)*step) for c in M.CAUSE]).astype(float)
    assert int(y.sum())==np.isin(first,M.CAUSE).sum()
    b,h,res,diag=M.train(a,y)
    z=[]
    for level in (1,0):
        p,g,_=M.pred(M.set_depth(X,names,level),b,nt)
        mean=p.mean(0)
        phi=M.influence(a,h,res,g,obs,n)+(p-mean)/n
        z.append((mean,M.cluster(d,phi)))
    p,pi=z[0];q,qi=z[1]
    out={}
    for j,label in enumerate(('valid',*M.CAUSE)):
        rd=M.ci(p[j]-q[j],pi[j]-qi[j])
        lr,se,lo,hi=M.ci(math.log(p[j]/q[j]),pi[j]/p[j]-qi[j]/q[j])
        rr,L,U=map(math.exp,(lr,lo,hi))
        out[label]=[p[j],q[j],*rd,rr,L,U,evalue(rr),1. if L<=1<=U else evalue(L if L>1 else U)]
    return dict(n=n,n3=int((d.score==-3).sum()),diagnostics=diag,terms=names,est=out)
def conditional(d,v,kind):
    census.baseline=lambda g:baseline(g,kind=kind)
    try:return census.conditional(d,v)
    finally:census.baseline=orig
def era(d,target):
    """Standardize the three eras to one common observed population."""
    periods=['2014-16','2017-19','2020+']
    y=d[target].astype(int).to_numpy()[:,None]
    out={}
    for kind in ['raw','old','new']:
        if kind=='raw':
            rates=[float(d.loc[d.band==v,target].mean()) for v in periods]
            out['n']=[int(sum(d.band==v)) for v in periods]
            out['counts']=[int(sum(d.loc[d.band==v,target])) for v in periods]
            out[kind]=rates+[rates[2]-rates[0]]
            continue
        x,lab=baseline(d,kind=kind)
        b,h,r,diag=M.train(x,y)
        rates=[];ff=[]
        for era in periods:
            a=x.copy()
            for j,k in enumerate(lab):
                if k.startswith('era_'):a[:,j]=float(k[4:]==era)
            p=expit(a@b.T)[:,0]
            g=(p*(1-p))@a/len(d)
            phi=M.influence(x,h,r,g[None,:],np.arange(len(d)),len(d))[:,0]+(p-p.mean())/len(d)
            rates.append(float(p.mean()));ff.append(phi)
        out[kind]=rates+M.ci(rates[2]-rates[0],M.cluster(d,(ff[2]-ff[0])[:,None])[0])
    return out
def quant(v):
    good=v.dropna()
    if len(good)<11:return None
    return [float(k) for k in np.quantile(good.astype(float),[.25,.5,.75])]
def safe(n):return '<11' if 0<n<11 else int(n)
def desc(d):
    continuous='age icu_hours cci_prior cci_full cci_full_noage oasis apsiii sapsii sofa oasis_pre apsiii_pre sapsii_pre sofa_pre pfmin pflast peephigh peepend fiohigh fioend maplow maplast crhigh crlast pltlow pltlast bili bililast urine gcsmin gcslast srsp splt sliv scv sren scns five six'.split()
    flags='cci_pos cvicu prop_on dex_on benzo_on opioid_on nmba_on prior_dx has_prior day1_eligible sepsis3 sepsis3_before medical elective non_elective unknown vaso vasovis mv_final full5'.split()
    a={'n':len(d)}
    for k in continuous+flags:
        if k not in d:continue
        s=d[k];m=int(s.isna().sum())
        a[k]=[safe(m),quant(s) if k in continuous else safe(s.fillna(0).astype(int).sum())]
    return a
def groups(d):return [('all',d),('minus3',d[d.score==-3]),('lighter',d[d.score>=-2])]
def audit(d):
    rows={}
    for k,z in groups(d):
        count=lambda t:safe(t.sum())
        nov=~z.any12
        valid=z.ea.isin(['positive','negative'])
        first3=(z.ea=='positive')&(z.r_at_a==-3)
        rows[k]=dict(n=len(z),broad=count(z.any12),strict=count(z.anystrict),A=count(valid),AN=count(z.ea=='negative'),BN=count(z.eb=='negative'),BP=count(z.eb=='positive'),BD=count(z.eb=='deep'),B=count(z.eb.isin(['positive','negative'])),
          lost=count(z.any12&~z.anystrict),lost3=count(z.any12&~z.anystrict&valid&(z.r_at_a==-3)),first3=count(first3),firstpos=count(z.ea=='positive'),
          no_result=count(nov),no_opp=count(nov&(z.eligible==0)),deep_no_result=count(nov&(z.ea=='deep')),
          no_opp_deep=count(nov&(z.eligible==0)&(z.ea=='deep')),other_comp=count(nov&z.ea.isin(['death','exit'])),
          uta=count(z.ea=='uta'),blank=count(z.ea=='blank'),return_first=count(z.ea=='deep'),
          checks=int(z.eligible.sum()),paired=int(z.paired.sum()),boundary=int(z.boundary.sum()),unassessable=int(z.unable.sum()),
          empty=int((z.eligible-z.paired-z.unable).sum()),eligible_stays=count(z.eligible>0))
    return rows
def downstream(d):
    out={}
    for k in ['all','negative','positive','deep','uta','blank','death','exit']:
        z=d if k=='all' else d[d.ea==k]
        at12=z[(z.exit_icu>z.t0+pd.Timedelta(hours=12))&((z.died48.isna())|(z.died48>z.t0+pd.Timedelta(hours=12)))]
        out[k]=dict(n=len(z),los=quant((z.exit_icu-z.admit).dt.total_seconds()/86400),remaining=quant((z.exit_icu-z.t0).dt.total_seconds()/86400),mv=quant(z.vm),n12=safe(len(at12)),mv12=quant(at12.vm12),icu=safe(z.icudeath.sum()),hosp=safe(z.hospdeath.sum()))
    return out
def run():
    ap=argparse.ArgumentParser()
    ap.add_argument('--private',required=True,type=Path);ap.add_argument('--out',type=Path,default=H/'primary.json')
    args=ap.parse_args();loc=args.private.resolve();out=args.out
    db=duckdb.connect(config={'threads':2,'memory_limit':'1GB'})
    def get(k):
        return db.execute("select * from read_parquet(?) order by id",[(loc/(k+'.parquet')).as_posix()]).df()
    t=get('index')
    for key in ('derived','organs','audit','allmeds'):
        o=get(key)
        assert set(t.columns).intersection(o.columns)=={'id'},(key,set(t.columns).intersection(o.columns))
        t=t.merge(o,on='id',validate='1:1')
    v=get('visits').sort_values(['id','h'])
    d0=get('risk')
    db.close()
    for k in ['any12','anystrict','anyuta']:t[k]=t[k].fillna(False)
    for label in ['medical','elective','non_elective','unknown']:t[label]=(t.svc==label)
    t['cci_pos']=t.cci_prior>0
    t['cvicu']=t.unit.str.contains('CVICU',regex=False)
    components=t[['srsp','splt','sliv','scv','sren']]
    t['five']=components.fillna(0).sum(axis=1)
    t['six']=t.five+t.scns.fillna(0)
    t['full5']=components.notna().all(axis=1)
    t['av']=t.ea.isin(['positive','negative'])
    t['noentry']=~(t.any12|t.anyuta)
    t['inclusive']=t.av|~t.lm
    d=t[t.lm].reset_index(drop=True)
    assert 0 < d.s.nunique() <= len(d) <= len(t) and d.id.is_unique
    assert np.array_equal(d.id,d0.id)
    assert np.array_equal(orig(d)[0],orig(d0)[0])
    assert 0 <= d.av.sum() <= len(d) and (d.eligible>=0).all()
    assert (t.day1_eligible.astype(bool)==(t.icu_hours>=24)).all()
    assert (t.vm>=0).all() and (t.vm<=((t.exit_icu-t.t0).dt.total_seconds()/3600)+.001).all()
    res={'baseline':{coh:{k:desc(sub) for k,sub in groups(z)} for coh,z in [('all',t),('risk',d)]},'audit':audit(d),'outcomes':downstream(d),
    'period':{k:era(dt,f) for k,dt,f in [('total_any',t,'any12'),('total_first',t,'inclusive'),('total_blank',t,'noentry'),('risk_first',d,'av'),('risk_any',d,'any12')]},'models':{},'checks':{}}
    if os.environ.get('ICU_RESUME')=='1' and out.exists():
        r0=json.loads(out.read_text(encoding='utf8'))
        assert res['baseline']==r0['baseline'] and res['audit']==r0['audit']
        res=r0
    save(out,res)
    for tag,kind,g,step in [('old','old',d,2),('new','new',d,2),('cns','cns',d,2),('visible','visible',d,2),('continuous','continuous',d,2),
                             ('hour1','new',d,1),('hour4','new',d,4),('firststay','new',d.sort_values(['admit','t0','id']).drop_duplicates('s'),2),
                             ('dropflags','new',d[~(d.neuro|d.aph24|d.nmb6)],2),
                             ('prior','new',d[d.prior_dx],2),('no_uta','new',d[d.z=='blank'],2),('late','new',d[d.icu_hours>=24],2)]+[(k,k,d[d.icu_hours>=24],2) for k in ['oasis_pre','sofa_pre','apsiii_pre','sapsii_pre'] if k in d]:
        if tag in res['models']:continue
        res['models'][tag]={}
        for ep in ('A','B'):
            est=fit(g,kind,ep.lower(),step)
            res['models'][tag][ep]=est
        if tag in ('old','new','cns','late','apsiii_pre'):
            check=conditional(g,v,kind)
            res['checks'][tag]=check
        save(out,res);print('Verified',tag,len(g),flush=True)
    M.baseline=lambda d,drugs='full',interaction='':baseline(d,drugs,interaction,'new')
    try:
        res['new_epoch']={e:M.fit(d,e.lower(),interaction='era')[0] for e in ('A','B')}
        res['components']=M.fit(d,split=True)[0]['overall']['estimates']
        res['early']={h:M.fit(d,through=h)[0]['overall']['estimates'] for h in [2,4]}
        import stress
        stress.baseline=M.baseline
        res['rechecks']=stress.reassessment(d,v)
    finally:M.baseline=orig
    save(out,res);print('Completed',flush=True)
if __name__=='__main__':run()
|'''[1:-1]

FILES['analysis/clinical.sql'] = r'''|-- All analysis times use chart events up to the index, with strict availability
-- guards on new physiological and laboratory values. Only outcome fields use later data.
create temp table adm as
select a.id,a.admit,a.t0,a.exit_icu,h.hadm_id::int as hadm,a.s,h.admittime::timestamp as hosp_time,
h.admission_type, h.hospital_expire_flag::int as hospdeath,
case when h.deathtime::timestamp between a.admit and a.exit_icu then 1 else 0 end as icudeath
from idx a join m_icustays k on k.stay_id::int=a.id join m_admissions h on h.hadm_id=k.hadm_id;
create temp table surgery as
select a.id, case when regexp_matches(upper(arg_max(curr_service,transfertime::timestamp)),'SURG|^ORTHO$')
then case when first(a.admission_type) in ('ELECTIVE','SURGICAL SAME DAY ADMISSION') then 'elective' else 'non_elective' end
when count(curr_service)>0 then 'medical' else 'unknown' end as svc
from adm a left join m_services s on s.hadm_id::int=a.hadm and s.transfertime::timestamp<=a.admit
group by a.id;
create temp table f as
select a.id,p.t,p.i,p.n,case when p.i=223835 then
 case when p.n between 0.2 and 1 then 100*p.n when p.n between 20 and 100 then p.n end end as fio
from phys p join idx a on a.id=p.id
where p.i in(220181,220052,225312,223835,220339,224700,220224,220277,223901,223900,220739,226732)
and p.t>=greatest(a.admit,a.t0-interval 24 hour) and p.t<a.t0 and p.entered<=a.t0;
create temp table obs as
select id, min(n) filter(i in(220181,220052,225312) and n between 15 and 250) as maplow,
arg_max(n,t) filter(i in(220181,220052,225312) and n between 15 and 250) as maplast,
max(fio) as fiohigh,arg_max(fio,t) as fioend,
max(n) filter(i in(220339,224700) and n between 0 and 50) as peephigh,
arg_max(n,t) filter(i in(220339,224700) and n between 0 and 50) as peepend,
min(n) filter(i=220277 and n between 50 and 100) as spmin
from f group by id;
create temp table gcs as with comp as (
select id,t,max(n) filter(i=220739 and n between 1 and 4) as eye,
max(n) filter(i=223901 and n between 1 and 6) as motor,
max(n) filter(i=223900 and n between 1 and 5) as verbal
from f where i in (220739,223900,223901) group by id,t)
select id,min(eye+motor+verbal) as gcsmin, arg_max(eye+motor+verbal,t) as gcslast from comp group by id;
create temp table li as
select a.id,l.t,l.i,l.n,l.specimen,l.specimen_id
from labs l join adm a on l.s=a.s and (l.hadm=a.hadm or l.hadm is null)
where i in (50912,51265,50885,50821,50816,52033) and l.t>=greatest(a.hosp_time,a.t0-interval 24 hour)
and l.t<a.t0 and l.entered<=a.t0;
create temp table blood as
select id,max(n) filter(i=50912 and n>0 and n<=80) as crhigh,
min(n) filter(i=51265 and n>=0 and n<=3000) as pltlow,max(n) filter(i=50885 and n>=0 and n<=150) as bili,
arg_max(n,t) filter(i=50912 and n>0 and n<=80) as crlast,
arg_max(n,t) filter(i=51265 and n>=0 and n<=3000) as pltlast,arg_max(n,t) filter(i=50885 and n>=0 and n<=150) as bililast
from li group by id;
create temp table gas as
with art as (
select id,t,specimen_id,max(n) filter(i=50821 and n between 10 and 800) as po,
max(case when n between 0.2 and 1 then n*100 when n between 20 and 100 then n end) filter(i=50816) as labfio
from li where i in (52033,50816,50821)
group by id,t,specimen_id having bool_or(i=52033 and upper(trim(specimen)) in ('ART.','ART','ARTERIAL')) and po is not null),
match as (select a.id,a.t,a.po,coalesce(a.labfio,arg_max(b.fio,b.t)) as fi
from art a left join f b on a.id=b.id and b.fio is not null and b.t between a.t-interval 2 hour and a.t
group by a.id,a.t,a.po,a.labfio)
select m.id,m.t,m.po*100/m.fi as pf, exists(select 1 from vent v where v.id=m.id and m.t>=v.start_mv and m.t<v.stop_mv) as invasive
from match m;
create temp table resp as
select id,min(pf) as pfmin,arg_max(pf,t) as pflast,min(pf) filter(invasive) as pfinv, count(*) as gases
from gas group by id;
create temp table renal as
select u.id,case when count(distinct date_trunc('hour',u.t))>=12 and min(u.t)<=max(a.t0)-interval 20 hour and max(u.t)>=max(a.t0)-interval 4 hour
then greatest(sum(case when u.i=227488 and u.n>0 then -u.n else u.n end),0) end as urine
from outputs u join idx a using(id)
where u.i in(226559,226560,226561,226584,226563,226564,226565,226567,226557,226558,227488,227489)
and u.t>=a.t0-interval 24 hour and u.t<a.t0 and u.entered<=a.t0 and u.t>=a.admit and a.t0>=a.admit+interval 24 hour
and u.n is not null group by u.id;
create temp table active as
select p.id, bool_or(p.i<>221653 and p.st<=a.t0 and p.en>a.t0) as pressor,
bool_or(p.i<>221653 and p.st<=a.t0 and p.en>a.t0 and p.entered<=a.t0) as pressor_seen,
max(rate) filter(i=221662 and rateuom='mcg/kg/min' and p.st<a.t0) as dopamine,
max(rate) filter(i in(221289,221906) and rateuom='mcg/kg/min' and p.st<a.t0) as adr,
max(rate) filter(i=221653 and p.st<a.t0) as dobu
from press p join idx a using(id)
where p.i in (221906,221289,222315,221749,221662,221653) and p.cat='Continuous Med'
and rate>0 and isfinite(rate) and amount>0 and isfinite(amount) and p.status not in ('Rewritten','Bolus')
and p.st<=a.t0 and p.en>greatest(a.admit,a.t0-interval 24 hour) and p.st<p.en group by p.id;
-- Merge overlapping ventilation records before calculating observed duration after the index and after hour 12.
create temp table ventilation_time as
with vv as (
select v.id,greatest(v.start_mv,a.t0) as st,least(v.stop_mv,a.exit_icu) as en,a.t0
from vent v join idx a on v.id=a.id where v.stop_mv>a.t0 and v.start_mv<a.exit_icu and v.stop_mv>v.start_mv
), step as (
select *,max(en) over(partition by id order by st,en rows between unbounded preceding and 1 preceding) prior_end from vv)
select id,sum(greatest(0,epoch(en-greatest(st,prior_end))/3600)) as vm,
sum(greatest(0,epoch(en-greatest(st,prior_end,t0+interval 12 hour))/3600)) as vm12 from step group by id;
create temp table features as
select a.id,a.svc,icudeath,hospdeath,coalesce(vm,0) vm,coalesce(vm12,0) vm12,
o.* exclude(id),b.* exclude(id),r.* exclude(id),g.* exclude(id),urine,
coalesce(pressor,false)::int as vaso,coalesce(pressor_seen,false)::int as vasovis,
case when pfinv<100 then 4 when pfinv<200 then 3 when pfmin<300 then 2 when pfmin<400 then 1 when pfmin is not null then 0 end as srsp,
case when pltlow<20 then 4 when pltlow<50 then 3 when pltlow<100 then 2 when pltlow<150 then 1 when pltlow is not null then 0 end as splt,
case when bili>=12 then 4 when bili>=6 then 3 when bili>=2 then 2 when bili>=1.2 then 1 when bili is not null then 0 end as sliv,
case when dopamine>15 or adr>.1 then 4 when dopamine>5 or adr>0 then 3 when dopamine>0 or dobu>0 then 2 when maplow<70 then 1 when maplow is not null then 0 end as scv,
case when crhigh>=5 or urine<200 then 4 when crhigh>=3.5 or urine<500 then 3 when crhigh>=2 then 2 when crhigh>=1.2 then 1 when crhigh is not null or urine is not null then 0 end as sren,
case when gcsmin<6 then 4 when gcsmin<10 then 3 when gcsmin<13 then 2 when gcsmin<15 then 1 when gcsmin=15 then 0 end as scns
from surgery a join adm using(id) left join obs o using(id) left join blood b using(id) left join resp r using(id) left join gcs g using(id)
left join renal using(id) left join active using(id) left join ventilation_time using(id);
|'''[1:-1]

FILES['analysis/core/eicu/cohort.sql'] = r'''|-- Adult stays and unit discharge, with no inference from later hospital deaths.
CREATE TEMP TABLE ep AS
SELECT patientunitstayid::INTEGER AS sid, hospitalid::INTEGER AS h,
       unitdischargeoffset::INTEGER AS stop_min,
       unitdischargestatus AS final_status
FROM e_patient
WHERE CASE WHEN age='> 89' THEN 90 ELSE try_cast(age AS INTEGER) END >= 18;

-- Use only the mapped fields and additional named delirium entries.
CREATE TEMP TABLE chart AS
SELECT patientunitstayid::INTEGER AS sid, nursingchartoffset::INTEGER AS t,
       nursingchartcelltypevallabel AS lbl, nursingchartcelltypevalname AS att,
       nursingchartvalue AS val
FROM e_nurseCharting
WHERE nursingchartcelltypevalname IN ('Sedation Scale','Sedation Score','Delirium Scale','Delirium Score')
   OR (nursingchartcelltypevallabel='RASS' AND nursingchartcelltypevalname='Value')
   OR regexp_matches(nursingchartcelltypevallabel,'(cam|deliri)','i')
   OR regexp_matches(nursingchartcelltypevalname,'(cam|deliri)','i');

-- Retain historical scale-first mapping. Audit ambiguous chart minutes separately.
CREATE TEMP TABLE mapped AS
WITH f AS (
 SELECT sid,t,
 bool_or(att='Sedation Scale' AND val='RASS') AS rass_scale,
 min(try_cast(val AS INTEGER)) FILTER(att='Sedation Score') AS low_score,
 max(try_cast(val AS INTEGER)) FILTER(att='Sedation Score') AS high_score,
 min(try_cast(val AS INTEGER)) FILTER(lbl='RASS' AND att='Value') AS direct_low,
 max(try_cast(val AS INTEGER)) FILTER(lbl='RASS' AND att='Value') AS direct_high,
 bool_or(att='Delirium Scale' AND val='CAM-ICU') AS cam_scale,
 bool_or(att='Delirium Score' AND val='Yes') AS pos,
 bool_or(att='Delirium Score' AND val='No') AS neg,
 bool_or(att='Delirium Score' AND val='N/A') AS na,
 bool_or(regexp_matches(lbl||' '||att,'(cam|deliri)','i')) AS named
 FROM chart JOIN ep USING(sid) WHERE t BETWEEN 0 AND stop_min GROUP BY 1,2
)
SELECT sid,t,
 CASE WHEN rass_scale AND low_score=high_score THEN low_score
      WHEN direct_low=direct_high THEN direct_low END AS score,
 coalesce(rass_scale AND (low_score!=high_score OR low_score!=direct_low),false) OR
       coalesce(direct_low!=direct_high,false) AS rass_conflict,
 coalesce(cam_scale,false) AS cam,
 coalesce(cam_scale AND pos AND neg,false) AS cam_conflict,
 coalesce(cam_scale AND pos AND NOT neg,false) AS yes_cam,
 coalesce(cam_scale AND neg AND NOT pos,false) AS no_cam,
 coalesce(cam_scale AND na,false) AS unable,
 coalesce(named,false) AS named
FROM f;

DROP TABLE chart;

-- Eligibility is determined among all adult stays before assessing transitions.
CREATE TEMP TABLE sites AS
SELECT h FROM mapped JOIN ep USING(sid)
WHERE yes_cam OR no_cam GROUP BY h HAVING count(DISTINCT sid)>=50;

CREATE TEMP TABLE first_rise AS
WITH x AS (
 SELECT sid,t,score,lag(t) OVER w AS prev,lag(score) OVER w AS last_score
 FROM mapped WHERE score BETWEEN -5 AND 4
 WINDOW w AS (PARTITION BY sid ORDER BY t)
), y AS (
 SELECT sid,t AS t0,score
 FROM x WHERE score>=-3 AND last_score<=-4 AND t-prev<=360
 QUALIFY row_number() OVER(PARTITION BY sid ORDER BY t)=1
)
SELECT y.*,h,stop_min,final_status,stop_min-t0 AS followup,
 CASE WHEN score=-3 THEN 'minus3' ELSE 'higher' END AS depth
FROM y JOIN ep USING(sid) JOIN sites USING(h);

-- Restrict hospitals, not stays, to those with at least one complete transition.
CREATE TEMP TABLE active_sites AS
SELECT DISTINCT h FROM first_rise WHERE followup>=720;

|'''[1:-1]

FILES['analysis/core/eicu/endpoints.sql'] = r'''|-- The index-minute split and the competing-event times are common to both endpoints.
CREATE TEMP TABLE observed AS
SELECT a.*,
       bool_or(t=t0 AND yes_cam) AS at_yes,
       bool_or(t=t0 AND no_cam) AS at_no,
       bool_or(t=t0 AND unable) AS at_na,
       bool_or(t=t0 AND named) AS at_named,
       bool_or(named) AS any_named,
       bool_or(cam_conflict) AS any_conflict,
       bool_or((yes_cam OR no_cam) AND unable) AS valid_and_na,
       bool_or(rass_conflict) AS any_rass_conflict,
       min(t-t0) FILTER (t>t0 AND yes_cam) AS a_pos,
       min(t-t0) FILTER (t>t0 AND no_cam) AS a_neg,
       min(t-t0) FILTER (t>t0 AND yes_cam AND b.score BETWEEN -2 AND 4) AS b_pos,
       min(t-t0) FILTER (t>t0 AND no_cam AND b.score BETWEEN -2 AND 4) AS b_neg,
       min(t-t0) FILTER (t>t0 AND unable) AS na_time,
       min(t-t0) FILTER (t>t0 AND b.score BETWEEN -5 AND -4) AS deep_time
FROM first_rise a JOIN active_sites USING(h) JOIN mapped b USING(sid)
WHERE b.t BETWEEN a.t0 AND a.t0+720
GROUP BY ALL;

CREATE TEMP TABLE paths AS
WITH times AS (
 SELECT *,
        CASE WHEN at_yes THEN 'yes' WHEN at_no THEN 'no'
             WHEN at_na THEN 'na' ELSE 'absent' END AS origin,
        least(a_pos,a_neg) AS valid_a,
        least(b_pos,b_neg) AS valid_b,
        CASE WHEN final_status='Expired' AND followup<=720 THEN followup END AS death_time,
        CASE WHEN final_status IS DISTINCT FROM 'Expired' AND followup<720 THEN followup END AS exit_time
 FROM observed
), first_times AS (
 SELECT *,
        least(death_time,exit_time,deep_time,valid_a) AS minute_a,
        least(death_time,exit_time,deep_time,valid_b) AS minute_b
 FROM times
)
SELECT *,
       origin IN ('na','absent') AND followup>0 AS landmark,
       CASE WHEN death_time=minute_a THEN 'death'
            WHEN exit_time=minute_a THEN 'transfer'
            WHEN deep_time=minute_a THEN 'deeper'
            WHEN a_pos=minute_a THEN 'positive'
            WHEN a_neg=minute_a THEN 'negative'
            WHEN at_na OR na_time IS NOT NULL THEN 'uta_only'
            ELSE 'unmapped' END AS outcome_a,
       CASE WHEN death_time=minute_b THEN 'death'
            WHEN exit_time=minute_b THEN 'transfer'
            WHEN deep_time=minute_b THEN 'deeper'
            WHEN b_pos=minute_b THEN 'positive'
            WHEN b_neg=minute_b THEN 'negative'
            WHEN valid_a IS NOT NULL THEN 'unqualified'
            WHEN at_na OR na_time IS NOT NULL THEN 'uta_only'
            ELSE 'unmapped' END AS outcome_b
FROM first_times;
|'''[1:-1]

FILES['analysis/core/eicu/recompute.py'] = r'''|"""Summarize two post-transition CAM-ICU definitions in eICU-CRD 2.0."""
import argparse
import hashlib
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent
MASK = "suppressed"


def verify_inputs(directory):
    """Compare the two compressed sources to the local distribution manifest."""
    manifest = (directory / "SHA256SUMS.txt").read_text(encoding="utf-8-sig")
    required = ("patient.csv.gz", "nurseCharting.csv.gz")
    for file in required:
        digest = hashlib.sha256()
        with (directory / file).open("rb") as source:
            for block in iter(lambda: source.read(1048576), b""):
                digest.update(block)
        if [digest.hexdigest(), file] not in [line.split() for line in manifest.splitlines()]:
            raise ValueError("Input checksum mismatch for " + file)
    print("Verified both eICU source checksums")


def connect(memory="1.5GB", threads=3):
    import duckdb
    db = duckdb.connect(":memory:", config={
        "threads": threads, "memory_limit": memory, "temp_directory": "",
        "preserve_insertion_order": False})
    db.execute("SET enable_progress_bar=false")
    return db


def load(db, directory):
    for table in ("patient", "nurseCharting"):
        src = directory / (table + ".csv.gz")
        if not src.is_file():
            raise FileNotFoundError("Missing " + src.name)
        path = src.resolve().as_posix().replace("'", "''")
        db.execute(f"""CREATE VIEW e_{table} AS
            SELECT * FROM read_csv('{path}', all_varchar=true, header=true, sample_size=1000)""")


def prepare(db):
    for name in ("cohort.sql", "endpoints.sql"):
        db.execute((HERE / name).read_text(encoding="utf-8-sig"))


def rows(db, statement):
    cur = db.execute(statement)
    cols = [col[0] for col in cur.description]
    if len(cols) != len(set(cols)):
        raise ValueError("Duplicate column names")
    return [dict(zip(cols, values)) for values in cur.fetchall()]


def suppress(row):
    return {k: MASK if type(v) is int and 0 < v < 11 else v for k, v in row.items()}


def summarize(db):
    out = {}
    selection = rows(db, """
    WITH valid AS (
        SELECT DISTINCT h, sid FROM ep JOIN mapped USING(sid) WHERE yes_cam OR no_cam
    )
    SELECT (SELECT count(DISTINCT h) FROM ep) AS adult_sites,
           (SELECT count(*) FROM ep) AS adult_stays,
           (SELECT count(DISTINCT h) FROM valid) AS mapped_sites,
           (SELECT count(*) FROM valid) AS mapped_stays,
           (SELECT count(*) FROM sites) AS threshold_sites,
           (SELECT count(*) FROM valid JOIN sites USING(h)) AS threshold_mapped_stays,
           (SELECT count(*) FROM active_sites) AS contributing,
           (SELECT count(*) FROM paths WHERE followup>=720) AS complete,
           (SELECT count(*) FROM paths) AS transitions,
           (SELECT count(*) FROM paths WHERE landmark) AS at_risk
    """)[0]
    out["selection"] = suppress(selection)
    by_depth = "(SELECT *, unnest(['all', depth]) AS stratum FROM paths)"
    origin = rows(db, f"""
    SELECT stratum, count(*) AS n, count(DISTINCT h) AS sites,
           countif(origin IN ('yes','no')) AS valid,
           countif(origin='yes') AS positive, countif(origin='no') AS negative,
           countif(origin='na') AS uta, countif(origin='absent') AS unmapped,
           countif(followup=0 AND origin IN ('na','absent')) AS end_at_zero,
           countif(landmark) AS landmark
    FROM {by_depth} GROUP BY 1 ORDER BY 1""")
    out["origin"] = [suppress(r) for r in origin]
    for endpoint in ("A", "B"):
        col = "outcome_" + endpoint.lower()
        result = rows(db, f"""
        SELECT stratum, count(*) AS n, count(DISTINCT h) AS sites,
               countif({col} IN ('positive','negative')) AS valid,
               countif({col}='positive') AS positive,
               countif({col}='negative') AS negative,
               countif({col}='deeper') AS deeper,
               countif({col}='death') AS death,
               countif({col}='transfer') AS transfer,
               countif({col}='uta_only') AS uta_only,
               countif({col}='unmapped') AS unmapped,
               countif({col}='unqualified') AS unqualified
        FROM {by_depth} WHERE landmark GROUP BY 1 ORDER BY 1""")
        out[endpoint] = [suppress(r) for r in result]
    qc = rows(db, """
    SELECT countif(any_conflict) AS discordant_cam,
           countif(valid_and_na) AS concurrent_uta,
           countif(any_rass_conflict) AS discordant_rass,
           countif(final_status IS NULL AND followup<720) AS uncertain_exit,
           countif(origin='absent' AND at_named) AS zero_unmapped_named,
           countif(landmark AND valid_a=deep_time) AS a_deep_tie,
           countif(landmark AND valid_b=deep_time) AS b_deep_tie,
           countif(landmark AND outcome_a='unmapped' AND any_named) AS unmapped_named,
           countif(landmark AND outcome_b IN ('positive','negative')
                   AND valid_b>valid_a) AS qualified_later,
           countif(landmark AND outcome_b IN ('positive','negative')
                   AND outcome_a NOT IN ('positive','negative')) AS inconsistent_valid,
           countif(landmark AND outcome_a IN ('uta_only','unmapped')
                   AND outcome_a<>outcome_b) AS inconsistent_missing
    FROM paths""")[0]
    out["quality"] = suppress(qc)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", required=True, type=Path,
                    help="Licensed eICU-CRD 2.0 directory")
    ap.add_argument("--output", required=True, type=Path,
                    help="New aggregate JSON destination")
    ap.add_argument("--memory", default="1.5GB")
    ap.add_argument("--threads", type=int, default=3)
    ap.add_argument("--verify-inputs", action="store_true",
                    help="Check the two source files against the local SHA256SUMS.txt")
    args = ap.parse_args()
    if args.output.exists():
        raise FileExistsError("Use a new output path")
    started = time.monotonic()
    if args.verify_inputs:
        verify_inputs(args.data)
    db = connect(args.memory, args.threads)
    try:
        load(db, args.data)
        prepare(db)
        results = summarize(db)
    finally:
        db.close()
    with args.output.open("x", encoding="utf8", newline="\n") as f:
        json.dump(results, f, indent=2, sort_keys=True)
        f.write("\n")
    print(f"Aggregate tables saved in {time.monotonic()-started:.1f} seconds")


if __name__ == "__main__":
    main()
|'''[1:-1]

FILES['analysis/core/eicu/synthetic_test.py'] = r'''|"""Synthetic first-event tests. Use --sql for the full DuckDB mapping test."""
import argparse


# follow-up, unit death, same-minute records (offset, RASS, CAM), expected A and B
CASES = [
    (900, False, [(0, -3, "Yes"), (1, 0, "No")], "excluded", "excluded"),
    (900, False, [(0, 0, "No")], "excluded", "excluded"),
    (900, False, [(0, -3, "N/A")], "uta_only", "uta_only"),
    (900, False, [(0, -3, None)], "unmapped", "unmapped"),
    (900, False, [(5, -3, "Yes"), (10, -2, "No")], "positive", "negative"),
    (900, False, [(60, None, "No")], "negative", "unqualified"),
    (900, False, [(15, -3, "Yes"), (19, -4, None)], "positive", "deeper"),
    (900, False, [(1, -5, "Yes"), (2, -2, "Yes")], "deeper", "deeper"),
    (13, True, [(13, -4, "Yes")], "death", "death"),
    (13, False, [(13, -4, "No")], "transfer", "transfer"),
    (720, True, [(720, -2, "No")], "death", "death"),
    (720, False, [(720, 4, "Yes")], "positive", "positive"),
    (721, False, [(721, -2, "Yes")], "unmapped", "unmapped"),
    (0, False, [(0, -2, "N/A")], "excluded", "excluded"),
    (137, False, [(1, -3, "No"), (137, -2, "Yes")], "negative", "transfer"),
    (888, True, [(1, None, "N/A"), (2, -2, "No")], "negative", "negative"),
    (720, False, [(7, -3, "Yes"), (50, -1, "N/A")], "positive", "unqualified"),
    (888, True, [(2, None, "N/A"), (222, -4, None)], "deeper", "deeper"),
]


def require(test, reason):
    if not test:
        raise ValueError(reason)


def reference(stop, death, records, strict):
    if stop <= 0 or any(t == 0 and value in ("Yes", "No") for t, _, value in records):
        return "excluded"
    unqualified = False
    na = False
    calendar = {minute: (score, result) for minute, score, result in records}
    for t in range(min(stop, 720) + 1):
        if t == stop and (death or stop < 720):
            return "death" if death else "transfer"
        score, result = calendar.get(t, (None, None))
        if t and score in (-5, -4):
            return "deeper"
        if t and result in ("Yes", "No"):
            if not strict or (score is not None and -2 <= score <= 4):
                return "positive" if result == "Yes" else "negative"
            unqualified = True
        na |= result == "N/A"
    if unqualified:
        return "unqualified"
    return "uta_only" if na else "unmapped"


def test_reference():
    for number, (stop, death, records, a, b) in enumerate(CASES):
        pair = tuple(reference(stop, death, records, strict) for strict in (False, True))
        require(pair == (a, b), f"Synthetic reference case {number}")
    print(f"PASS  {len(CASES)} synthetic reference cases")


def test_sql():
    from recompute import connect, prepare, summarize, suppress
    db = connect(threads=1)
    db.execute("""CREATE TABLE e_patient(patientunitstayid INTEGER, hospitalid INTEGER,
                unitdischargeoffset INTEGER, unitdischargestatus VARCHAR, age VARCHAR);
                CREATE TABLE e_nurseCharting(patientunitstayid INTEGER, nursingchartoffset INTEGER,
                nursingchartcelltypevallabel VARCHAR, nursingchartcelltypevalname VARCHAR,
                nursingchartvalue VARCHAR)""")
    stays = []
    chart = []

    def add(sid, t, score, value):
        if score is not None:
            if sid % 2:
                chart.append((sid, t, "RASS", "Value", str(score)))
            else:
                chart.extend([(sid, t, "Sedation", "Sedation Scale", "RASS"),
                              (sid, t, "Sedation", "Sedation Score", str(score))])
        if value is not None:
            chart.extend([(sid, t, "Delirium", "Delirium Scale", "CAM-ICU"),
                          (sid, t, "Delirium", "Delirium Score", value)])

    for sid, (stop, death, records, a, b) in enumerate(CASES):
        stays.append((sid, 1, 400 + stop, "Expired" if death else "Alive", "> 89"))
        add(sid, 40, -4, None)
        if not any(t == 0 for t, _, _ in records):
            add(sid, 400, -2, None)
        for t, score, value in records:
            add(sid, 400 + t, score, value)
    for h, count in [(1, 50), (2, 49), (3, 50)]:
        for index in range(count):
            sid = 100*h + index
            stays.append((sid, h, 1000, "Alive", "18"))
            add(sid, 0, None, "No")
            add(sid, 10, None, "No")
            if h == 2 or (h == 3 and index == 0):
                add(sid, 0, -4, None)
                add(sid, 350, -3, None)
    for sid, age, initial in [(400, "17", 40), (401, "87", 39)]:
        stays.append((sid, 1, 2000, "Alive", age))
        add(sid, initial, -4, None)
        add(sid, 400, -3, None)
    # An unpaired score must not turn the 49-stay site into a qualifying site.
    stays.append((402, 2, 2000, "Alive", "22"))
    chart.append((402, 10, "Delirium", "Delirium Score", "Yes"))
    chart.append((402, 11, "Delirium", "Delirium Scale", "CAM-ICU"))
    db.executemany("INSERT INTO e_patient VALUES (?,?,?,?,?)", stays)
    db.executemany("INSERT INTO e_nurseCharting VALUES (?,?,?,?,?)", chart)
    prepare(db)
    require(db.execute("SELECT count(*) FROM sites").fetchone()[0] == 2, "Site threshold")
    require(db.execute("SELECT count(*) FROM active_sites").fetchone()[0] == 1, "Site frame")
    pairs = db.execute("""SELECT CASE WHEN landmark THEN outcome_a ELSE 'excluded' END,
                         CASE WHEN landmark THEN outcome_b ELSE 'excluded' END
                         FROM paths ORDER BY sid""").fetchall()
    require(pairs == [case[-2:] for case in CASES], "Synthetic SQL outcomes")
    require(summarize(db)["selection"]["transitions"] == len(CASES), "Synthetic stays")
    require(suppress({"a": 0, "b": 10, "c": 11}) == {"a": 0, "b": "suppressed", "c": 11},
            "Small-cell suppression")
    db.close()
    print("PASS  DuckDB cohort, paired fields, site thresholds, ties and endpoints")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sql", action="store_true")
    args = parser.parse_args()
    test_reference()
    if args.sql:
        test_sql()
|'''[1:-1]

FILES['analysis/core/main/census.py'] = r'''|"""Compute aggregate cohort, medication, check and follow-up evidence."""
import numpy as np
import pandas as pd
from fitting import data,write
from model import CAUSE,DRUGS,GROUPS,baseline,train,influence,cluster,set_depth,prob,ci

def hide(n):return '<11' if 0<n<11 else int(n)
def counts(*nums):return [hide(x) for x in nums]
def groups(d):
    return [('both',d),('minus3',d[d.score==-3]),('lighter',d[d.score>=-2])]
def quant(x):
    return [float(y) for y in np.quantile(x.dropna().values,[.25,.5,.75])] if x.notna().sum()>=11 else []
def summary(x):
    return [float(x.mean()),float(x.std()),*quant(x)]
def aj(g,en):
    when=g['h'+en].fillna(np.inf).values
    status=g['e'+en].values
    event=when<=12
    vals,idx=np.unique(when[event],return_inverse=True)
    table=np.column_stack([np.bincount(idx,weights=(status[event]==c).astype(int)) for c in CAUSE])
    num=len(g)
    before=num-np.r_[0,table.sum(1).cumsum()[:-1]]
    survival=np.cumprod(1-table.sum(1)/before)
    cif=np.cumsum(np.r_[1,survival[:-1]][:,None]*table/before[:,None],axis=0)
    values=np.round(cif*num).astype(int)
    if not np.allclose(values,table.cumsum(0)):raise ArithmeticError('AJ check')
    out=[]
    for hour in np.arange(13):
        j=np.searchsorted(vals,hour,'right')
        p,n,r,d,x=values[j-1] if j else np.zeros(5,dtype=int)
        out.append([int(hour),*counts(num,(when>=hour).sum(),p+n,p,n,r,d,x,(when>hour).sum())])
    return out

def medication(d):
    out={}
    for label,g in groups(d):
        rows=[]
        for k in [*DRUGS,'midaz','loraz','fent','hydro','morph','cis','vec','roc','anymed','extra']:
            on=g[k+'_on'].astype(bool);end=g[k+'_stop2'].astype(bool);push=g[k+'_noncont2'].astype(bool)
            both=g[k+'_inf2'].astype(bool)
            if not (both==(on|end)).all():raise ValueError('Inconsistent medication class')
            rows.append([k,*counts(len(g),on.sum(),(end&~on).sum(),end.sum(),both.sum(),push.sum(),(push&~both).sum(),(push|both).sum())])
        out[label]=rows
    return out

def follow(g,when,hbase):
    # ICU death wins ties. Exact administrative boundary without death is complete.
    hdeath=g.hd.fillna(1e6)
    discharge=g.he
    x=when.fillna(1e6)
    valid=(x<hdeath)&((x<discharge)|((x==discharge)&(x==48)))&(x<=48)
    hit=x[valid]
    ok=[int((hit<=end).sum()) for end in (12,24,36,48)]
    death=((hdeath<=discharge)&(hdeath<=48)&~valid).sum()
    exit=((discharge<hdeath)&(discharge<48)&~valid).sum()
    notyet=len(g)-death-exit-valid.sum()
    half=int(np.ceil(len(g)/2))
    return {'sizes':counts(len(g),*ok,death,exit,notyet),'among_observed':quant(hit),
            'delay':quant((x-hbase)[valid]),'cif50':float(hit.sort_values().iloc[half-1]) if len(hit)>=half else 'NR'}

def extension(d):
    results={}
    for origin in ['deep','blank']:
        for key,g in groups(d[d.ea==origin]):
            early=((g.h48<=12)&(g.h48<g.he)&(g.hd.isna()|(g.h48<g.hd)))
            post=g[(~early)&(g.he>12)&(g.hd.isna()|(g.hd>12))]
            still=g[(g.he>12)&(g.hd.isna()|(g.hd>12))]
            results[origin+'_'+key]={
                'initial':follow(g,g.h48,0),
                'after_return':follow(g,g.hpost,g.hdeep.fillna(0)),
                'post12_any':follow(g,g.hnext,12),
                'post12_inicu':follow(still,still.hnext,12),
                'post12_unresolved':follow(post,post.hnext,12),
                'B_all':follow(g,g.hb48,0),
                'ties_and_earlies':counts((g.h48==g.hdeep).sum(),early.sum(),len(g)-early.sum()-len(post),len(post))}
    return results

def conditional(d,v):
    # Standardize to the population of observed, eligible visits. No latent visit imputation.
    g=v.loc[v.observed&v.before_departure&(v.current_score>=-3)].merge(d,on='id',validate='many_to_one')
    x,labels=baseline(g)
    variables=[x]
    for a in [np.ceil(g.h/2).clip(1,6),g.num.clip(1,4)]:
        variables.append(pd.get_dummies(a,drop_first=True,dtype=float).values)
    y=np.column_stack([g.val==s for s in ('Positive','Negative','UTA')]).astype(float)
    res={}
    for tag in ('time','current'):
        if tag=='current':
            variables.append(pd.get_dummies(g.current_score.clip(-3,1),drop_first=True,dtype=float).values)
        z=np.column_stack(variables)
        b,h,r,diag=train(z,y)
        contrasts=np.array([[1,1,0],[1,0,0],[0,1,0],[0,0,1],[-1,-1,-1]])
        def pred(depth):
            zz=set_depth(z,labels,depth)
            p=prob(zz,b)[:,:3]
            pv=p@contrasts.T
            grad=np.vstack([(((row-pv[:,j:j+1])*p).T@zz).ravel()/len(z) for j,row in enumerate(contrasts)])
            pv[:,-1]+=1
            return pv,grad
        p1,g1=pred(1)
        p0,g0=pred(0)
        diff=p1-p0
        phi=influence(z,h,r,g1-g0,np.arange(len(g)),len(g))+(diff-diff.mean(0))/len(g)
        f=cluster(g,phi)
        res[tag]=dict(diagnostics=diag,estimates={k:[float(p1[:,j].mean()),float(p0[:,j].mean()),*ci(diff[:,j].mean(),f[j])] for j,k in enumerate(('valid','positive','negative','uta','blank'))})
    return res

def observation(d,v):
    out={'density':[],'condition':[],'weighted':[],'timebins':[]}
    for label,sub in groups(d):
        for win in ['risk','whole']:
            g=v[v.id.isin(sub.id)&v.before_departure]
            if win=='risk':g=g[g.observed]
            num=g.groupby('id').size().reindex(sub.id,fill_value=0)
            t=g.groupby('id').h.min()
            obs=sub.ha.fillna(12) if win=='risk' else sub[['he','hd']].min(axis=1).clip(upper=12)
            out['density'].append(dict(depth=label,window=win,sizes=counts(len(sub),len(g),len(t),*((num==k).sum() for k in range(5)),(num>=5).sum()),
              obs_hours=float(obs.sum()),per12=float(len(g)/obs.sum()*12),n_quant=quant(num),first=quant(t),
              median_cif=float(t.sort_values().iloc[int(np.ceil(len(sub)/2))-1]) if len(t)>=np.ceil(len(sub)/2) else 'NR'))
            good=g[g.before_departure&(g.current_score>=-3)]
            def row(w):
                return counts(w.id.nunique(),len(w),*(int((w.val==a).sum()) for a in ('Positive','Negative','UTA','blank')),
                       int(w.val.isin(['Positive','Negative']).sum()))
            for k,w in [('all',good),('current_minus3',good[good.current_score==-3]),('current_lighter',good[good.current_score>=-2]),
                      ('first_available',good[good.num==1]),('first_four',good[good.h<=4])]:
                out['condition'].append([label,win,k,*row(w)])
            for j in range(1,7):
                active=good[(good.h>2*(j-1))&(good.h<=j*2)]
                out['timebins'].append([label,win,j*2,*row(active)])
            equal=good.assign(ok=good.val.isin(['Positive','Negative'])).groupby('id').ok.mean()
            out['weighted'].append([label,win,len(equal),float(equal.mean())])
    out['adjusted']=conditional(d,v)
    return out

def run(db,out):
    df,d=data(db)
    base=db.execute('select * from cm where lo<=2022 order by id').df()
    visits=db.execute('select * from visits order by id,h').df()
    if not len(base) or db.execute("select count(*) from cam where nvalues<>1 or val not in ('Positive','Negative','UTA')").fetchone()[0]:raise ValueError('Conflict or cohort error')
    m={'flow':[],'baseline':{},'outcomes':{},'AJ':{},'reclass':{},'pairs':[], 'meds':medication(d),'drug_counts':[]}
    m['eligible']=list(db.execute("""select (select count(*) from stay),(select count(*) from recovery),
        count(*),countif(lo>2022), countif(lo>2022 and lm),countif(lo<=2022),countif(lo<=2022 and lm) from cm""").fetchone())
    m['eligible'][3:5]=counts(*m['eligible'][3:5])
    for k,g in groups(base):
        m['flow'].append([k,*counts(len(g),g.s.nunique(),(g.z=='Positive').sum(),(g.z=='Negative').sum(),(g.z=='UTA').sum(),(g.z=='blank').sum(),g.lm.sum())])
    for k,g in groups(d):
        counts1={'stays':len(g),'people':g.s.nunique(),'female':(g.gender=='F').sum(),'prev5':(g.prev_score==-5).sum(),
              'mv':g.mv_final.sum(),'uta0':(g.z=='UTA').sum(),'neuro':g.neuro.sum(),'aphasia':(g.aph24|g.aphdx).sum(),'nmb6':g.nmb6.sum(),
              'cvicu':g.unit.str.contains('CVICU').sum(),**{z:(g.band==z).sum() for z in sorted(d.band.unique())}}
        m['baseline'][k]={**{u:hide(v) for u,v in counts1.items()},**{u:summary(g[u]) for u in ('age','prev_gap','icu_hours')}}
        for endpoint in ['a','b']:
            ev=g['e'+endpoint]
            m['outcomes'][endpoint+'_'+k]=counts(len(g),ev.isin(CAUSE[:2]).sum(),*[(ev==u).sum() for u in (*CAUSE,'uta','blank','unqualified')])
            m['AJ'][endpoint+'_'+k]=aj(g,endpoint)
        for j in GROUPS:
            xx=g[g.group==j]
            m['drug_counts'].append([k,j,*counts(len(xx),*(xx['e'+en].isin(CAUSE[:2]).sum() for en in ['a','b']),
              (xx.ea=='positive').sum(),(xx.ea=='deep').sum(),(xx.eb=='positive').sum(),(xx.eb=='deep').sum())])
        a=g[g.ea.isin(CAUSE[:2])]
        m['pairs'].append([k,*counts(len(a),a.r_at_a.notna().sum(),(a.entry_a==a.entry_r).sum(),
                   (a.r_at_a==-3).sum(),(a.r_at_a>=-2).sum(),(a.r_at_a.isna()).sum(),
                   ((a.r_at_a==-3)&(a.ea=='positive')).sum(),((a.r_at_a>=-2)&(a.ea=='positive')).sum(),
                   ((a.r_at_a.isna())&(a.ea=='positive')).sum())])
        m['reclass'][k]=[]
        for j,w in [('any',a),('positive',a[a.ea=='positive']),('negative',a[a.ea=='negative']),('minus3',a[a.r_at_a==-3])]:
            same=(w.r_at_a>=-2)
            later=(~same)&w.eb.isin(CAUSE[:2])
            m['reclass'][k].append([j,*counts(len(w),same.sum(),later.sum(),(later&(w.eb=='positive')).sum(),
                 (later&(w.eb=='negative')).sum(),(w.eb=='deep').sum(),w.eb.isin(['death','exit']).sum(),
                 (w.eb=='unqualified').sum())])
    write(out,'cohort',m)
    write(out,'extended',extension(d))
    write(out,'visits',observation(d,visits))
    print('Denominators, visits and follow-up complete.')

|'''[1:-1]

FILES['analysis/core/main/derive.sql'] = r'''|CREATE OR REPLACE TEMP TABLE cam AS
SELECT a.id,c.t, min(c.entered) AS entry, min(c.v) AS val, count(distinct c.v) as nvalues,
       r.score AS rnow,r.sr
FROM recovery a JOIN ce c ON c.id=a.id AND c.i=228332
AND c.t BETWEEN a.t0 AND least(a.exit_icu,a.t0+interval 48 hour)
LEFT JOIN rass r ON r.id=c.id AND r.t=c.t
WHERE a.lo>=2014
GROUP BY 1,2,6,7;

CREATE OR REPLACE TEMP TABLE measures AS
WITH f AS (
SELECT a.id,bool_or(c.i=226732 AND c.t>=a.t0-interval 6 hour AND trim(c.v)='Endotracheal tube') AS tube6,
bool_or(c.i IN (223902,228414) AND regexp_matches(lower(c.v),'aphasi|dysphasi')) AS speech
FROM recovery a JOIN ce c ON c.id=a.id AND c.t BETWEEN greatest(a.admit,a.t0-interval 24 hour) AND a.t0
WHERE a.lo>=2014 GROUP BY 1),
v AS (SELECT DISTINCT a.id FROM recovery a JOIN vent v ON a.id=v.id AND a.t0>=v.start_mv AND a.t0<v.stop_mv),
n AS (SELECT DISTINCT a.id FROM recovery a JOIN nmb v ON a.id=v.id AND a.t0 BETWEEN v.drug_start AND v.drug_end +interval 6 hour),
r AS (SELECT a.id,min(s.t) filter(where s.score<=-4 and s.t<=a.t0+interval 12 hour) AS deeper,
       count(s.t) filter(where s.t<=a.t0+interval 12 hour) AS r12
FROM recovery a LEFT JOIN rass s ON a.id=s.id AND s.t>a.t0 AND s.t<=least(a.exit_icu,a.t0+interval 12 hour)
WHERE a.lo>=2014 GROUP BY 1),
c AS (SELECT a.id, max(val) filter(where c.t=a.t0) as zero_status,
min(c.t) filter(where c.t>a.t0 and val IN ('Positive','Negative')) as first48,
min(c.t) filter(where c.t>a.t0+interval 12 hour and val IN ('Positive','Negative')) as after12,
min(c.t) filter(where c.t>a.t0 and c.t<=a.t0+interval 12 hour and val IN ('Positive','Negative') and c.rnow>=-2) as bvalid,
min(c.t) filter(where c.t<=a.t0+interval 12 hour and val='UTA') as uta
FROM recovery a LEFT JOIN cam c ON c.id=a.id WHERE a.lo>=2014 GROUP BY 1)
SELECT a.*,r.deeper,r.r12,c.first48,c.after12,c.bvalid,c.uta,coalesce(c.zero_status,'blank') as z,
case when first48<=t0+interval 12 hour then first48 end as avalid,
v.id is not null OR coalesce(f.tube6,false) as mv_final,
n.id is not null as nmb6,coalesce(f.speech,false) as aph24,
contains(lower(unit),'neuro') AS neuro,
epoch(t0-prev_t)/3600 as prev_gap,epoch(t0-admit)/3600 as icu_hours,
case when died between t0 and least(exit_icu,t0+interval 48 hour) then died end as died48
FROM recovery a join r using(id) join c using(id)
LEFT JOIN v using(id) LEFT JOIN n using(id) LEFT JOIN f using(id) WHERE a.lo>=2014;

CREATE OR REPLACE TEMP TABLE cm AS
WITH g AS (SELECT *,least(avalid,death,early,deeper) as atime,least(bvalid,death,early,deeper) as btime
FROM measures)
SELECT g.*,
  coalesce(z not in ('Negative','Positive') and coalesce(atime>t0,true),false) as lm,
  case when atime=death then 'death' when atime=early then 'exit' when atime=deeper then 'deep'
       when atime=avalid then lower(x.val) when uta is not null then 'uta' else 'blank' end as ea,
  case when btime=death then 'death' when btime=early then 'exit' when btime=deeper then 'deep'
       when btime=bvalid then lower(y.val) when avalid is not null then 'unqualified' when uta is not null then 'uta' else 'blank' end as eb,
  x.rnow as r_at_a,x.entry as entry_a,x.sr as entry_r,y.rnow as r_at_b,
  epoch(atime-t0)/3600 as ha,epoch(btime-t0)/3600 as hb,
  epoch(first48-t0)/3600 as h48,epoch(after12-t0)/3600 as hnext,
  epoch(died48-t0)/3600 as hd,epoch(exit_icu-t0)/3600 as he,
  epoch(deeper-t0)/3600 as hdeep
FROM g LEFT JOIN cam x ON x.id=g.id and x.t=g.avalid LEFT JOIN cam y ON y.id=g.id and y.t=g.bvalid;

CREATE OR REPLACE TEMP TABLE visits AS
SELECT c.id,epoch(r.t-c.t0)/3600 as h,r.score as current_score,
coalesce(x.val,'blank') as val,
r.t<=coalesce(c.atime,c.t0+interval 12 hour) as observed,
(r.t<least(c.early,c.death) OR least(c.early,c.death) is null) as before_departure,
(r.sr=x.entry) as samestore,
row_number() over(partition by c.id order by r.t) as num
FROM cm c JOIN rass r ON c.id=r.id and r.t>c.t0 and r.t<=least(c.exit_icu,c.t0+interval 12 hour)
LEFT JOIN cam x ON x.id=r.id and x.t=r.t
WHERE c.lo<=2022 AND c.lm;

|'''[1:-1]

FILES['analysis/core/main/fitting.py'] = r'''|"""Prespecified primary and sensitivity fits. Save aggregate estimates only."""
from model import fit,pair,group
import json,time
from pathlib import Path
def write(out,name,x):
    (Path(out)/(name+'.json')).write_text(json.dumps(x,indent=1,allow_nan=False),encoding='utf8')
def data(db):
    df=db.execute('select * from landmarks order by id').df()
    df['group']=group(df)
    d=df[df.lo<=2022].reset_index(drop=True)
    if not 0 < d.s.nunique() <= len(d) <= len(df):raise ValueError('Population audit failed')
    return df,d
def run(db,out):
    df,d=data(db)
    results={}
    a,fa=fit(d,split=True)
    b,fb=fit(d,'b')
    prev,fprev=fit(df,drugs='base',split=True)
    priorB,fpb=fit(df,'b',drugs='base')
    results.update(A=a,B=b,paired=pair(a,b,fa,fb),legacy=prev,legacyB=priorB,
                   legacy_pair=pair(prev,priorB,fprev,fpb))
    write(out,'models',results)
    print('primary done',flush=True)
    for name,cohort,spec in [
        ('base',d,dict(drugs='base')),
        ('retained',df,{}),
        ('A1',d,dict(step=1)),('A4',d,dict(step=4)),
        ('B1',d,dict(endpoint='b',step=1)),('B4',d,dict(endpoint='b',step=4)),
        ('eraA',d,dict(interaction='era')),('eraB',d,dict(endpoint='b',interaction='era')),
        ('eraWeak',d,dict(interaction='era',ridge=.1)),
        ('drugA',d,dict(interaction='drug')),('drugB',d,dict(endpoint='b',interaction='drug')),
        ('infusion',d,dict(drugs='binary')),('no_push',d,dict(drugs='continuous')),
        ('stronger',d,dict(ridge=2)),('weaker',d,dict(ridge=.1)),
        ('no_uta',d.loc[d.z=='blank'],{}),('first',d.sort_values(['s','admit']).drop_duplicates('s'),{}),
        ('no_flags',d.loc[~(d.neuro|d.aphdx|d.aph24|d.nmb6)],{}),
        ('no_bolus_flag',d.assign(**{k+'_on':d[k+'_pure_on'] for k in ('prop','dex','benzo','opioid','nmba')}),{}),
        ('interrupted',d.assign(**{k+'_stop2':d[k+'_pause_stop2'] for k in ('prop','dex','benzo','opioid','nmba')}),{})
    ]:
        start=time.time()
        results[name]=fit(cohort,**spec)[0]
        write(out,'models',results)
        print(name,'seconds',round(time.time()-start,2),flush=True)

|'''[1:-1]

FILES['analysis/core/main/followup.sql'] = r'''|CREATE OR REPLACE TEMP TABLE landmarks AS
WITH extra AS (
SELECT a.id,
 min(c.t) filter(where c.t>coalesce(a.deeper,a.t0) and c.val in ('Positive','Negative')) as after_deep,
 min(c.t) filter(where c.t>a.t0 and c.val in ('Positive','Negative') and c.rnow>=-2) as b48,
 min(c.t) filter(where c.t>a.t0+interval 12 hour and c.val in ('Positive','Negative') and c.rnow>=-2) as bnext
FROM cm a LEFT JOIN cam c USING(id) WHERE a.lm group by 1)
SELECT a.*,m.* exclude(id),epoch(after_deep-a.t0)/3600 as hpost,epoch(b48-a.t0)/3600 as hb48,epoch(bnext-a.t0)/3600 as hbnext
FROM cm a JOIN extra USING(id) JOIN meds m USING(id) WHERE a.lm;
|'''[1:-1]

FILES['analysis/core/main/model.py'] = r'''|"""Discrete competing hazards, marginal standardization and patient influence functions."""
import numpy as np
import pandas as pd
from scipy.special import softmax,logsumexp
from scipy.stats import chi2
from scipy.linalg import solve
CAUSE=('positive','negative','deep','death','exit')
GROUPS=('prop','dex','benzo','combo','none')
DRUGS=('prop','dex','benzo','opioid','nmba')

def group(d):
    a=d[[k+'_inf2' for k in DRUGS[:3]]].to_numpy()
    return np.select([a.sum(1)>1,a[:,0]>0,a[:,1]>0,a[:,2]>0],['combo','prop','dex','benzo'],default='none')

def baseline(d,drugs='full',interaction=''):
    x={'intercept':np.ones(len(d)),'minus3':(d.score==-3).to_numpy()*1.,'age10':(d.age-65)/10,
       'female':(d.gender=='F')*1.,'prev5':(d.prev_score==-5)*1.,'spacing':(d.prev_gap-2)/2,
       'log_stay':np.log1p(d.icu_hours)-3,'mv':d.mv_final*1.,'block6':d.nmb6*1.}
    units=d.unit.str.extract(r'\(([^)]+)\)',expand=False).fillna('other').where(~d.neuro,'neuro')
    units=units.where(units.map(units.value_counts())>=100,'other')
    for k,s in [('unit',units),('era',d.band)]:
        for v in sorted(s.unique())[1:]:
            x[k+'_'+v]=(s==v)*1.
    if drugs!='base':
        for k in DRUGS:
            if drugs=='binary': x[k+'_recent']=d[k+'_inf2']
            else:
                x[k+'_on']=d[k+'_on']
                x[k+'_stopped_only']=(d[k+'_stop2']>0)&(d[k+'_on']==0)
                if drugs=='full':x[k+'_other']=d[k+'_noncont2']
    if interaction=='era':
        for el in [z for z in x if z.startswith('era_')]:
            for u in [z for z in x if z.startswith('unit_')]:
                x[u+'*'+el]=x[u]*x[el]
            x['depth:'+el]=x[el]*x['minus3']
    elif interaction=='drug':
        for k in GROUPS[:-1]:
            x['group_'+k]=(d.group==k)*1.
            x['depth:group_'+k]=x['group_'+k]*x['minus3']
    cols=[k for k,v in x.items() if k=='intercept' or np.ptp(np.asarray(v,dtype=float))>0]
    return np.column_stack([x[k] for k in cols]).astype(float),cols

def set_depth(x,names,depth):
    z=x.copy()
    z[:,1]=depth
    for j,k in enumerate(names):
        if k.startswith('depth:'):z[:,j]=depth*z[:,names.index(k[6:])]
    return z

def interval(x,k,nk):
    time=np.eye(nk)[np.broadcast_to(k,len(x)),1:]
    return np.column_stack([x,time,time*x[:,1:2]])

def prob(a,b):
    return softmax(np.column_stack([a@b.T,np.zeros(len(a))]),axis=1)

def train(a,y,ridge=.5):
    # The unpenalized intercept matches the overall event count for each cause.
    w=np.full((y.shape[1],a.shape[1]),float(ridge));w[:,0]=0.
    b=np.zeros_like(w)
    counts=y.sum(0)
    if min(counts)<1 or sum(counts)>=len(y):raise ValueError('Insufficient observed outcomes')
    b[:,0]=np.log(counts/(len(y)-counts.sum()))
    def loss(b):
        z=a@b.T
        return logsumexp(np.column_stack([z,np.zeros(len(z))]),axis=1).sum()-(z*y).sum()+.5*(w*b*b).sum()
    def hess(p):
        h=np.empty((b.size,b.size));k=a.shape[1]
        for i in range(len(b)):
            for j in range(i+1):
                block=a.T@(a*(p[:,j]*((i==j)-p[:,i]))[:,None])
                h[i*k:i*k+k,j*k:j*k+k]=block
                if i!=j:h[j*k:j*k+k,i*k:i*k+k]=block.T
        h.flat[::b.size+1]+=w.ravel()
        return h
    for it in range(45):
        p=prob(a,b)[:,:-1]
        u=(p-y).T@a+w*b
        score=float(abs(u).max())
        h=hess(p)
        if score<1e-5:break
        delta=solve(h,u.ravel(),assume_a='pos').reshape(b.shape)
        alpha=1.
        old=loss(b)
        while alpha>1e-7 and loss(b-alpha*delta)>old-1e-4*alpha*(delta*u).sum()+1e-9:alpha/=2
        b-=alpha*delta
    else:raise RuntimeError('No convergence')
    return b,h,y-p,dict(steps=it+1,score=score,terms=int(a.shape[1]),ridge=ridge,observations=len(a))

def influence(a,h,res,grad,obs,n):
    v=solve(h,grad.T,assume_a='pos').T
    z=[]
    for g in v:
        row=((a@g.reshape(res.shape[1],-1).T)*res).sum(1)
        z.append(np.bincount(obs,weights=row,minlength=n))
    return np.array(z).T

def cluster(d,phi):
    ids=np.unique(d.s.to_numpy(),return_inverse=True)[1]
    return np.array([np.bincount(ids,weights=r) for r in phi.T])

def ci(est,phi):
    se=float(np.linalg.norm(phi))
    return [float(x) for x in (est,se,est-1.95996398454*se,est+1.95996398454*se)]

def wald(beta,phi):
    cov=phi@phi.T
    df=int(np.linalg.matrix_rank(cov))
    w=float(beta@np.linalg.pinv(cov)@beta)
    return [w,df,float(chi2.sf(w,df))]

def pred(x,b,kmax,split=None,until=None):
    # Evaluate both cumulative risks and gradients by a backward recurrence.
    n=len(x)
    survival=np.ones(n)
    hist=[]
    for k in range(kmax if until is None else until):
        a=interval(x,k,kmax)
        p=prob(a,b)
        q=prob(a,split)[:,0] if split is not None else None
        hist.append((a,p,survival.copy(),q))
        survival*=p[:,-1]
    nj=6+int(split is not None)
    w=np.vstack([[1,1,0,0,0],np.eye(5)])
    risks=np.zeros((n,nj))
    deriv=np.zeros((nj,b.size))
    der2=np.zeros((nj,b.shape[1]))
    for a,p,s,q in reversed(hist):
        risks[:,:6]=p[:,:5]@w.T+p[:,5:6]*risks[:,:6]
        if q is not None:
            risks[:,6]=p[:,0]*q+p[:,5]*risks[:,6]
            der2[6]+=(s*p[:,0]*q*(1-q))@a/n
        for j in range(nj):
            direct=w[j] if j<6 else q[:,None]*w[1]
            local=(direct-risks[:,j:j+1])*p[:,:5]*s[:,None]
            deriv[j]+=(local.T@a).ravel()/n
    return risks,deriv,der2

def fit(d,endpoint='a',step=2,drugs='full',interaction='',split=False,ridge=.5,through=None):
    d=d.reset_index(drop=True)
    n=len(d)
    x,names=baseline(d,drugs,interaction)
    nk=12//step
    if through is not None and (not 0<through<=12 or through%step):
        raise ValueError('Requested time is not a positive interval boundary.')
    until=None if through is None else through//step
    times=d['h'+endpoint].fillna(12).to_numpy()
    obs,k=np.where(times[:,None]>np.arange(0,12,step))
    a=interval(x[obs],k,nk)
    events=d['e'+endpoint]
    ok=times[obs]<=(k+1)*step
    y=np.column_stack([(events.to_numpy()[obs]==c)&ok for c in CAUSE]).astype(float)
    if int(y.sum())!=events.isin(CAUSE).sum():raise ValueError('Mismatch in discrete events')
    b,h,res,diagnostic=train(a,y,ridge)
    sb=None
    if split:
        ip=y[:,0]==1
        level=(d.r_at_a.to_numpy()[obs[ip]]==-3).astype(float)[:,None]
        sb,sh,sres,sd=train(a[ip],level,ridge)
        diagnostic['split']=sd
    labels=['valid',*CAUSE]+(['positive_at_minus3'] if split else [])
    def estimate(idx):
        sub=x[idx]
        p1,g1,l1=pred(set_depth(sub,names,1),b,nk,sb,until)
        p0,g0,l0=pred(set_depth(sub,names,0),b,nk,sb,until)
        dif=p1-p0
        phi=influence(a,h,res,g1-g0,obs,n)
        if sb is not None:phi+=influence(a[ip],sh,sres,l1-l0,obs[ip],n)
        phi[idx]+=(dif-dif.mean(0))/len(sub)
        f=cluster(d,phi)
        z={name:[float(p1[:,j].mean()),float(p0[:,j].mean()),*ci(dif[:,j].mean(),f[j])] for j,name in enumerate(labels)}
        if split:
            z['positive_other']=[z['positive'][i]-z['positive_at_minus3'][i] for i in range(2)]+ci((dif[:,1]-dif[:,6]).mean(),f[1]-f[6])
        return dict(n=len(sub),minus3=int(sub[:,1].sum()),estimates=z),f
    ans=dict(step=step,endpoint=endpoint,adjustment=drugs,interaction=interaction,baseline=names,diagnostics=diagnostic)
    ans['overall'],f=estimate(np.ones(n,dtype=bool))
    if interaction:
        by=d.band if interaction=='era' else d.group
        values=sorted(by.unique()) if interaction=='era' else GROUPS
        ans['strata']={};effects=[];ifsets=[]
        for value in values:
            rec,p=estimate((by==value).to_numpy())
            ans['strata'][value]=rec
            effects.append([rec['estimates'][z][2] for z in labels])
            ifsets.append(p)
        dif=np.array(effects)[1:]-np.array(effects)[:1]
        phis=np.array(ifsets)[1:]-np.array(ifsets)[:1]
        ans['rd_heterogeneity']={key:wald(dif[:,j],phis[:,j]) for j,key in enumerate(labels[:4])}
        slots=[i for i,name in enumerate(names) if name.startswith('depth:')]
        tests={}
        for j in range(3):
            z=np.eye(b.size)[np.array(slots)+j*b.shape[1]]
            tests[CAUSE[j]]=wald(b[j,slots],cluster(d,influence(a,h,res,z,obs,n)))
        ans['logit_interaction']=tests
    return ans,f

def pair(a,b,fa,fb):
    ra=a['overall']['estimates'];rb=b['overall']['estimates']
    out={}
    for name in ('valid','positive','negative','deep'):
        j=['valid',*CAUSE].index(name)
        out[name]=ci(ra[name][2]-rb[name][2],fa[j]-fb[j])
    den=ra['positive'][2]
    num=ra['positive_at_minus3'][2]
    out['component_ratio']=ci(num/den,(fa[6]-num/den*fa[1])/den)
    num=out['positive'][0]
    out['change_ratio']=ci(num/den,(fa[1]-fb[1]-num/den*fa[1])/den)
    return out

|'''[1:-1]

FILES['analysis/core/main/scan.py'] = r'''|"""In-memory source extraction for the lighter-sedation assessment audit."""
import argparse
from pathlib import Path
import time
HERE=Path(__file__).resolve().parent
def prepare(root,threads=3,memory='2GB'):
    import duckdb
    db=duckdb.connect(':memory:',config={'memory_limit':memory,'threads':threads,'preserve_insertion_order':False,'temp_directory':''})
    db.execute('SET enable_progress_bar=false')
    for part,tables in [('icu','chartevents icustays d_items procedureevents inputevents'),('hosp','patients admissions diagnoses_icd')]:
        for name in tables.split():
            path=(root /part/(name+'.csv.gz')).as_posix().replace("'","''")
            db.execute(f"""create view m_{name} as select * from read_csv('{path}', all_varchar=true,header=true,delim=',',quote='"',escape='"',sample_size=1000)""")
    for q in (HERE/'source.sql').read_text('utf8').split(';'):
        if q.strip():
            db.execute(q)
            print('Ready:',q.strip().splitlines()[0][:55],flush=True)
    return db

def main():
    import fitting,census
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',required=True,type=Path,help='MIMIC-IV 3.1 folder containing icu and hosp')
    ap.add_argument('--output',required=True,type=Path,help='New or empty local directory for aggregate results')
    ap.add_argument('--threads',default=4,type=int)
    ap.add_argument('--memory',default='2200MB')
    args=ap.parse_args()
    out=args.output
    out.mkdir(exist_ok=True,parents=True)
    if any(out.iterdir()):ap.error('Use an empty output directory.')
    med=HERE.parent/'med'/'medication.sql'

    with prepare(args.root,args.threads,args.memory) as db:
        for path in (HERE/'derive.sql',med,HERE/'followup.sql'):
            db.execute(path.read_text('utf-8-sig'))
            print('Completed',path.name,flush=True)
        census.run(db,out)
        fitting.run(db,out)
        import stress
        stress.run(db,out)

if __name__=='__main__':main()

|'''[1:-1]

FILES['analysis/core/main/source.sql'] = r'''|CREATE TEMP TABLE ce AS
SELECT stay_id::integer AS id, charttime::timestamp AS t, storetime::timestamp AS entered, itemid::integer AS i, value AS v,try_cast(valuenum as real) AS n
FROM m_chartevents WHERE itemid IN ('228096','228332','223902','228414','226732');

CREATE TEMP TABLE diag AS
SELECT hadm_id::int AS hadm, bool_or(icd_code='U071' and icd_version='10') as covid,
bool_or((icd_code='R4701' or regexp_matches(icd_code,'^I69[0-9]20')) AND icd_version='10' or icd_code='7843' AND icd_version='9') as aphdx
FROM m_diagnoses_icd WHERE icd_code IN ('U071','R4701','7843') OR regexp_matches(icd_code,'^I69[0-9]20') group by 1;

CREATE TEMP TABLE stay AS
SELECT stay_id::int id, k.subject_id::int s,k.intime::timestamp AS admit,k.outtime::timestamp AS exit_icu,
first_careunit AS unit, anchor_year_group AS era,
left(anchor_year_group,4)::int+year(k.intime::timestamp)-anchor_year::int AS lo,
anchor_age::int+year(k.intime::timestamp)-anchor_year::int AS age,gender, a.deathtime::timestamp AS died,
coalesce(covid,false) as covid, coalesce(aphdx,false) as aphdx
FROM m_icustays k JOIN m_patients p ON k.subject_id=p.subject_id JOIN m_admissions a ON a.hadm_id=k.hadm_id
LEFT JOIN diag ON diag.hadm=k.hadm_id::int
WHERE anchor_age::int+year(k.intime::timestamp)-anchor_year::int>=18 AND k.intime::timestamp<k.outtime::timestamp;

CREATE TEMP TABLE vent AS
SELECT stay_id::int id,starttime::timestamp AS start_mv,endtime::timestamp AS stop_mv
FROM m_procedureevents WHERE itemid='225792' AND statusdescription<>'Rewritten';

CREATE TEMP TABLE nmb AS
SELECT stay_id::int id,starttime::timestamp AS drug_start,endtime::timestamp AS drug_end
FROM m_inputevents WHERE itemid IN ('221555','222062','229233') AND statusdescription<>'Rewritten' and amount::double>0;

CREATE OR REPLACE TEMP TABLE rass AS
SELECT id,t,min(n) AS score,min(entered) as sr
FROM ce WHERE i=228096 AND n BETWEEN -5 AND 4 GROUP BY 1,2 HAVING min(n)=max(n);

CREATE OR REPLACE TEMP TABLE recovery AS
WITH z AS (
SELECT a.*,t AS t0,sr,score,lag(t) OVER w AS prev_t,lag(score) OVER w AS prev_score,
lead(t) OVER w AS next_t,lead(score) OVER w AS next_score
FROM rass r JOIN stay a USING(id) WHERE r.t BETWEEN a.admit AND a.exit_icu
WINDOW w AS (PARTITION BY id ORDER BY t))
SELECT *, exit_icu>=t0+interval 12 hour AS fullwin,
CASE WHEN lo>=2020 THEN '2020+' WHEN lo>=2017 THEN '2017-19' WHEN lo>=2014 THEN '2014-16' ELSE 'earlier' END AS band,
CASE WHEN next_t IS NULL OR next_t>t0+interval 4 hour THEN 'no_repeat'
WHEN next_score>=-3 THEN 'held' ELSE 'fell' END AS repeat4,
CASE WHEN died BETWEEN t0 AND least(exit_icu,t0+interval 12 hour) THEN died END AS death,
CASE WHEN exit_icu<t0+interval 12 hour THEN exit_icu END AS early
FROM z WHERE prev_score<=-4 AND score>=-3 AND t0-prev_t<=interval 6 hour
QUALIFY row_number() OVER(PARTITION BY id ORDER BY t0)=1;

|'''[1:-1]

FILES['analysis/core/main/stress.py'] = r'''|"""Additional checks for the pre-cleaning subset, active infusions and observation patterns."""
import numpy as np
import pandas as pd
from census import extension,conditional,groups,medication,counts
from model import fit,group,cluster,ci,DRUGS,GROUPS,train,baseline,prob,set_depth,influence
from fitting import data,write

def rates(d,v):
    # Correlated numerator and denominator, including patients spanning both groups.
    ans={}
    for window in ('risk','whole'):
        observed=v[v.before_departure]
        if window=='risk':observed=observed[observed.observed]
        exposure=(d.ha.fillna(12) if window=='risk' else d[['he','hd']].min(axis=1).clip(upper=12)).to_numpy()
        score=d.score.to_numpy()
        checks=observed.groupby('id').size().reindex(d.id,fill_value=0).to_numpy()
        if not (exposure>0).all():raise ValueError('Nonpositive follow-up')
        metric=[]
        # Count at-risk visits and condition on actual RASS separately.
        for metric_key,num,den in [
                ('per12',12*checks,exposure),
                ('any',100*(checks>0),np.ones(len(checks))),
                ('within2',100*d.id.isin(observed.loc[observed.h<=2,'id']).astype(float).to_numpy(),np.ones(len(checks))),
                ('within4',100*d.id.isin(observed.loc[observed.h<=4,'id']).astype(float).to_numpy(),np.ones(len(checks)))]:
            val=[];phi=[]
            for flag in [score==-3,score>=-2]:
                ratio=num[flag].sum()/den[flag].sum()
                val.append(float(ratio))
                phi.append(flag*(num-ratio*den)/den[flag].sum())
            f=cluster(d,(phi[0]-phi[1])[:,None])[0]
            metric.append([metric_key,*val,*ci(val[0]-val[1],f)])
        ans[window]=metric
    return ans

def reassessment(d,v):
    # Any observed reassessment through t hours, before or at the first A event.
    # No competing outcome is treated as missing or independent censoring.
    first=v.loc[v.before_departure&v.observed].groupby('id').h.min()
    clock=first.reindex(d.id,fill_value=np.inf).to_numpy()
    x,labels=baseline(d)
    ans={}
    for h in (2,4,12):
        y=(clock<=h).astype(float)[:,None]
        b,info,res,diag=train(x,y)
        def margins(a):
            z=set_depth(x,labels,a)
            p=prob(z,b)[:,0]
            return p, (p*(1-p))@z/len(d)
        p1,g1=margins(1)
        p0,g0=margins(0)
        diff=p1-p0
        phi=influence(x,info,res,(g1-g0)[None,:],np.arange(len(d)),len(d))
        phi[:,0]+=(diff-diff.mean())/len(d)
        f=cluster(d,phi)[0]
        ans[str(h)]=dict(diagnostics=diag,probabilities=[float(p1.mean()),float(p0.mean()),*ci(diff.mean(),f)],
                         counts=counts(*[y[flag].sum() for flag in [d.score==-3,d.score>=-2]]))
    return ans

def run(db,out):
    df,d=data(db)
    v=db.execute('select * from visits order by id,h').df()
    full=db.execute('select a.id, a.score,a.lm, m.* exclude(id) from cm a join meds m using(id) where a.lo<=2022 order by id').df()
    if full.empty or full.id.nunique()!=len(full) or not full.lm.any():raise ValueError('Population mismatch')
    baseline={}
    for k,g in [('all',full),('zero',full[~full.lm]),('risk',full[full.lm])]:
        baseline[k]={lab:rows[:5] for lab,rows in medication(g).items() if lab!='both'}
    legacy={k:x for k,x in extension(df).items() if k in ('deep_both','blank_both')}
    del legacy['blank_both']['after_return']
    checks={'first':conditional(d,v[v.num==1]),'whole':conditional(d,v.assign(observed=True))}
    # Reclassify active infusions separately from recent cessation and bolus doses.
    active=d.copy()
    active['group']=group(d.assign(**{k+'_inf2':d[k+'_on'] for k in DRUGS[:3]}))
    model={k:fit(active,endpoint=k.lower(),interaction='drug')[0] for k in ['A','B']}
    # The 12 h estimates without year cleaning are evaluated with the complete drug adjustment for both endpoints.
    retained_b=fit(df,endpoint='b')[0]
    before=db.execute("""select count(*),countif(z in ('Positive','Negative')), countif(z='UTA'),
    countif(z='blank'),countif(lm) from cm""").fetchone()
    # Every exposure group contains both arrival depths.
    for k in GROUPS:
        if min((active.loc[active.group==k,'score']==-3).value_counts())<11:raise ValueError('Sparse subgroup')
    selection=counts(*before)
    early={}
    for h in (2,4,12):
        main=fit(d,through=h)[0]
        early[str(h)]={'estimates':main['overall']['estimates'],'diagnostics':main['diagnostics']}
    z=dict(original_flow=selection,legacy=legacy,active=model,visits=checks,density=rates(d,v),
           coverage=baseline,retained_b=retained_b,early=early,monitor=reassessment(d,v))
    write(out,'stress',z)
    print('Additional aggregate checks complete.',flush=True)

|'''[1:-1]

FILES['analysis/core/main/synthetic_test.py'] = r'''|"""Check time boundaries, event precedence and standardized risks on fictitious data.

Run with python -B core/main/synthetic_test.py. The SQL tests use an in-memory
database. No local cohort, medication extract, network or result file is used.
"""
from datetime import datetime, timedelta
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

import model
from census import follow


HERE = Path(__file__).resolve().parent
HOUR = 3600


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def populate(db):
    """Build text columns matching the source views in scan.py."""
    origin = datetime(2150, 1, 2)

    def ts(seconds):
        return str(origin + timedelta(seconds=seconds))

    def table(name, columns, rows):
        names = columns.split()
        fields = ", ".join(col + " VARCHAR" for col in names)
        db.execute(f"CREATE TEMP TABLE m_{name} ({fields})")
        db.executemany(f"INSERT INTO m_{name} VALUES ({','.join('?' for _ in names)})", rows)

    ids = range(1, 27)
    exit_at = {6: 3, 7: 3, 8: 12, 10: 48, 18: 0, 19: 48, 24: 3}
    death_at = {6: 3, 17: 0, 19: 48, 23: 12}
    table("patients", "subject_id anchor_age anchor_year anchor_year_group gender",
          [(i, 17 if i == 25 else 55, 2150, "2011 - 2013" if i == 26 else "2017 - 2019", "F")
           for i in ids])
    table("admissions", "hadm_id deathtime",
          [(i, ts(death_at[i] * HOUR) if i in death_at else None) for i in ids])
    table("diagnoses_icd", "hadm_id icd_code icd_version", [(3, "U071", 10)])
    table("icustays", "subject_id hadm_id stay_id first_careunit intime outtime",
          [(i, i, i, "Test (ICU)", ts(-8 * HOUR),
            ts(12 * HOUR - 1 if i == 21 else exit_at.get(i, 60) * HOUR)) for i in ids])
    table("procedureevents", "stay_id itemid starttime endtime statusdescription",
          [(2, 225792, ts(-HOUR), ts(HOUR), "FinishedRunning")])
    table("inputevents", "stay_id itemid starttime endtime amount statusdescription",
          [(3, 221555, ts(-7 * HOUR), ts(-6 * HOUR), 1, "FinishedRunning")])
    chart = []

    def visit(i, seconds, score=None, cam=None):
        t = ts(seconds)
        stored = ts(seconds + 120)
        if score is not None:
            chart.append((i, t, stored, 228096, "score", score))
        if cam is not None:
            chart.append((i, t, stored, 228332, cam, None))

    for i in ids:
        gap = 6 * HOUR + int(i == 14) if i in (13, 14) else 2 * HOUR
        visit(i, -gap, -5)
        visit(i, 0, -3 if i % 2 else -2, {1: "Positive", 2: "UTA"}.get(i))
    visit(2, 1, -2, "Negative")
    visit(3, 2 * HOUR, -3, "Positive")
    visit(3, 4 * HOUR, -2, "Negative")
    visit(4, 2 * HOUR, cam="Positive")
    for i in (5, 6, 7):
        visit(i, 3 * HOUR, -4, "Negative")
    visit(5, 5 * HOUR, -2, "Positive")
    visit(8, 12 * HOUR, -2, "Negative")
    visit(9, 12 * HOUR + 1, -2, "Positive")
    visit(10, 48 * HOUR, -2, "Positive")
    visit(11, 48 * HOUR + 1, -2, "Negative")
    visit(12, 2 * HOUR, -2, "UTA")
    visit(15, 2 * HOUR, -5, "Positive")
    visit(16, HOUR, -3, "Positive")
    visit(16, 3 * HOUR, -5)
    visit(16, 4 * HOUR, -2, "Negative")
    visit(19, 48 * HOUR, -2, "Negative")
    visit(20, 2 * HOUR, -3, "Negative")
    visit(20, 2 * HOUR + 1, -2, "Positive")
    visit(21, 12 * HOUR, -2, "Positive")
    visit(22, 2 * HOUR - 1, -2)
    visit(22, 2 * HOUR, cam="Positive")
    visit(23, 12 * HOUR, -2, "Negative")
    visit(24, 3 * HOUR, -2, "Positive")
    table("chartevents", "stay_id charttime storetime itemid value valuenum", chart)


def test_sql():
    with duckdb.connect(":memory:") as db:
        populate(db)
        for script in ("source.sql", "derive.sql"):
            db.execute((HERE / script).read_text(encoding="utf-8"))
        # The extension only needs one medication-table row per index stay.
        db.execute("CREATE TEMP TABLE meds AS SELECT id, 0 AS test_flag FROM cm")
        db.execute((HERE / "followup.sql").read_text(encoding="utf-8"))
        cm = db.execute("SELECT * FROM cm").df().set_index("id")
        d = db.execute("SELECT * FROM landmarks").df().set_index("id")
        v = db.execute("SELECT * FROM visits ORDER BY id,h").df()

    require(cm.index.is_unique and set(cm.index) == set(range(1, 24 + 1)) - {14},
            "age, era, six-hour gap and first qualifying transition")
    require(d.index.is_unique and set(d.index) == set(cm.index) - {1, 17, 18},
            "same-time valid result, death and departure excluded")
    require(cm.loc[1, "z"] == "Positive" and d.loc[2, "z"] == "UTA", "index status")
    require(d.loc[13, "prev_gap"] == 6 and d.loc[3, "nmb6"] and d.loc[2, "mv_final"],
            "inclusive six-hour lookback and current ventilation")
    expected = {
        2: ("negative", "negative"), 3: ("positive", "negative"),
        4: ("positive", "unqualified"), 5: ("deep", "deep"),
        6: ("death", "death"), 7: ("exit", "exit"),
        8: ("negative", "negative"), 9: ("blank", "blank"),
        10: ("blank", "blank"), 11: ("blank", "blank"),
        12: ("uta", "uta"), 13: ("blank", "blank"),
        15: ("deep", "deep"), 16: ("positive", "deep"),
        19: ("blank", "blank"), 20: ("negative", "positive"),
        21: ("exit", "exit"), 22: ("positive", "unqualified"),
        23: ("death", "death"), 24: ("exit", "exit"),
    }
    require(set(d.index) == set(expected), "common A/B landmark population")
    for i, outcome in expected.items():
        require(tuple(d.loc[i, ["ea", "eb"]]) == outcome, f"event priority in example {i}")
    np.testing.assert_allclose(d.loc[[2, 3, 8, 16, 20], ["ha", "hb"]].to_numpy(dtype=float),
                               [[1 / HOUR] * 2, [2, 4], [12, 12], [1, 3], [2, 2 + 1 / HOUR]])
    require(d.loc[5, "h48"] == 3 and d.loc[5, "hpost"] == d.loc[5, "hb48"] == 5
            and pd.isna(d.loc[15, "hpost"]), "strictly after return to deep sedation")
    require(pd.isna(d.loc[8, "hnext"]) and d.loc[9, "hnext"] == 12 + 1 / HOUR
            and d.loc[10, "hbnext"] == 48 and d.loc[[11, 21], "h48"].isna().all(),
            "open 12-hour start, closed 48-hour end and ICU departure")
    require(v.loc[v.id == 3, "observed"].tolist() == [True, False]
            and v.loc[v.id == 3, "samestore"].all()
            and not v.loc[v.id.isin([6, 7, 23, 24]), "before_departure"].any(),
            "outcome-inclusive reassessment window and terminal ties")
    # Replicate fictitious rows so the aggregate masking rule does not obscure expectations.
    z = pd.concat([d.loc[[9, 10, 11, 19, 21]]] * 12, ignore_index=True)
    require(follow(z, z.h48, 0)["sizes"] == [60, 0, 12, 12, 24, 12, 12, 12],
            "valid assessment at 48 hours, death before discharge on ties")
    print("PASS  Synthetic SQL cohort, A/B event priority, visit and follow-up boundaries")


def test_saturated():
    """With only depth-by-period parameters, fitted risks recover empirical frequencies."""
    rng = np.random.default_rng(13)
    n = 1000
    codes = rng.integers(0, 7, size=n)
    times = rng.choice([.25, 1, 2, 2.1, 4, 6, 10, 11.8, 12], size=n)
    events = np.array([*model.CAUSE, "uta", "blank"])[codes]
    times[codes >= 5] = np.nan
    frame = pd.DataFrame(dict(s=np.arange(n) // 2, score=rng.choice([-3, -2], size=n),
                              age=65., gender="M", prev_score=-4., prev_gap=2.,
                              icu_hours=7., mv_final=True, nmb6=False, unit="(MICU)",
                              neuro=False, band="2017-19", ha=times, ea=events,
                              r_at_a=rng.choice([-3, -2], size=n)))
    restricted = frame.ea.isin(["positive", "negative"]) & frame.r_at_a.eq(-3)
    frame["eb"] = frame.ea.mask(restricted, "unqualified")
    frame["hb"] = frame.ha.mask(restricted)
    a, fa = model.fit(frame, drugs="base", ridge=1e-8, split=True)
    b, fb = model.fit(frame, endpoint="b", drugs="base", ridge=1e-8)
    reference = {}
    for key, result, influence in (("a", a, fa), ("b", b, fb)):
        require(result["baseline"] == ["intercept", "minus3"], "saturated design")
        expected_periods = np.ceil(frame["h" + key].fillna(12) / 2).sum()
        require(result["diagnostics"]["observations"] == expected_periods, "period boundaries")
        e = frame["e" + key]
        indicators = {"valid": e.isin(model.CAUSE[:2]), **{c: e.eq(c) for c in model.CAUSE}}
        if key == "a":
            indicators["positive_at_minus3"] = e.eq("positive") & frame.r_at_a.eq(-3)
        reference[key] = {}
        for j, (name, y) in enumerate(indicators.items()):
            means = y.groupby(frame.score).mean()
            observed = [means[-3], means[-2], means[-3] - means[-2]]
            est = result["overall"]["estimates"][name]
            np.testing.assert_allclose(est[:3], observed, rtol=0, atol=1e-6)
            # Direct empirical influence of each stay, summed within repeated people.
            residual = (y - frame.score.map(means)) / frame.score.map(frame.score.value_counts())
            phi = (residual * np.where(frame.score.eq(-3), 1, -1)).groupby(frame.s).sum().to_numpy()
            reference[key][name] = phi
            np.testing.assert_allclose(influence[j], phi, rtol=0, atol=1e-7)
            np.testing.assert_allclose(est[3], np.linalg.norm(phi), rtol=0, atol=1e-6)
    paired = model.pair(a, b, fa, fb)
    for hour in (2,4,12):
        truncated=model.fit(frame,drugs="base",ridge=1e-8,through=hour)[0]
        for name in ("valid","positive","negative","deep"):
            flag=frame.ea.isin(model.CAUSE[:2]) if name=="valid" else frame.ea.eq(name)
            risk=(flag & frame.ha.le(hour)).groupby(frame.score).mean()
            expected=[risk[-3],risk[-2],risk[-3]-risk[-2]]
            np.testing.assert_allclose(truncated["overall"]["estimates"][name][:3],expected,rtol=0,atol=1e-6)
    print("PASS  Cumulative event margins at 2, 4 and 12 hours")
    for name in ("valid", "positive", "negative", "deep"):
        se = np.linalg.norm(reference["a"][name] - reference["b"][name])
        np.testing.assert_allclose(paired[name][1], se, rtol=0, atol=1e-6)
    print("PASS  Saturated risks, split positives, cluster influence and paired standard errors")


def test_gradients():
    """Independently evaluate the forward recurrence and directional derivatives."""
    rng = np.random.default_rng(498)
    n, k, steps = 47, 11, 6
    x = rng.normal(size=(n, k))
    x[:, 0], x[:, 1] = 1, rng.integers(2, size=n)
    b = rng.normal(0, .25, size=(5, k + 2 * (steps - 1)))
    c = rng.normal(0, .2, size=(1, b.shape[1]))
    risk, grad, split_grad = model.pred(x, b, steps, c)
    forward, survival = np.zeros_like(risk), np.ones(n)
    for i in range(steps):
        z = model.interval(x, i, steps)
        p, q = model.prob(z, b), model.prob(z, c)[:, 0]
        forward[:, 1:6] += survival[:, None] * p[:, :5]
        forward[:, 6] += survival * p[:, 0] * q
        survival *= p[:, 5]
    forward[:, 0] = forward[:, 1:3].sum(axis=1)
    np.testing.assert_allclose(forward, risk, rtol=0, atol=1e-12)
    np.testing.assert_allclose(risk[:, 1:6].sum(axis=1) + survival, 1, rtol=0, atol=1e-12)
    db, dc = rng.normal(size=b.shape), rng.normal(size=c.shape)
    h = 1e-5
    plus = model.pred(x, b + h * db, steps, c + h * dc)[0]
    minus = model.pred(x, b - h * db, steps, c - h * dc)[0]
    diff = (plus - minus).mean(axis=0) / (2 * h)
    np.testing.assert_allclose(grad @ db.ravel() + split_grad @ dc.ravel(), diff,
                               rtol=0, atol=1e-7)
    print("PASS  Forward risk recursion and finite-difference gradients")


def test():
    test_sql()
    test_saturated()
    test_gradients()


if __name__ == "__main__":
    test()
|'''[1:-1]

FILES['analysis/core/med/medication.sql'] = r'''|CREATE OR REPLACE TEMP TABLE meds AS
WITH drug_map(code,molecule,drug_class,primary_set) AS (
 VALUES
 ('222168','prop','prop',1),
 ('225150','dex','dex',1), ('229420','dex','dex',1),
 ('221668','midaz','benzo',1), ('221385','loraz','benzo',1),
 ('221744','fent','opioid',1), ('225942','fent','opioid',1), ('225972','fent','opioid',1),
 ('221833','hydro','opioid',1), ('225154','morph','opioid',1),
 ('221555','cis','nmba',1), ('222062','vec','nmba',1), ('229233','roc','nmba',1),
 ('221623','diaz','extra',0), ('221712','ket','extra',0), ('225156','pento','extra',0),
 ('225973','meper','extra',0), ('227520','methad','extra',0)
), checked AS (
 SELECT m.* FROM drug_map m JOIN m_d_items d ON m.code=d.itemid
 WHERE d.linksto='inputevents'
), src AS (
 SELECT e.stay_id::INTEGER AS id,e.itemid AS code,
 e.starttime::TIMESTAMP AS a,e.endtime::TIMESTAMP AS b,
 trim(e.statusdescription) AS status,
 trim(e.ordercategoryname) AS cat,trim(e.ordercategorydescription) AS mode_label,
 try_cast(e.amount AS DOUBLE) AS qty,try_cast(e.rate AS DOUBLE) AS flow
 FROM m_inputevents e
 WHERE e.itemid IN ('222168','225150','229420','221668','221385','221744','225942','225972',
 '221833','225154','221555','222062','229233','221623','221712','225156','225973','227520')
 AND trim(e.statusdescription) IN ('ChangeDose/Rate','Changed','Paused','Stopped','FinishedRunning','Bolus')
), eligible AS (
 SELECT r.id,r.t0,g.molecule,g.drug_class,g.primary_set,e.a,e.b,e.status,
 e.mode_label='Continuous Med' AND e.cat='01-Drips' AND e.flow>0 AND isfinite(e.flow)
 AND e.b>e.a AND e.b>=greatest(r.admit,r.t0-interval 2 hour) AS infusion,
 e.mode_label='Drug Push' AND e.cat='05-Med Bolus' AND e.a>=greatest(r.admit,r.t0-interval 2 hour) AS pushed
 FROM recovery r JOIN src e ON e.id=r.id JOIN checked g ON g.code=e.code
 WHERE e.qty>0 AND isfinite(e.qty) AND e.a<=r.t0 AND e.b>=e.a
 AND e.b>=greatest(r.admit,r.t0-interval 2 hour)
), blocks AS (
 SELECT id,t0,molecule,drug_class,primary_set,a,b,
 bool_or(status='Bolus') AS has_bolus,
 bool_or(status<>'Bolus') AS has_other,
 bool_or(status IN ('Stopped','Paused','FinishedRunning')) AS ended,
 bool_or(status IN ('Stopped','Paused')) AS interrupted
 FROM eligible WHERE infusion GROUP BY 1,2,3,4,5,6,7
), segments AS (
 SELECT h.*,
 NOT EXISTS (
   SELECT 1 FROM blocks k
   WHERE k.id=h.id AND k.molecule=h.molecule AND k.a<=h.b AND k.b>h.b
 ) AS terminal
 FROM blocks h
), flags AS (
 SELECT id,molecule,drug_class,primary_set,
 (a<=t0 AND b>t0)::INTEGER AS active,
 (terminal AND ended AND b BETWEEN t0-interval 2 hour AND t0)::INTEGER AS stopped,
 0 AS push,
 (has_bolus AND b>=t0-interval 2 hour)::INTEGER AS bolus,
 (a<=t0 AND b>t0 AND has_other)::INTEGER AS unambiguous,
 (terminal AND interrupted AND b BETWEEN t0-interval 2 hour AND t0)::INTEGER AS paused_stopped,
 (b BETWEEN t0-interval 2 hour AND t0)::INTEGER AS segment_end
 FROM segments
 UNION ALL
 SELECT id,molecule,drug_class,primary_set,0,0,1,0,0,0,0 FROM eligible WHERE pushed
), labelled AS (
 SELECT id,category,active,stopped,push,bolus,unambiguous,paused_stopped,segment_end
 FROM flags CROSS JOIN LATERAL (
 SELECT DISTINCT unnest([molecule,drug_class,CASE WHEN primary_set=1 THEN 'anymed' ELSE 'extra' END]) AS category
 ) x
)
SELECT r.id,
 coalesce(max(active) FILTER (category='prop'),0)::INTEGER AS prop_on,
 coalesce(max(stopped) FILTER (category='prop'),0)::INTEGER AS prop_stop2,
 coalesce(max(push) FILTER (category='prop'),0)::INTEGER AS prop_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='prop'),0)::INTEGER AS prop_inf2,
 coalesce(max(bolus) FILTER (category='prop'),0)::INTEGER AS prop_bolus2,
 coalesce(max(unambiguous) FILTER (category='prop'),0)::INTEGER AS prop_pure_on,
 coalesce(max(paused_stopped) FILTER (category='prop'),0)::INTEGER AS prop_pause_stop2,
 coalesce(max(segment_end) FILTER (category='prop'),0)::INTEGER AS prop_end2,
 coalesce(max(active) FILTER (category='dex'),0)::INTEGER AS dex_on,
 coalesce(max(stopped) FILTER (category='dex'),0)::INTEGER AS dex_stop2,
 coalesce(max(push) FILTER (category='dex'),0)::INTEGER AS dex_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='dex'),0)::INTEGER AS dex_inf2,
 coalesce(max(bolus) FILTER (category='dex'),0)::INTEGER AS dex_bolus2,
 coalesce(max(unambiguous) FILTER (category='dex'),0)::INTEGER AS dex_pure_on,
 coalesce(max(paused_stopped) FILTER (category='dex'),0)::INTEGER AS dex_pause_stop2,
 coalesce(max(segment_end) FILTER (category='dex'),0)::INTEGER AS dex_end2,
 coalesce(max(active) FILTER (category='benzo'),0)::INTEGER AS benzo_on,
 coalesce(max(stopped) FILTER (category='benzo'),0)::INTEGER AS benzo_stop2,
 coalesce(max(push) FILTER (category='benzo'),0)::INTEGER AS benzo_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='benzo'),0)::INTEGER AS benzo_inf2,
 coalesce(max(bolus) FILTER (category='benzo'),0)::INTEGER AS benzo_bolus2,
 coalesce(max(unambiguous) FILTER (category='benzo'),0)::INTEGER AS benzo_pure_on,
 coalesce(max(paused_stopped) FILTER (category='benzo'),0)::INTEGER AS benzo_pause_stop2,
 coalesce(max(segment_end) FILTER (category='benzo'),0)::INTEGER AS benzo_end2,
 coalesce(max(active) FILTER (category='opioid'),0)::INTEGER AS opioid_on,
 coalesce(max(stopped) FILTER (category='opioid'),0)::INTEGER AS opioid_stop2,
 coalesce(max(push) FILTER (category='opioid'),0)::INTEGER AS opioid_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='opioid'),0)::INTEGER AS opioid_inf2,
 coalesce(max(bolus) FILTER (category='opioid'),0)::INTEGER AS opioid_bolus2,
 coalesce(max(unambiguous) FILTER (category='opioid'),0)::INTEGER AS opioid_pure_on,
 coalesce(max(paused_stopped) FILTER (category='opioid'),0)::INTEGER AS opioid_pause_stop2,
 coalesce(max(segment_end) FILTER (category='opioid'),0)::INTEGER AS opioid_end2,
 coalesce(max(active) FILTER (category='nmba'),0)::INTEGER AS nmba_on,
 coalesce(max(stopped) FILTER (category='nmba'),0)::INTEGER AS nmba_stop2,
 coalesce(max(push) FILTER (category='nmba'),0)::INTEGER AS nmba_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='nmba'),0)::INTEGER AS nmba_inf2,
 coalesce(max(bolus) FILTER (category='nmba'),0)::INTEGER AS nmba_bolus2,
 coalesce(max(unambiguous) FILTER (category='nmba'),0)::INTEGER AS nmba_pure_on,
 coalesce(max(paused_stopped) FILTER (category='nmba'),0)::INTEGER AS nmba_pause_stop2,
 coalesce(max(segment_end) FILTER (category='nmba'),0)::INTEGER AS nmba_end2,
 coalesce(max(active) FILTER (category='midaz'),0)::INTEGER AS midaz_on,
 coalesce(max(stopped) FILTER (category='midaz'),0)::INTEGER AS midaz_stop2,
 coalesce(max(push) FILTER (category='midaz'),0)::INTEGER AS midaz_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='midaz'),0)::INTEGER AS midaz_inf2,
 coalesce(max(active) FILTER (category='loraz'),0)::INTEGER AS loraz_on,
 coalesce(max(stopped) FILTER (category='loraz'),0)::INTEGER AS loraz_stop2,
 coalesce(max(push) FILTER (category='loraz'),0)::INTEGER AS loraz_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='loraz'),0)::INTEGER AS loraz_inf2,
 coalesce(max(active) FILTER (category='fent'),0)::INTEGER AS fent_on,
 coalesce(max(stopped) FILTER (category='fent'),0)::INTEGER AS fent_stop2,
 coalesce(max(push) FILTER (category='fent'),0)::INTEGER AS fent_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='fent'),0)::INTEGER AS fent_inf2,
 coalesce(max(active) FILTER (category='hydro'),0)::INTEGER AS hydro_on,
 coalesce(max(stopped) FILTER (category='hydro'),0)::INTEGER AS hydro_stop2,
 coalesce(max(push) FILTER (category='hydro'),0)::INTEGER AS hydro_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='hydro'),0)::INTEGER AS hydro_inf2,
 coalesce(max(active) FILTER (category='morph'),0)::INTEGER AS morph_on,
 coalesce(max(stopped) FILTER (category='morph'),0)::INTEGER AS morph_stop2,
 coalesce(max(push) FILTER (category='morph'),0)::INTEGER AS morph_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='morph'),0)::INTEGER AS morph_inf2,
 coalesce(max(active) FILTER (category='cis'),0)::INTEGER AS cis_on,
 coalesce(max(stopped) FILTER (category='cis'),0)::INTEGER AS cis_stop2,
 coalesce(max(push) FILTER (category='cis'),0)::INTEGER AS cis_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='cis'),0)::INTEGER AS cis_inf2,
 coalesce(max(active) FILTER (category='vec'),0)::INTEGER AS vec_on,
 coalesce(max(stopped) FILTER (category='vec'),0)::INTEGER AS vec_stop2,
 coalesce(max(push) FILTER (category='vec'),0)::INTEGER AS vec_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='vec'),0)::INTEGER AS vec_inf2,
 coalesce(max(active) FILTER (category='roc'),0)::INTEGER AS roc_on,
 coalesce(max(stopped) FILTER (category='roc'),0)::INTEGER AS roc_stop2,
 coalesce(max(push) FILTER (category='roc'),0)::INTEGER AS roc_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='roc'),0)::INTEGER AS roc_inf2,
 coalesce(max(active) FILTER (category='anymed'),0)::INTEGER AS anymed_on,
 coalesce(max(stopped) FILTER (category='anymed'),0)::INTEGER AS anymed_stop2,
 coalesce(max(push) FILTER (category='anymed'),0)::INTEGER AS anymed_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='anymed'),0)::INTEGER AS anymed_inf2,
 coalesce(max(bolus) FILTER (category='anymed'),0)::INTEGER AS anymed_bolus2,
 coalesce(max(unambiguous) FILTER (category='anymed'),0)::INTEGER AS anymed_pure_on,
 coalesce(max(paused_stopped) FILTER (category='anymed'),0)::INTEGER AS anymed_pause_stop2,
 coalesce(max(segment_end) FILTER (category='anymed'),0)::INTEGER AS anymed_end2,
 coalesce(max(active) FILTER (category='diaz'),0)::INTEGER AS diaz_on,
 coalesce(max(stopped) FILTER (category='diaz'),0)::INTEGER AS diaz_stop2,
 coalesce(max(push) FILTER (category='diaz'),0)::INTEGER AS diaz_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='diaz'),0)::INTEGER AS diaz_inf2,
 coalesce(max(active) FILTER (category='ket'),0)::INTEGER AS ket_on,
 coalesce(max(stopped) FILTER (category='ket'),0)::INTEGER AS ket_stop2,
 coalesce(max(push) FILTER (category='ket'),0)::INTEGER AS ket_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='ket'),0)::INTEGER AS ket_inf2,
 coalesce(max(active) FILTER (category='pento'),0)::INTEGER AS pento_on,
 coalesce(max(stopped) FILTER (category='pento'),0)::INTEGER AS pento_stop2,
 coalesce(max(push) FILTER (category='pento'),0)::INTEGER AS pento_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='pento'),0)::INTEGER AS pento_inf2,
 coalesce(max(active) FILTER (category='meper'),0)::INTEGER AS meper_on,
 coalesce(max(stopped) FILTER (category='meper'),0)::INTEGER AS meper_stop2,
 coalesce(max(push) FILTER (category='meper'),0)::INTEGER AS meper_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='meper'),0)::INTEGER AS meper_inf2,
 coalesce(max(active) FILTER (category='methad'),0)::INTEGER AS methad_on,
 coalesce(max(stopped) FILTER (category='methad'),0)::INTEGER AS methad_stop2,
 coalesce(max(push) FILTER (category='methad'),0)::INTEGER AS methad_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='methad'),0)::INTEGER AS methad_inf2,
 coalesce(max(active) FILTER (category='extra'),0)::INTEGER AS extra_on,
 coalesce(max(stopped) FILTER (category='extra'),0)::INTEGER AS extra_stop2,
 coalesce(max(push) FILTER (category='extra'),0)::INTEGER AS extra_noncont2,
 coalesce(max(greatest(active,stopped)) FILTER (category='extra'),0)::INTEGER AS extra_inf2
FROM recovery r LEFT JOIN labelled l ON r.id=l.id
GROUP BY r.id;
|'''[1:-1]

FILES['analysis/core/med/synthetic_test.py'] = r'''|"""Boundary checks for medication indicators, using artificial data only."""
from pathlib import Path
import duckdb
from datetime import datetime,timedelta

ROOT=Path(__file__).resolve().parent

def check():
    t=datetime(2100,1,2,12)
    dt=lambda x:t+timedelta(minutes=x)
    with duckdb.connect(":memory:") as con:
        con.execute("CREATE TABLE recovery(id INTEGER,t0 TIMESTAMP,admit TIMESTAMP,exit_icu TIMESTAMP)")
        con.executemany("INSERT INTO recovery VALUES (?,?,?,?)",[(i,t,dt(-360),dt(480)) for i in range(1,22)])
        con.execute("CREATE TABLE m_d_items(itemid VARCHAR,linksto VARCHAR)")
        items=[222168,225150,229420,221668,221385,221744,225942,225972,221833,225154,221555,222062,229233,221623,221712,225156,225973,227520]
        con.executemany("INSERT INTO m_d_items VALUES (?,?)",[(str(i),"inputevents") for i in items])
        con.execute("""CREATE TABLE m_inputevents(stay_id VARCHAR,itemid VARCHAR,starttime VARCHAR,endtime VARCHAR,
             statusdescription VARCHAR,ordercategoryname VARCHAR,ordercategorydescription VARCHAR,amount VARCHAR,rate VARCHAR)""")
        def add(i,k,a,b,status="FinishedRunning",push=False,qty=1,rate=1):
            con.execute("INSERT INTO m_inputevents VALUES (?,?,?,?,?,?,?,?,?)",
                [i,k,dt(a),dt(b),status,"05-Med Bolus" if push else "01-Drips",
                 "Drug Push" if push else "Continuous Med",qty,None if push else rate])
        add(1,222168,-240,10)
        add(2,222168,-150,-120)
        add(3,222168,-90,-15,"ChangeDose/Rate")
        add(3,222168,-15,120)
        add(4,225150,-130,-50,"FinishedRunning")
        add(4,229420,-50,20,"Stopped")
        add(5,225972,-120,-119,push=True)
        add(5,221744,0,1,push=True)
        add(6,221744,-121,-120,push=True)
        add(7,221668,-10,0,"Paused")
        add(7,221385,-20,10)
        add(8,221555,-1,1,"Rewritten")
        add(8,222062,-20,1,qty=0)
        add(8,229233,-120,1,rate=0)
        add(9,229233,-1,1,"Bolus")
        add(10,221833,-45,-5,"Stopped")
        add(10,221833,-25,-15,"Stopped")
        add(11,225154,-60,-20,"Paused")
        add(11,225154,-10,120)
        add(12,221623,-11,-10,push=True)
        add(13,225942,1,20)
        add(14,221555,-30,20)
        add(15,222062,-60,-59,push=True)
        add(16,222168,-3,-2,"ChangeDose/Rate")
        add(17,222168,0,1)
        add(18,221668,-35,-12,"Stopped")
        add(18,221668,-12,-11,"Paused")
        add(19,222168,-89,-4,"Stopped")
        add(19,222168,-1,20,"FinishedRunning")
        add(20,221744,-20,-10,"Stopped")
        add(20,225942,-12,1)
        con.execute((ROOT/"medication.sql").read_text(encoding="utf-8-sig"))
        cur=con.execute("SELECT * FROM meds ORDER BY id")
        cols=[d[0] for d in cur.description]
        rows={r[0]:dict(zip(cols,r)) for r in cur.fetchall()}
        assert len(rows)==21
        assert all(v in (0,1) for r in rows.values() for k,v in r.items() if k!="id")
        expected={1:"prop_on",2:"prop_stop2",3:"prop_on",4:"dex_on",5:"opioid_noncont2",7:"benzo_stop2 benzo_on",
                  9:"nmba_on nmba_bolus2",10:"hydro_stop2",11:"morph_on morph_stop2",12:"extra_noncont2",
                  14:"cis_on",15:"vec_noncont2",16:"prop_end2",17:"prop_on",18:"midaz_stop2",19:"prop_on prop_stop2",20:"fent_on"}
        for i,flags in expected.items():
            for f in flags.split():assert rows[i][f],(i,f)
        for i,flag in [(3,"prop_stop2"),(4,"dex_stop2"),(5,"fent_on"),(6,"fent_noncont2"),(8,"nmba_inf2"),
                       (9,"nmba_pure_on"),(12,"anymed_noncont2"),(13,"fent_on"),(16,"prop_stop2"),
                       (20,"opioid_stop2"),(21,"anymed_inf2")]:
            assert not rows[i][flag],(i,flag)
        print("Medication tests passed: 21 synthetic stays and 104 indicators.")

if __name__=="__main__":check()
|'''[1:-1]

FILES['analysis/derived/build_cache.py'] = r'''|"""Optional full build of the required upstream concepts from MIMIC-IV 3.1 CSV files."""
import argparse
from pathlib import Path

import duckdb

from scores import HERE, check_sql, log, path, query

TABLES = {
    "icu/icustays": "subject_id hadm_id stay_id intime outtime",
    "icu/chartevents": "subject_id hadm_id stay_id charttime storetime itemid value valuenum valueuom",
    "icu/inputevents": "stay_id linkorderid itemid starttime endtime amount rate rateuom patientweight",
    "icu/outputevents": "stay_id itemid charttime value",
    "hosp/labevents": "subject_id hadm_id charttime storetime itemid specimen_id value valuenum",
    "hosp/microbiologyevents": "subject_id hadm_id micro_specimen_id chartdate charttime spec_type_desc org_name org_itemid",
    "hosp/prescriptions": "subject_id hadm_id starttime stoptime drug drug_type route",
}
CONCEPTS = """icustay_times icustay_hourly weight_durations bg chemistry complete_blood_count
enzyme gcs oxygen_delivery urine_output urine_output_rate ventilator_setting vitalsign
antibiotic dobutamine dopamine epinephrine norepinephrine ventilation sofa
suspicion_of_infection sepsis3""".split()


def type_for(table, col):
    if col.endswith("time"):
        return "timestamp"
    if col == "chartdate":
        return "date"
    if col.endswith("id"):
        return "int"
    if col == "valuenum" and table == "hosp/labevents":
        return "double"
    if col in ("valuenum", "amount", "rate", "patientweight") or (
        col=="value" and table=="icu/outputevents"
    ):
        return "float"
    return "varchar"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--private", type=Path, required=True)
    parser.add_argument("--memory", default="2100MB")
    parser.add_argument("--threads", type=int, default=3)
    args = parser.parse_args()
    d = args.private.resolve()
    if d.is_relative_to(HERE.parent):
        raise ValueError("Use a separate restricted workspace")
    check_sql()
    d.mkdir(parents=True,exist_ok=True)
    c = duckdb.connect((d/"upstream.duckdb").as_posix(),config={
        "memory_limit":args.memory,"threads":args.threads,"preserve_insertion_order":False,
        "temp_directory":(d/"upstream_spill").as_posix()})
    try:
        c.execute("set enable_progress_bar=false")
        c.execute("create schema if not exists mimiciv_derived; create schema if not exists mimiciv_icu; create schema if not exists mimiciv_hosp")
        for rel, fields in TABLES.items():
            target = "mimiciv_" + rel.replace("/",".")
            f = path(args.root / (rel+".csv.gz"))
            cols = ", ".join(f"{k}::{type_for(rel,k)} as {k}" for k in fields.split())
            c.execute(f"""create table if not exists {target} as select {cols}
               from read_csv('{f}', all_varchar=true,header=true,delim=',',quote='"',escape='"')""")
            log("Prepared " + target)
        for name in CONCEPTS:
            c.execute("create table if not exists mimiciv_derived." + name + " as " + query(name))
            log("Prepared " + name)
        c.execute("checkpoint")
    except duckdb.Error as exc:
        raise RuntimeError(f"Local build failed ({type(exc).__name__}). Inspect the source privately.") from None
    finally:
        c.close()


if __name__ == "__main__":
    main()
|'''[1:-1]

FILES['analysis/derived/scores.py'] = r'''|"""Recompute ICU score summaries in a private working directory."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import duckdb

HERE = Path(__file__).resolve().parent
BEGIN = time.monotonic()


def log(msg):
    print(int(time.monotonic() - BEGIN), msg, flush=True)


def path(p):
    return p.resolve().as_posix().replace("'", "''")


def query(name):
    return (HERE / "sql" / (name + ".sql")).read_text(encoding="utf-8-sig").split(" AS\n", 1)[1]


def check_sql():
    inventory = json.loads((HERE/"sql/upstream.json").read_text())
    for rel, sha in inventory.items():
        p = HERE/"sql"/Path(rel).name
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != sha:
            raise ValueError("Unexpected SQL revision for " + rel)


def prepare(c, root, cache):
    """Copy only columns needed by the scores from a prebuilt derived database."""
    c.execute(f"attach '{path(cache)}' as src (read_only)")
    c.execute("create schema if not exists mimiciv_derived; create schema if not exists mimiciv_icu; create schema if not exists mimiciv_hosp")
    def prep(schema, name, sql):
        if c.execute("select count(*) from information_schema.tables where table_catalog=current_database() and table_schema=? and table_name=?", [schema,name]).fetchone()[0]:
            return
        c.execute(f"create table {schema}.{name} as " + sql)
        log("Prepared " + name)
    for name, fields in {
        "icustays": "subject_id::int as subject_id, hadm_id::int as hadm_id, stay_id::int as stay_id, intime::timestamp as intime, outtime::timestamp as outtime",
        "patients": "subject_id::int as subject_id, anchor_age::int as anchor_age, anchor_year::int as anchor_year",
        "admissions": """subject_id::int as subject_id, hadm_id::int as hadm_id, admission_type,
                     admittime::timestamp as admittime, dischtime::timestamp as dischtime, deathtime::timestamp as deathtime,
                     discharge_location, hospital_expire_flag::int as hospital_expire_flag""",
        "services": "hadm_id::int as hadm_id, transfertime::timestamp as transfertime, curr_service",
        "diagnoses_icd": "subject_id::int as subject_id, hadm_id::int as hadm_id, icd_code, icd_version::int as icd_version",
    }.items():
        sub = "icu" if name == "icustays" else "hosp"
        f = path(root/sub/(name + ".csv.gz"))
        prep("mimiciv_" + sub, name, f"select {fields} from read_csv('{f}', all_varchar=true,header=true,delim=',',quote='\"',escape='\"')")
    n, mismatches = c.execute("""select count(*),count(*) filter(where i.stay_id is null or k.stay_id is null
        or i.intime is distinct from k.intime or i.outtime is distinct from k.outtime)
      from mimiciv_icu.icustays i full join src.mimiciv_icu.icustays k using(subject_id,hadm_id,stay_id)""").fetchone()
    if n != 94458 or mismatches:
        raise ValueError("ICU source mismatch")
    log("Checked ICU identifiers, admission and discharge times")
    for name, fields in {
        "sepsis3": "stay_id, antibiotic_time, culture_time, suspected_infection_time, sofa_time, sepsis3",
        "ventilation": "stay_id, ventilation_status, starttime, endtime",
        "ventilator_setting": "stay_id, charttime, ventilator_mode, ventilator_mode_hamilton",
        "oxygen_delivery": "stay_id, charttime, o2_delivery_device_1, o2_delivery_device_2, o2_delivery_device_3, o2_delivery_device_4",
        "norepinephrine": "stay_id, starttime, vaso_rate",
        "epinephrine": "stay_id, starttime, vaso_rate",
        "dobutamine": "stay_id, starttime, vaso_rate",
        "dopamine": "stay_id, starttime, vaso_rate",
        "bg": "subject_id, hadm_id, charttime, specimen, po2, fio2, fio2_chartevents, pao2fio2ratio, aado2, ph, pco2",
        "complete_blood_count": "subject_id, charttime, hematocrit, hemoglobin, platelet, wbc",
        "enzyme": "subject_id, charttime, bilirubin_total",
        "chemistry": "subject_id, charttime, albumin, bicarbonate, bun, creatinine, glucose, sodium, potassium",
        "gcs": "stay_id,charttime,gcs,gcs_eyes,gcs_motor,gcs_verbal,gcs_unable",
        "urine_output": "stay_id, charttime, urineoutput",
        "vitalsign": "subject_id, stay_id, charttime, heart_rate, sbp, dbp, mbp, resp_rate, temperature, spo2, glucose"
    }.items():
        prep("mimiciv_derived", name, f"select {fields} from src.mimiciv_derived.{name}")
    c.execute("detach src")
    c.execute("checkpoint")


def history(c):
    # The index key for history is a hospital admission, including when there
    # are multiple qualifying ICU stays in the same hospital encounter.
    c.execute("""
       create temp table admissions as select a.* from mimiciv_hosp.admissions a
         semi join cohort k using(hadm_id);
       create temp table diagnoses as select d.* from mimiciv_hosp.diagnoses_icd d
         semi join admissions a using(hadm_id);
       create temp table previous as
         select a.hadm_id,p.hadm_id as prev_hadm,p.dischtime,a.admittime
         from admissions a join mimiciv_hosp.admissions p
           on a.subject_id=p.subject_id and a.hadm_id<>p.hadm_id
           and p.dischtime<a.admittime and p.admittime<=p.dischtime;
       create temp table prior_icd as
         select distinct p.hadm_id, d.icd_code, d.icd_version
         from previous p join mimiciv_hosp.diagnoses_icd d on p.prev_hadm=d.hadm_id
         where d.icd_code is not null and d.icd_version in (9,10);
       create temp table history_coverage as
         select a.hadm_id, p.n_hist is not null as has_prior, coalesce(p.n_hist,0) as n_prior,
             d.hadm_id is not null as prior_dx
         from admissions a left join (select hadm_id,count(*) n_hist from previous group by 1) p using(hadm_id)
         left join (select distinct hadm_id from prior_icd) d using(hadm_id);
    """)
    if c.execute("select count(*) from previous where dischtime>=admittime or hadm_id=prev_hadm").fetchone()[0]:
        raise ValueError("Previous admission date check")
    c.execute("create temp table age_at_admission as "+query("age").replace("mimiciv_hosp.admissions", "admissions"))
    for scope, dx in [("index","diagnoses"), ("prior","prior_icd")]:
        sql = query("charlson").replace("mimiciv_hosp.admissions","admissions")
        sql = sql.replace("mimiciv_hosp.diagnoses_icd",dx).replace("mimiciv_derived.age","age_at_admission")
        c.execute("create temp table cci_" + scope + " as " + sql)
    log("Completed separate prior and index admission comorbidity scores")


def first_day_lab():
    # Only the CBC, chemistry and bilirubin projections enter the four scores.
    # Keep the source joins and temporal predicates of first_day_lab.sql.
    fields = {"cbc": ["hematocrit", "platelet", "wbc"],
              "chem": ["albumin","bicarbonate","bun","creatinine","glucose","sodium","potassium"],
              "enz": ["bilirubin_total"]}
    parts = []
    src = query("first_day_lab")
    for cte, columns in fields.items():
        from_clause = src.split(cte + " AS (\n", 1)[1].split("\n)", 1)[0].split("  FROM ",1)[1]
        selected = [f"{op}({col}) AS {'platelets' if col == 'platelet' else col}_{op}"
                    for col in columns for op in ("min","max")]
        parts.append(cte + " AS (select ie.stay_id," + ", ".join(selected) + " FROM " + from_clause + ")")
    return "WITH " + ", ".join(parts) + " SELECT * FROM cbc JOIN chem USING(stay_id) JOIN enz USING(stay_id)"


def score_block(c, restricted):
    suffix = "_pre" if restricted else "_raw"
    cohort = "early_inputs" if restricted else "index_inputs"
    if restricted:
        # A subsequent chart entry can extend the inferred ventilation episode.
        # Truncate the inputs before computing episodes or applying LEAD.
        for source in ("ventilator_setting", "oxygen_delivery"):
            c.execute(f"""create temp table {source}_pre as
               select x.* from mimiciv_derived.{source} x join early_inputs ie using(stay_id)
               where x.charttime<=ie.cutoff""")
        q = query("ventilation")
        for source in ("ventilator_setting", "oxygen_delivery"):
            q = q.replace("mimiciv_derived."+source, source+"_pre")
        c.execute("create temp table ventilation_pre as " + q)
        if c.execute("""select count(*) from ventilation_pre v join early_inputs i using(stay_id)
              where v.endtime>i.cutoff or v.starttime>i.cutoff""").fetchone()[0]:
            raise ValueError("Ventilation interval outside truncated window")
        # Prior diagnosis flags are pooled over previous admissions. Without
        # prior coding the chronic indication is unobserved and its flag is 0.
        c.execute("""create temp table prior_flags as
          select a.hadm_id, p.icd_code, p.icd_version from admissions a left join prior_icd p using(hadm_id)""")
    names = ["first_day_lab", "first_day_gcs", "first_day_vitalsign", "first_day_urine_output",
             "first_day_sofa", "oasis", "apsiii", "sapsii"]
    for name in names:
        q = first_day_lab() if name == "first_day_lab" else query(name)
        q = q.replace("mimiciv_icu.icustays", cohort).replace("mimiciv_icu.chartevents", "cpap_input")
        q = q.replace("mimiciv_hosp.admissions","admissions").replace("mimiciv_derived.age","age_at_admission")
        q = q.replace("mimiciv_hosp.diagnoses_icd", "prior_flags" if restricted else "diagnoses")
        for dep in names[:4]:
            q = q.replace("mimiciv_derived."+dep,dep+suffix)
        if restricted:
            q = q.replace("mimiciv_derived.ventilation","ventilation_pre")
            q = q.replace("ie.intime + INTERVAL '1' DAY","ie.cutoff")
            q = q.replace("intime + INTERVAL '24' HOUR AS endtime","cutoff AS endtime")
            if name == "apsiii":
                if q.count("bg.charttime < ie.outtime") != 3:
                    raise ValueError("Re-audit APS III blood gas windows")
                q = q.replace("bg.charttime < ie.outtime", "bg.charttime <= ie.cutoff")
            if name == "sapsii":
                # The earliest service must be known by this stay's own cutoff.
                q = q.replace("PARTITION BY adm.hadm_id ORDER BY transfertime NULLS FIRST",
                              "PARTITION BY adm.stay_id ORDER BY transfertime NULLS FIRST, curr_service")
                q = q.replace("adm.hadm_id,\n    CASE WHEN LOWER(curr_service)", "adm.stay_id,\n    CASE WHEN LOWER(curr_service)")
                q = q.replace("FROM admissions AS adm\n  LEFT JOIN mimiciv_hosp.services", "FROM early_inputs AS adm\n  LEFT JOIN mimiciv_hosp.services")
                q = q.replace("ON adm.hadm_id = se.hadm_id","ON adm.hadm_id = se.hadm_id AND se.transfertime<=adm.cutoff")
                q = q.replace("ON adm.hadm_id = sf.hadm_id","ON ie.stay_id = sf.stay_id")
                if "sf.stay_id" not in q or "se.transfertime<=adm.cutoff" not in q:
                    raise ValueError("SAPS II service-time restriction")
        c.execute("create temp table "+name+suffix+" as "+q)
        log("Completed "+name+suffix)


SCORES = {"oasis":10, "first_day_sofa":6, "sapsii":15, "apsiii":16}


def final(c,d,verify=False):
    joins, columns = [], []
    for stem, n_components in SCORES.items():
        name = stem.removeprefix("first_day_")
        for suffix in ("_raw","_pre"):
            tab = stem + suffix
            alias = name + ("" if suffix == "_raw" else "_pre")
            fields = [r[0] for r in c.execute("describe " + tab).fetchall()
                      if r[0].endswith("_score") or r[0] in
                      ("respiration","coagulation","liver","cardiovascular","cns","renal")]
            if len(fields) != n_components:
                raise ValueError(f"Unexpected component count for {tab}")
            assigned = " + ".join(f"({tab}.{k} is not null)::int" for k in fields)
            points = " + ".join(f"coalesce({tab}.{k},0)" for k in fields)
            if c.execute(f"select count(*) from {tab} where {name} is distinct from ({points})").fetchone()[0]:
                raise ValueError("Score component sum for " + tab)
            joins.append(f"left join {tab} on k.stay_id={tab}.stay_id")
            columns.append(f"{tab}.{name} as {alias}, case when {tab}.stay_id is not null then {assigned} end as {alias}_n")
    c.execute(f"""create temp table results as
       select k.stay_id as id,k.eligible as day1_eligible,
       h.has_prior, h.n_prior, h.prior_dx, p.charlson_comorbidity_index-p.age_score as cci_prior,
       i.charlson_comorbidity_index as cci_full,
       i.charlson_comorbidity_index-i.age_score as cci_full_noage,
       coalesce(s.sepsis3,false) as sepsis3,
       coalesce(s.sepsis3 and s.suspected_infection_time<k.t0 and s.antibiotic_time<k.t0
                and s.culture_time<k.t0 and s.sofa_time<k.t0,false) as sepsis3_before,
       {','.join(columns)}
       from cohort k join history_coverage h on k.hadm_id=h.hadm_id
       join cci_prior p on k.hadm_id=p.hadm_id join cci_index i on k.hadm_id=i.hadm_id
       left join mimiciv_derived.sepsis3 s on k.stay_id=s.stay_id
       {' '.join(joins)}""")
    n, unq, bad = c.execute("""select count(*), count(distinct id), count(*) filter(where
      cci_prior is null or cci_full is null or (not prior_dx and cci_prior>0)
      or (not has_prior and prior_dx) or (sepsis3_before and not sepsis3)
      or day1_eligible<>(oasis_pre is not null and sofa_pre is not null and
         apsiii_pre is not null and sapsii_pre is not null)
      or (not day1_eligible and coalesce(oasis_pre,sofa_pre,apsiii_pre,sapsii_pre) is not null))
      from results""").fetchone()
    if not n or unq!=n or bad:
        raise ValueError("Output cardinality or time gate")
    if verify:
        c.execute(f"create temp view previous_scores as select * from read_parquet('{path(d/'derived.parquet')}')")
        if c.execute("""select count(*) from (
                (select * from results except all select * from previous_scores)
                union all (select * from previous_scores except all select * from results)
               )""").fetchone()[0]:
            raise ValueError("Private score replay mismatch")
        log("Matched all restricted fields in a second run")
    else:
        c.execute(f"""copy (select * from results order by id) to '{path(d/'derived.parquet')}'
                          (format parquet,compression zstd)""")
        log("Saved restricted scores and validated one row per stay")
    report = aggregate(c)
    if verify:
        if json.loads((HERE/"coverage.json").read_text()) != report:
            raise ValueError("Aggregate replay mismatch")
        log("Matched all coverage summaries")
    else:
        (HERE/"coverage.json").write_text(json.dumps(report, indent=2)+"\n",encoding="utf8")
        log("Saved aggregate coverage")


def aggregate(c):
    c.execute("""create temp view audit as select r.*, k.score,k.lm
          from results r join cohort k on k.stay_id=r.id""")
    groups = []
    for frame, where in [("index","true"),("landmark","lm"),("landmark_24h","lm and day1_eligible")]:
        for depth, condition in [("overall","true"),("minus3","score=-3"),("lighter","score>=-2")]:
            sub = " from audit where " + where + " and " + condition
            names = ["stays","eligible_24h","has_prior","prior_dx","prior_cci_positive",
                     "sepsis3","sepsis3_before"]
            counts = c.execute("""select count(*),sum(day1_eligible),sum(has_prior),sum(prior_dx),
               sum(cci_prior>0),sum(sepsis3),sum(sepsis3_before)""" + sub).fetchone()
            group = {"frame":frame,"depth":depth,**dict(zip(names,counts)), "scores":{}}
            for field in ("oasis","sofa","sapsii","apsiii","cci_prior","cci_full","cci_full_noage"):
                component_count = SCORES.get("first_day_sofa" if field=="sofa" else field)
                for suffix in (("", "_pre") if component_count else ("",)):
                    alias=field+suffix
                    vals = c.execute(f"""select count({alias}),
                       quantile_cont({alias},[.25,.50,.75])""" +
                       (f", sum({alias}_n={component_count})" if component_count else "")+
                       (f", sum({alias}<>{field})" if suffix else "")+sub).fetchone()
                    item={"n":vals[0],"quartiles":vals[1]}
                    if component_count:
                        item.update(terms=component_count,all_terms_scored=vals[2])
                    if suffix:
                        item.update(differs_from_standard=vals[3])
                    group["scores"][alias]=item
            groups.append(group)
    def suppress(x):
        if isinstance(x,dict):
            return {k: suppress(v) if k not in ("terms","quartiles") else v for k,v in x.items()}
        return "<11" if isinstance(x,int) and 0<x<11 else x
    return {"groups":[suppress(g) for g in groups]}


def score(c,d,verify=False):
    c.execute(f"""create temp table cohort as
        select i.*, k.t0, k.lm, k.score, k.t0 >= i.intime+interval 24 hour as eligible,
            least(i.intime+interval 24 hour, k.t0-interval 1 microsecond) as cutoff
        from read_parquet('{path(d/"index.parquet")}') k join mimiciv_icu.icustays i
        on i.stay_id=k.id and i.subject_id=k.s and i.intime=k.admit;
        create temp view index_inputs as select * from cohort;
        create temp table early_inputs as select * from cohort where eligible;
        create temp table cpap_input as select id as stay_id, t as charttime, i as itemid, v as value
        from read_parquet('{path(d/"phys.parquet")}') where i=226732""")
    if not c.execute("select count(*)=count(distinct stay_id) and sum(lm)>0 from cohort").fetchone()[0]:
        raise ValueError("Index cohort mismatch")
    history(c)
    for restricted in (True,False):
        score_block(c,restricted)
    final(c,d,verify)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--private", type=Path, required=True)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--cache", type=Path, required=True)
    ap.add_argument("--part", choices=("prepare", "score", "all", "verify"), default="all")
    args = ap.parse_args()
    check_sql()
    d = args.private.resolve()
    if d.is_relative_to(HERE.parent):
        raise ValueError("Use a separate restricted workspace")
    c = duckdb.connect((d/"derived_work.duckdb").as_posix(), config={
        "threads": 3, "memory_limit": "2100MB", "preserve_insertion_order": False,
        "temp_directory": (d/"derived_spill").as_posix()
    })
    c.execute("set enable_progress_bar=false")
    try:
        if args.part in ("prepare", "all"):
            prepare(c,args.root,args.cache)
        if args.part in ("score", "all", "verify"):
            score(c,d, args.part == "verify")
    except duckdb.Error as exc:
        raise RuntimeError(f"Local calculation failed ({type(exc).__name__}). Inspect the inputs privately.") from None
    finally:
        c.close()


if __name__ == "__main__":
    main()
|'''[1:-1]

FILES['analysis/derived/sql/LICENSE.txt'] = r'''|MIT License

Copyright (c) 2019 MIT Laboratory for Computational Physiology

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
|'''[1:-1]

FILES['analysis/derived/sql/age.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.age; CREATE TABLE mimiciv_derived.age AS
SELECT
  ad.subject_id,
  ad.hadm_id,
  ad.admittime,
  pa.anchor_age,
  pa.anchor_year,
  pa.anchor_age + DATE_DIFF('YEAR', MAKE_TIMESTAMP(pa.anchor_year, 1, 1, 0, 0, 0), ad.admittime) AS age
FROM mimiciv_hosp.admissions AS ad
INNER JOIN mimiciv_hosp.patients AS pa
  ON ad.subject_id = pa.subject_id|'''[1:-1]

FILES['analysis/derived/sql/antibiotic.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.antibiotic; CREATE TABLE mimiciv_derived.antibiotic AS
WITH abx AS (
  SELECT DISTINCT
    drug,
    route,
    CASE
      WHEN LOWER(drug) LIKE '%adoxa%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ala-tet%'
      THEN 1
      WHEN LOWER(drug) LIKE '%alodox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amikacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amikin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amoxicill%'
      THEN 1
      WHEN LOWER(drug) LIKE '%amphotericin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%anidulafungin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ancef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%clavulanate%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ampicillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%augmentin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%avelox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%avidoxy%'
      THEN 1
      WHEN LOWER(drug) LIKE '%azactam%'
      THEN 1
      WHEN LOWER(drug) LIKE '%azithromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%aztreonam%'
      THEN 1
      WHEN LOWER(drug) LIKE '%axetil%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bactocill%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bactrim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bactroban%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bethkis%'
      THEN 1
      WHEN LOWER(drug) LIKE '%biaxin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%bicillin l-a%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cayston%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefazolin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cedax%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefoxitin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftazidime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefaclor%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefadroxil%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefdinir%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefditoren%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefepime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefotan%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefotetan%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefotaxime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftaroline%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefpodoxime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefpirome%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefprozil%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftibuten%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ceftriaxone%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cefuroxime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cephalexin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cephalothin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cephapririn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%chloramphenicol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cipro%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ciprofloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%claforan%'
      THEN 1
      WHEN LOWER(drug) LIKE '%clarithromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cleocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%clindamycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%cubicin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%dicloxacillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%dirithromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%doryx%'
      THEN 1
      WHEN LOWER(drug) LIKE '%doxycy%'
      THEN 1
      WHEN LOWER(drug) LIKE '%duricef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%dynacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ery-tab%'
      THEN 1
      WHEN LOWER(drug) LIKE '%eryped%'
      THEN 1
      WHEN LOWER(drug) LIKE '%eryc%'
      THEN 1
      WHEN LOWER(drug) LIKE '%erythrocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%erythromycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%factive%'
      THEN 1
      WHEN LOWER(drug) LIKE '%flagyl%'
      THEN 1
      WHEN LOWER(drug) LIKE '%fortaz%'
      THEN 1
      WHEN LOWER(drug) LIKE '%furadantin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%garamycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%gentamicin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%kanamycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%keflex%'
      THEN 1
      WHEN LOWER(drug) LIKE '%kefzol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ketek%'
      THEN 1
      WHEN LOWER(drug) LIKE '%levaquin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%levofloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%lincocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%linezolid%'
      THEN 1
      WHEN LOWER(drug) LIKE '%macrobid%'
      THEN 1
      WHEN LOWER(drug) LIKE '%macrodantin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%maxipime%'
      THEN 1
      WHEN LOWER(drug) LIKE '%mefoxin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%metronidazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%meropenem%'
      THEN 1
      WHEN LOWER(drug) LIKE '%methicillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%minocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%minocycline%'
      THEN 1
      WHEN LOWER(drug) LIKE '%monodox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%monurol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%morgidox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%moxatag%'
      THEN 1
      WHEN LOWER(drug) LIKE '%moxifloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%mupirocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%myrac%'
      THEN 1
      WHEN LOWER(drug) LIKE '%nafcillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%neomycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%nicazel doxy 30%'
      THEN 1
      WHEN LOWER(drug) LIKE '%nitrofurantoin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%norfloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%noroxin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ocudox%'
      THEN 1
      WHEN LOWER(drug) LIKE '%ofloxacin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%omnicef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%oracea%'
      THEN 1
      WHEN LOWER(drug) LIKE '%oraxyl%'
      THEN 1
      WHEN LOWER(drug) LIKE '%oxacillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pc pen vk%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pce dispertab%'
      THEN 1
      WHEN LOWER(drug) LIKE '%panixine%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pediazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%penicillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%periostat%'
      THEN 1
      WHEN LOWER(drug) LIKE '%pfizerpen%'
      THEN 1
      WHEN LOWER(drug) LIKE '%piperacillin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tazobactam%'
      THEN 1
      WHEN LOWER(drug) LIKE '%primsol%'
      THEN 1
      WHEN LOWER(drug) LIKE '%proquin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%raniclor%'
      THEN 1
      WHEN LOWER(drug) LIKE '%rifadin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%rifampin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%rocephin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%smz-tmp%'
      THEN 1
      WHEN LOWER(drug) LIKE '%septra%'
      THEN 1
      WHEN LOWER(drug) LIKE '%septra ds%'
      THEN 1
      WHEN LOWER(drug) LIKE '%septra%'
      THEN 1
      WHEN LOWER(drug) LIKE '%solodyn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%spectracef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%streptomycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfadiazine%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfamethoxazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%trimethoprim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfatrim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%sulfisoxazole%'
      THEN 1
      WHEN LOWER(drug) LIKE '%suprax%'
      THEN 1
      WHEN LOWER(drug) LIKE '%synercid%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tazicef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tetracycline%'
      THEN 1
      WHEN LOWER(drug) LIKE '%timentin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%tobramycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%trimethoprim%'
      THEN 1
      WHEN LOWER(drug) LIKE '%unasyn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vancocin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vancomycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vantin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vibativ%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vibra-tabs%'
      THEN 1
      WHEN LOWER(drug) LIKE '%vibramycin%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zinacef%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zithromax%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zosyn%'
      THEN 1
      WHEN LOWER(drug) LIKE '%zyvox%'
      THEN 1
      ELSE 0
    END AS antibiotic
  FROM mimiciv_hosp.prescriptions
  WHERE
    NOT drug_type IN ('BASE')
    AND NOT route IN ('OU', 'OS', 'OD', 'AU', 'AS', 'AD', 'TP')
    AND LOWER(route) NOT LIKE '%ear%'
    AND LOWER(route) NOT LIKE '%eye%'
    AND LOWER(drug) NOT LIKE '%cream%'
    AND LOWER(drug) NOT LIKE '%desensitization%'
    AND LOWER(drug) NOT LIKE '%ophth oint%'
    AND LOWER(drug) NOT LIKE '%gel%'
)
SELECT
  pr.subject_id,
  pr.hadm_id,
  ie.stay_id,
  pr.drug AS antibiotic,
  pr.route,
  pr.starttime,
  pr.stoptime
FROM mimiciv_hosp.prescriptions AS pr
INNER JOIN abx
  ON pr.drug = abx.drug AND pr.route = abx.route
LEFT JOIN mimiciv_icu.icustays AS ie
  ON pr.hadm_id = ie.hadm_id
  AND pr.starttime >= ie.intime
  AND pr.starttime < ie.outtime
WHERE
  abx.antibiotic = 1|'''[1:-1]

FILES['analysis/derived/sql/apsiii.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.apsiii; CREATE TABLE mimiciv_derived.apsiii AS
WITH pa AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    po2 AS pao2,
    ROW_NUMBER() OVER (PARTITION BY ie.stay_id ORDER BY bg.po2 DESC) AS rn
  FROM mimiciv_derived.bg AS bg
  INNER JOIN mimiciv_icu.icustays AS ie
    ON bg.hadm_id = ie.hadm_id
    AND bg.charttime >= ie.intime
    AND bg.charttime < ie.outtime
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  WHERE
    vd.stay_id IS NULL
    AND COALESCE(fio2, fio2_chartevents, 21) < 50
    AND NOT bg.po2 IS NULL
    AND bg.specimen = 'ART.'
), aa AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    bg.aado2,
    ROW_NUMBER() OVER (PARTITION BY ie.stay_id ORDER BY bg.aado2 DESC) AS rn
  FROM mimiciv_derived.bg AS bg
  INNER JOIN mimiciv_icu.icustays AS ie
    ON bg.hadm_id = ie.hadm_id
    AND bg.charttime >= ie.intime
    AND bg.charttime < ie.outtime
  INNER JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  WHERE
    NOT vd.stay_id IS NULL
    AND COALESCE(fio2, fio2_chartevents) >= 50
    AND NOT bg.aado2 IS NULL
    AND bg.specimen = 'ART.'
), acidbase AS (
  SELECT
    ie.stay_id,
    ph,
    pco2 AS paco2,
    CASE
      WHEN ph IS NULL OR pco2 IS NULL
      THEN NULL
      WHEN ph < 7.20
      THEN CASE WHEN pco2 < 50 THEN 12 ELSE 4 END
      WHEN ph < 7.30
      THEN CASE WHEN pco2 < 30 THEN 9 WHEN pco2 < 40 THEN 6 WHEN pco2 < 50 THEN 3 ELSE 2 END
      WHEN ph < 7.35
      THEN CASE WHEN pco2 < 30 THEN 9 WHEN pco2 < 45 THEN 0 ELSE 1 END
      WHEN ph < 7.45
      THEN CASE WHEN pco2 < 30 THEN 5 WHEN pco2 < 45 THEN 0 ELSE 1 END
      WHEN ph < 7.50
      THEN CASE WHEN pco2 < 30 THEN 5 WHEN pco2 < 35 THEN 0 WHEN pco2 < 45 THEN 2 ELSE 12 END
      WHEN ph < 7.60
      THEN CASE WHEN pco2 < 40 THEN 3 ELSE 12 END
      ELSE CASE WHEN pco2 < 25 THEN 0 WHEN pco2 < 40 THEN 3 ELSE 12 END
    END AS acidbase_score
  FROM mimiciv_derived.bg AS bg
  INNER JOIN mimiciv_icu.icustays AS ie
    ON bg.hadm_id = ie.hadm_id
    AND bg.charttime >= ie.intime
    AND bg.charttime < ie.outtime
  WHERE
    NOT ph IS NULL AND NOT pco2 IS NULL AND bg.specimen = 'ART.'
), acidbase_max AS (
  SELECT
    stay_id,
    acidbase_score,
    ph,
    paco2,
    ROW_NUMBER() OVER (PARTITION BY stay_id ORDER BY acidbase_score DESC) AS acidbase_rn
  FROM acidbase
), arf AS (
  SELECT
    ie.stay_id,
    CASE
      WHEN labs.creatinine_max >= 1.5 AND uo.urineoutput < 410 AND icd.ckd = 0
      THEN 1
      ELSE 0
    END AS arf
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN mimiciv_derived.first_day_lab AS labs
    ON ie.stay_id = labs.stay_id
  LEFT JOIN (
    SELECT
      hadm_id,
      MAX(
        CASE
          WHEN icd_version = 9 AND SUBSTRING(icd_code, 1, 4) IN ('5854', '5855', '5856')
          THEN 1
          WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 4) IN ('N184', 'N185', 'N186')
          THEN 1
          ELSE 0
        END
      ) AS ckd
    FROM mimiciv_hosp.diagnoses_icd
    GROUP BY
      hadm_id
  ) AS icd
    ON ie.hadm_id = icd.hadm_id
), vent AS (
  SELECT
    ie.stay_id,
    MAX(CASE WHEN NOT v.stay_id IS NULL THEN 1 ELSE 0 END) AS vent
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.ventilation AS v
    ON ie.stay_id = v.stay_id
    AND v.ventilation_status = 'InvasiveVent'
    AND (
      (
        v.starttime >= ie.intime AND v.starttime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.endtime >= ie.intime AND v.endtime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.starttime <= ie.intime AND v.endtime >= ie.intime + INTERVAL '1' DAY
      )
    )
  GROUP BY
    ie.stay_id
), cohort AS (
  SELECT
    ie.subject_id,
    ie.hadm_id,
    ie.stay_id,
    ie.intime,
    ie.outtime,
    vital.heart_rate_min,
    vital.heart_rate_max,
    vital.mbp_min,
    vital.mbp_max,
    vital.temperature_min,
    vital.temperature_max,
    vital.resp_rate_min,
    vital.resp_rate_max,
    pa.pao2,
    aa.aado2,
    ab.ph,
    ab.paco2,
    ab.acidbase_score,
    labs.hematocrit_min,
    labs.hematocrit_max,
    labs.wbc_min,
    labs.wbc_max,
    labs.creatinine_min,
    labs.creatinine_max,
    labs.bun_min,
    labs.bun_max,
    labs.sodium_min,
    labs.sodium_max,
    labs.albumin_min,
    labs.albumin_max,
    labs.bilirubin_total_min AS bilirubin_min,
    labs.bilirubin_total_max AS bilirubin_max,
    CASE
      WHEN labs.glucose_max IS NULL AND vital.glucose_max IS NULL
      THEN NULL
      WHEN labs.glucose_max IS NULL OR vital.glucose_max > labs.glucose_max
      THEN vital.glucose_max
      WHEN vital.glucose_max IS NULL OR labs.glucose_max > vital.glucose_max
      THEN labs.glucose_max
      ELSE labs.glucose_max
    END AS glucose_max,
    CASE
      WHEN labs.glucose_min IS NULL AND vital.glucose_min IS NULL
      THEN NULL
      WHEN labs.glucose_min IS NULL OR vital.glucose_min < labs.glucose_min
      THEN vital.glucose_min
      WHEN vital.glucose_min IS NULL OR labs.glucose_min < vital.glucose_min
      THEN labs.glucose_min
      ELSE labs.glucose_min
    END AS glucose_min,
    vent.vent,
    uo.urineoutput,
    gcs.gcs_min AS mingcs,
    gcs.gcs_motor,
    gcs.gcs_verbal,
    gcs.gcs_eyes,
    gcs.gcs_unable,
    arf.arf
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_hosp.admissions AS adm
    ON ie.hadm_id = adm.hadm_id
  INNER JOIN mimiciv_hosp.patients AS pat
    ON ie.subject_id = pat.subject_id
  LEFT JOIN pa
    ON ie.stay_id = pa.stay_id AND pa.rn = 1
  LEFT JOIN aa
    ON ie.stay_id = aa.stay_id AND aa.rn = 1
  LEFT JOIN acidbase_max AS ab
    ON ie.stay_id = ab.stay_id AND ab.acidbase_rn = 1
  LEFT JOIN arf
    ON ie.stay_id = arf.stay_id
  LEFT JOIN vent
    ON ie.stay_id = vent.stay_id
  LEFT JOIN mimiciv_derived.first_day_gcs AS gcs
    ON ie.stay_id = gcs.stay_id
  LEFT JOIN mimiciv_derived.first_day_vitalsign AS vital
    ON ie.stay_id = vital.stay_id
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN mimiciv_derived.first_day_lab AS labs
    ON ie.stay_id = labs.stay_id
), score_min AS (
  SELECT
    cohort.subject_id,
    cohort.hadm_id,
    cohort.stay_id,
    CASE
      WHEN heart_rate_min IS NULL
      THEN NULL
      WHEN heart_rate_min < 40
      THEN 8
      WHEN heart_rate_min < 50
      THEN 5
      WHEN heart_rate_min < 100
      THEN 0
      WHEN heart_rate_min < 110
      THEN 1
      WHEN heart_rate_min < 120
      THEN 5
      WHEN heart_rate_min < 140
      THEN 7
      WHEN heart_rate_min < 155
      THEN 13
      WHEN heart_rate_min >= 155
      THEN 17
    END AS hr_score,
    CASE
      WHEN mbp_min IS NULL
      THEN NULL
      WHEN mbp_min < 40
      THEN 23
      WHEN mbp_min < 60
      THEN 15
      WHEN mbp_min < 70
      THEN 7
      WHEN mbp_min < 80
      THEN 6
      WHEN mbp_min < 100
      THEN 0
      WHEN mbp_min < 120
      THEN 4
      WHEN mbp_min < 130
      THEN 7
      WHEN mbp_min < 140
      THEN 9
      WHEN mbp_min >= 140
      THEN 10
    END AS mbp_score,
    CASE
      WHEN temperature_min IS NULL
      THEN NULL
      WHEN temperature_min < 33.0
      THEN 20
      WHEN temperature_min < 33.5
      THEN 16
      WHEN temperature_min < 34.0
      THEN 13
      WHEN temperature_min < 35.0
      THEN 8
      WHEN temperature_min < 36.0
      THEN 2
      WHEN temperature_min < 40.0
      THEN 0
      WHEN temperature_min >= 40.0
      THEN 4
    END AS temp_score,
    CASE
      WHEN resp_rate_min IS NULL
      THEN NULL
      WHEN vent = 1 AND resp_rate_min < 14
      THEN 0
      WHEN resp_rate_min < 6
      THEN 17
      WHEN resp_rate_min < 12
      THEN 8
      WHEN resp_rate_min < 14
      THEN 7
      WHEN resp_rate_min < 25
      THEN 0
      WHEN resp_rate_min < 35
      THEN 6
      WHEN resp_rate_min < 40
      THEN 9
      WHEN resp_rate_min < 50
      THEN 11
      WHEN resp_rate_min >= 50
      THEN 18
    END AS resp_rate_score,
    CASE
      WHEN hematocrit_min IS NULL
      THEN NULL
      WHEN hematocrit_min < 41.0
      THEN 3
      WHEN hematocrit_min < 50.0
      THEN 0
      WHEN hematocrit_min >= 50.0
      THEN 3
    END AS hematocrit_score,
    CASE
      WHEN wbc_min IS NULL
      THEN NULL
      WHEN wbc_min < 1.0
      THEN 19
      WHEN wbc_min < 3.0
      THEN 5
      WHEN wbc_min < 20.0
      THEN 0
      WHEN wbc_min < 25.0
      THEN 1
      WHEN wbc_min >= 25.0
      THEN 5
    END AS wbc_score,
    CASE
      WHEN creatinine_min IS NULL
      THEN NULL
      WHEN arf = 1 AND creatinine_min < 1.5
      THEN 0
      WHEN arf = 1 AND creatinine_min >= 1.5
      THEN 10
      WHEN creatinine_min < 0.5
      THEN 3
      WHEN creatinine_min < 1.5
      THEN 0
      WHEN creatinine_min < 1.95
      THEN 4
      WHEN creatinine_min >= 1.95
      THEN 7
    END AS creatinine_score,
    CASE
      WHEN bun_min IS NULL
      THEN NULL
      WHEN bun_min < 17.0
      THEN 0
      WHEN bun_min < 20.0
      THEN 2
      WHEN bun_min < 40.0
      THEN 7
      WHEN bun_min < 80.0
      THEN 11
      WHEN bun_min >= 80.0
      THEN 12
    END AS bun_score,
    CASE
      WHEN sodium_min IS NULL
      THEN NULL
      WHEN sodium_min < 120
      THEN 3
      WHEN sodium_min < 135
      THEN 2
      WHEN sodium_min < 155
      THEN 0
      WHEN sodium_min >= 155
      THEN 4
    END AS sodium_score,
    CASE
      WHEN albumin_min IS NULL
      THEN NULL
      WHEN albumin_min < 2.0
      THEN 11
      WHEN albumin_min < 2.5
      THEN 6
      WHEN albumin_min < 4.5
      THEN 0
      WHEN albumin_min >= 4.5
      THEN 4
    END AS albumin_score,
    CASE
      WHEN bilirubin_min IS NULL
      THEN NULL
      WHEN bilirubin_min < 2.0
      THEN 0
      WHEN bilirubin_min < 3.0
      THEN 5
      WHEN bilirubin_min < 5.0
      THEN 6
      WHEN bilirubin_min < 8.0
      THEN 8
      WHEN bilirubin_min >= 8.0
      THEN 16
    END AS bilirubin_score,
    CASE
      WHEN glucose_min IS NULL
      THEN NULL
      WHEN glucose_min < 40
      THEN 8
      WHEN glucose_min < 60
      THEN 9
      WHEN glucose_min < 200
      THEN 0
      WHEN glucose_min < 350
      THEN 3
      WHEN glucose_min >= 350
      THEN 5
    END AS glucose_score
  FROM cohort
), score_max AS (
  SELECT
    cohort.subject_id,
    cohort.hadm_id,
    cohort.stay_id,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN heart_rate_max < 40
      THEN 8
      WHEN heart_rate_max < 50
      THEN 5
      WHEN heart_rate_max < 100
      THEN 0
      WHEN heart_rate_max < 110
      THEN 1
      WHEN heart_rate_max < 120
      THEN 5
      WHEN heart_rate_max < 140
      THEN 7
      WHEN heart_rate_max < 155
      THEN 13
      WHEN heart_rate_max >= 155
      THEN 17
    END AS hr_score,
    CASE
      WHEN mbp_max IS NULL
      THEN NULL
      WHEN mbp_max < 40
      THEN 23
      WHEN mbp_max < 60
      THEN 15
      WHEN mbp_max < 70
      THEN 7
      WHEN mbp_max < 80
      THEN 6
      WHEN mbp_max < 100
      THEN 0
      WHEN mbp_max < 120
      THEN 4
      WHEN mbp_max < 130
      THEN 7
      WHEN mbp_max < 140
      THEN 9
      WHEN mbp_max >= 140
      THEN 10
    END AS mbp_score,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN temperature_max < 33.0
      THEN 20
      WHEN temperature_max < 33.5
      THEN 16
      WHEN temperature_max < 34.0
      THEN 13
      WHEN temperature_max < 35.0
      THEN 8
      WHEN temperature_max < 36.0
      THEN 2
      WHEN temperature_max < 40.0
      THEN 0
      WHEN temperature_max >= 40.0
      THEN 4
    END AS temp_score,
    CASE
      WHEN resp_rate_max IS NULL
      THEN NULL
      WHEN vent = 1 AND resp_rate_max < 14
      THEN 0
      WHEN resp_rate_max < 6
      THEN 17
      WHEN resp_rate_max < 12
      THEN 8
      WHEN resp_rate_max < 14
      THEN 7
      WHEN resp_rate_max < 25
      THEN 0
      WHEN resp_rate_max < 35
      THEN 6
      WHEN resp_rate_max < 40
      THEN 9
      WHEN resp_rate_max < 50
      THEN 11
      WHEN resp_rate_max >= 50
      THEN 18
    END AS resp_rate_score,
    CASE
      WHEN hematocrit_max IS NULL
      THEN NULL
      WHEN hematocrit_max < 41.0
      THEN 3
      WHEN hematocrit_max < 50.0
      THEN 0
      WHEN hematocrit_max >= 50.0
      THEN 3
    END AS hematocrit_score,
    CASE
      WHEN wbc_max IS NULL
      THEN NULL
      WHEN wbc_max < 1.0
      THEN 19
      WHEN wbc_max < 3.0
      THEN 5
      WHEN wbc_max < 20.0
      THEN 0
      WHEN wbc_max < 25.0
      THEN 1
      WHEN wbc_max >= 25.0
      THEN 5
    END AS wbc_score,
    CASE
      WHEN creatinine_max IS NULL
      THEN NULL
      WHEN arf = 1 AND creatinine_max < 1.5
      THEN 0
      WHEN arf = 1 AND creatinine_max >= 1.5
      THEN 10
      WHEN creatinine_max < 0.5
      THEN 3
      WHEN creatinine_max < 1.5
      THEN 0
      WHEN creatinine_max < 1.95
      THEN 4
      WHEN creatinine_max >= 1.95
      THEN 7
    END AS creatinine_score,
    CASE
      WHEN bun_max IS NULL
      THEN NULL
      WHEN bun_max < 17.0
      THEN 0
      WHEN bun_max < 20.0
      THEN 2
      WHEN bun_max < 40.0
      THEN 7
      WHEN bun_max < 80.0
      THEN 11
      WHEN bun_max >= 80.0
      THEN 12
    END AS bun_score,
    CASE
      WHEN sodium_max IS NULL
      THEN NULL
      WHEN sodium_max < 120
      THEN 3
      WHEN sodium_max < 135
      THEN 2
      WHEN sodium_max < 155
      THEN 0
      WHEN sodium_max >= 155
      THEN 4
    END AS sodium_score,
    CASE
      WHEN albumin_max IS NULL
      THEN NULL
      WHEN albumin_max < 2.0
      THEN 11
      WHEN albumin_max < 2.5
      THEN 6
      WHEN albumin_max < 4.5
      THEN 0
      WHEN albumin_max >= 4.5
      THEN 4
    END AS albumin_score,
    CASE
      WHEN bilirubin_max IS NULL
      THEN NULL
      WHEN bilirubin_max < 2.0
      THEN 0
      WHEN bilirubin_max < 3.0
      THEN 5
      WHEN bilirubin_max < 5.0
      THEN 6
      WHEN bilirubin_max < 8.0
      THEN 8
      WHEN bilirubin_max >= 8.0
      THEN 16
    END AS bilirubin_score,
    CASE
      WHEN glucose_max IS NULL
      THEN NULL
      WHEN glucose_max < 40
      THEN 8
      WHEN glucose_max < 60
      THEN 9
      WHEN glucose_max < 200
      THEN 0
      WHEN glucose_max < 350
      THEN 3
      WHEN glucose_max >= 350
      THEN 5
    END AS glucose_score
  FROM cohort
), scorecomp AS (
  SELECT
    co.*,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN ABS(heart_rate_max - 75) > ABS(heart_rate_min - 75)
      THEN smax.hr_score
      WHEN ABS(heart_rate_max - 75) < ABS(heart_rate_min - 75)
      THEN smin.hr_score
      WHEN ABS(heart_rate_max - 75) = ABS(heart_rate_min - 75)
      AND smax.hr_score >= smin.hr_score
      THEN smax.hr_score
      WHEN ABS(heart_rate_max - 75) = ABS(heart_rate_min - 75)
      AND smax.hr_score < smin.hr_score
      THEN smin.hr_score
    END AS hr_score,
    CASE
      WHEN mbp_max IS NULL
      THEN NULL
      WHEN ABS(mbp_max - 90) > ABS(mbp_min - 90)
      THEN smax.mbp_score
      WHEN ABS(mbp_max - 90) < ABS(mbp_min - 90)
      THEN smin.mbp_score
      WHEN ABS(mbp_max - 90) = ABS(mbp_min - 90) AND smax.mbp_score >= smin.mbp_score
      THEN smax.mbp_score
      WHEN ABS(mbp_max - 90) = ABS(mbp_min - 90) AND smax.mbp_score < smin.mbp_score
      THEN smin.mbp_score
    END AS mbp_score,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN ABS(temperature_max - 38) > ABS(temperature_min - 38)
      THEN smax.temp_score
      WHEN ABS(temperature_max - 38) < ABS(temperature_min - 38)
      THEN smin.temp_score
      WHEN ABS(temperature_max - 38) = ABS(temperature_min - 38)
      AND smax.temp_score >= smin.temp_score
      THEN smax.temp_score
      WHEN ABS(temperature_max - 38) = ABS(temperature_min - 38)
      AND smax.temp_score < smin.temp_score
      THEN smin.temp_score
    END AS temp_score,
    CASE
      WHEN resp_rate_max IS NULL
      THEN NULL
      WHEN ABS(resp_rate_max - 19) > ABS(resp_rate_min - 19)
      THEN smax.resp_rate_score
      WHEN ABS(resp_rate_max - 19) < ABS(resp_rate_min - 19)
      THEN smin.resp_rate_score
      WHEN ABS(resp_rate_max - 19) = ABS(resp_rate_max - 19)
      AND smax.resp_rate_score >= smin.resp_rate_score
      THEN smax.resp_rate_score
      WHEN ABS(resp_rate_max - 19) = ABS(resp_rate_max - 19)
      AND smax.resp_rate_score < smin.resp_rate_score
      THEN smin.resp_rate_score
    END AS resp_rate_score,
    CASE
      WHEN hematocrit_max IS NULL
      THEN NULL
      WHEN ABS(hematocrit_max - 45.5) > ABS(hematocrit_min - 45.5)
      THEN smax.hematocrit_score
      WHEN ABS(hematocrit_max - 45.5) < ABS(hematocrit_min - 45.5)
      THEN smin.hematocrit_score
      WHEN ABS(hematocrit_max - 45.5) = ABS(hematocrit_max - 45.5)
      AND smax.hematocrit_score >= smin.hematocrit_score
      THEN smax.hematocrit_score
      WHEN ABS(hematocrit_max - 45.5) = ABS(hematocrit_max - 45.5)
      AND smax.hematocrit_score < smin.hematocrit_score
      THEN smin.hematocrit_score
    END AS hematocrit_score,
    CASE
      WHEN wbc_max IS NULL
      THEN NULL
      WHEN ABS(wbc_max - 11.5) > ABS(wbc_min - 11.5)
      THEN smax.wbc_score
      WHEN ABS(wbc_max - 11.5) < ABS(wbc_min - 11.5)
      THEN smin.wbc_score
      WHEN ABS(wbc_max - 11.5) = ABS(wbc_max - 11.5) AND smax.wbc_score >= smin.wbc_score
      THEN smax.wbc_score
      WHEN ABS(wbc_max - 11.5) = ABS(wbc_max - 11.5) AND smax.wbc_score < smin.wbc_score
      THEN smin.wbc_score
    END AS wbc_score,
    CASE
      WHEN creatinine_max IS NULL
      THEN NULL
      WHEN arf = 1
      THEN smax.creatinine_score
      WHEN ABS(creatinine_max - 1) > ABS(creatinine_min - 1)
      THEN smax.creatinine_score
      WHEN ABS(creatinine_max - 1) < ABS(creatinine_min - 1)
      THEN smin.creatinine_score
      WHEN smax.creatinine_score >= smin.creatinine_score
      THEN smax.creatinine_score
      WHEN smax.creatinine_score < smin.creatinine_score
      THEN smin.creatinine_score
    END AS creatinine_score,
    CASE WHEN bun_max IS NULL THEN NULL ELSE smax.bun_score END AS bun_score,
    CASE
      WHEN sodium_max IS NULL
      THEN NULL
      WHEN ABS(sodium_max - 145.5) > ABS(sodium_min - 145.5)
      THEN smax.sodium_score
      WHEN ABS(sodium_max - 145.5) < ABS(sodium_min - 145.5)
      THEN smin.sodium_score
      WHEN ABS(sodium_max - 145.5) = ABS(sodium_max - 145.5)
      AND smax.sodium_score >= smin.sodium_score
      THEN smax.sodium_score
      WHEN ABS(sodium_max - 145.5) = ABS(sodium_max - 145.5)
      AND smax.sodium_score < smin.sodium_score
      THEN smin.sodium_score
    END AS sodium_score,
    CASE
      WHEN albumin_max IS NULL
      THEN NULL
      WHEN ABS(albumin_max - 3.5) > ABS(albumin_min - 3.5)
      THEN smax.albumin_score
      WHEN ABS(albumin_max - 3.5) < ABS(albumin_min - 3.5)
      THEN smin.albumin_score
      WHEN ABS(albumin_max - 3.5) = ABS(albumin_max - 3.5)
      AND smax.albumin_score >= smin.albumin_score
      THEN smax.albumin_score
      WHEN ABS(albumin_max - 3.5) = ABS(albumin_max - 3.5)
      AND smax.albumin_score < smin.albumin_score
      THEN smin.albumin_score
    END AS albumin_score,
    CASE WHEN bilirubin_max IS NULL THEN NULL ELSE smax.bilirubin_score END AS bilirubin_score,
    CASE
      WHEN glucose_max IS NULL
      THEN NULL
      WHEN ABS(glucose_max - 130) > ABS(glucose_min - 130)
      THEN smax.glucose_score
      WHEN ABS(glucose_max - 130) < ABS(glucose_min - 130)
      THEN smin.glucose_score
      WHEN ABS(glucose_max - 130) = ABS(glucose_max - 130)
      AND smax.glucose_score >= smin.glucose_score
      THEN smax.glucose_score
      WHEN ABS(glucose_max - 130) = ABS(glucose_max - 130)
      AND smax.glucose_score < smin.glucose_score
      THEN smin.glucose_score
    END AS glucose_score,
    CASE
      WHEN urineoutput IS NULL
      THEN NULL
      WHEN urineoutput < 400
      THEN 15
      WHEN urineoutput < 600
      THEN 8
      WHEN urineoutput < 900
      THEN 7
      WHEN urineoutput < 1500
      THEN 5
      WHEN urineoutput < 2000
      THEN 4
      WHEN urineoutput < 4000
      THEN 0
      WHEN urineoutput >= 4000
      THEN 1
    END AS uo_score,
    CASE
      WHEN gcs_unable = 1
      THEN 0
      WHEN gcs_eyes = 1
      THEN CASE
        WHEN gcs_verbal = 1 AND gcs_motor IN (1, 2)
        THEN 48
        WHEN gcs_verbal = 1 AND gcs_motor IN (3, 4)
        THEN 33
        WHEN gcs_verbal = 1 AND gcs_motor IN (5, 6)
        THEN 16
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (1, 2)
        THEN 29
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (3, 4)
        THEN 24
        WHEN gcs_verbal IN (2, 3) AND gcs_motor >= 5
        THEN NULL
        WHEN gcs_verbal >= 4
        THEN NULL
      END
      WHEN gcs_eyes > 1
      THEN CASE
        WHEN gcs_verbal = 1 AND gcs_motor IN (1, 2)
        THEN 29
        WHEN gcs_verbal = 1 AND gcs_motor IN (3, 4)
        THEN 24
        WHEN gcs_verbal = 1 AND gcs_motor IN (5, 6)
        THEN 15
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (1, 2)
        THEN 29
        WHEN gcs_verbal IN (2, 3) AND gcs_motor IN (3, 4)
        THEN 24
        WHEN gcs_verbal IN (2, 3) AND gcs_motor = 5
        THEN 13
        WHEN gcs_verbal IN (2, 3) AND gcs_motor = 6
        THEN 10
        WHEN gcs_verbal = 4 AND gcs_motor IN (1, 2, 3, 4)
        THEN 13
        WHEN gcs_verbal = 4 AND gcs_motor = 5
        THEN 8
        WHEN gcs_verbal = 4 AND gcs_motor = 6
        THEN 3
        WHEN gcs_verbal = 5 AND gcs_motor IN (1, 2, 3, 4, 5)
        THEN 3
        WHEN gcs_verbal = 5 AND gcs_motor = 6
        THEN 0
      END
      ELSE NULL
    END AS gcs_score,
    CASE
      WHEN pao2 IS NULL AND aado2 IS NULL
      THEN NULL
      WHEN NOT pao2 IS NULL
      THEN CASE WHEN pao2 < 50 THEN 15 WHEN pao2 < 70 THEN 5 WHEN pao2 < 80 THEN 2 ELSE 0 END
      WHEN NOT aado2 IS NULL
      THEN CASE
        WHEN aado2 < 100
        THEN 0
        WHEN aado2 < 250
        THEN 7
        WHEN aado2 < 350
        THEN 9
        WHEN aado2 < 500
        THEN 11
        WHEN aado2 >= 500
        THEN 14
        ELSE 0
      END
    END AS pao2_aado2_score
  FROM cohort AS co
  LEFT JOIN score_min AS smin
    ON co.stay_id = smin.stay_id
  LEFT JOIN score_max AS smax
    ON co.stay_id = smax.stay_id
), score AS (
  SELECT
    s.*,
    COALESCE(hr_score, 0) + COALESCE(mbp_score, 0) + COALESCE(temp_score, 0) + COALESCE(resp_rate_score, 0) + COALESCE(pao2_aado2_score, 0) + COALESCE(hematocrit_score, 0) + COALESCE(wbc_score, 0) + COALESCE(creatinine_score, 0) + COALESCE(uo_score, 0) + COALESCE(bun_score, 0) + COALESCE(sodium_score, 0) + COALESCE(albumin_score, 0) + COALESCE(bilirubin_score, 0) + COALESCE(glucose_score, 0) + COALESCE(acidbase_score, 0) + COALESCE(gcs_score, 0) AS apsiii
  FROM scorecomp AS s
)
SELECT
  ie.subject_id,
  ie.hadm_id,
  ie.stay_id,
  apsiii,
  1 / (
    1 + EXP(-(
      -4.4360 + 0.04726 * (
        apsiii
      )
    ))
  ) AS apsiii_prob,
  hr_score,
  mbp_score,
  temp_score,
  resp_rate_score,
  pao2_aado2_score,
  hematocrit_score,
  wbc_score,
  creatinine_score,
  uo_score,
  bun_score,
  sodium_score,
  albumin_score,
  bilirubin_score,
  glucose_score,
  acidbase_score,
  gcs_score
FROM mimiciv_icu.icustays AS ie
LEFT JOIN score AS s
  ON ie.stay_id = s.stay_id|'''[1:-1]

FILES['analysis/derived/sql/bg.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.bg; CREATE TABLE mimiciv_derived.bg AS
WITH bg AS (
  SELECT
    MAX(subject_id) AS subject_id,
    MAX(hadm_id) AS hadm_id,
    MAX(charttime) AS charttime,
    MAX(storetime) AS storetime,
    le.specimen_id,
    MAX(CASE WHEN itemid = 52033 THEN value ELSE NULL END) AS specimen,
    MAX(CASE WHEN itemid = 50801 THEN valuenum ELSE NULL END) AS aado2,
    MAX(CASE WHEN itemid = 50802 THEN valuenum ELSE NULL END) AS baseexcess,
    MAX(CASE WHEN itemid = 50803 THEN valuenum ELSE NULL END) AS bicarbonate,
    MAX(CASE WHEN itemid = 50804 THEN valuenum ELSE NULL END) AS totalco2,
    MAX(CASE WHEN itemid = 50805 THEN valuenum ELSE NULL END) AS carboxyhemoglobin,
    MAX(CASE WHEN itemid = 50806 THEN valuenum ELSE NULL END) AS chloride,
    MAX(CASE WHEN itemid = 50808 THEN valuenum ELSE NULL END) AS calcium,
    MAX(CASE WHEN itemid = 50809 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS glucose,
    MAX(CASE WHEN itemid = 50810 AND valuenum <= 100 THEN valuenum ELSE NULL END) AS hematocrit,
    MAX(CASE WHEN itemid = 50811 THEN valuenum ELSE NULL END) AS hemoglobin,
    MAX(CASE WHEN itemid = 50813 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS lactate,
    MAX(CASE WHEN itemid = 50814 THEN valuenum ELSE NULL END) AS methemoglobin,
    MAX(CASE WHEN itemid = 50815 THEN valuenum ELSE NULL END) AS o2flow,
    MAX(
      CASE
        WHEN itemid = 50816
        THEN CASE
          WHEN valuenum > 20 AND valuenum <= 100
          THEN valuenum
          WHEN valuenum > 0.2 AND valuenum <= 1.0
          THEN valuenum * 100.0
          ELSE NULL
        END
        ELSE NULL
      END
    ) AS fio2,
    MAX(CASE WHEN itemid = 50817 AND valuenum <= 100 THEN valuenum ELSE NULL END) AS so2,
    MAX(CASE WHEN itemid = 50818 THEN valuenum ELSE NULL END) AS pco2,
    MAX(CASE WHEN itemid = 50819 THEN valuenum ELSE NULL END) AS peep,
    MAX(CASE WHEN itemid = 50820 THEN valuenum ELSE NULL END) AS ph,
    MAX(CASE WHEN itemid = 50821 THEN valuenum ELSE NULL END) AS po2,
    MAX(CASE WHEN itemid = 50822 THEN valuenum ELSE NULL END) AS potassium,
    MAX(CASE WHEN itemid = 50823 THEN valuenum ELSE NULL END) AS requiredo2,
    MAX(CASE WHEN itemid = 50824 THEN valuenum ELSE NULL END) AS sodium,
    MAX(CASE WHEN itemid = 50825 THEN valuenum ELSE NULL END) AS temperature,
    MAX(CASE WHEN itemid = 50807 THEN value ELSE NULL END) AS comments
  FROM mimiciv_hosp.labevents AS le
  WHERE
    le.itemid IN (
      52033,
      50801,
      50802,
      50803,
      50804,
      50805,
      50806,
      50807,
      50808,
      50809,
      50810,
      50811,
      50813,
      50814,
      50815,
      50816,
      50817,
      50818,
      50819,
      50820,
      50821,
      50822,
      50823,
      50824,
      50825
    )
  GROUP BY
    le.specimen_id
), stg_spo2 AS (
  SELECT
    subject_id,
    charttime,
    AVG(valuenum) AS spo2
  FROM mimiciv_icu.chartevents
  WHERE
    itemid = 220277 AND valuenum > 0 AND valuenum <= 100
  GROUP BY
    subject_id,
    charttime
), stg_fio2 AS (
  SELECT
    subject_id,
    charttime,
    MAX(
      CASE
        WHEN valuenum > 0.2 AND valuenum <= 1
        THEN valuenum * 100
        WHEN valuenum > 1 AND valuenum < 20
        THEN NULL
        WHEN valuenum >= 20 AND valuenum <= 100
        THEN valuenum
        ELSE NULL
      END
    ) AS fio2_chartevents
  FROM mimiciv_icu.chartevents
  WHERE
    itemid = 223835 AND valuenum > 0 AND valuenum <= 100
  GROUP BY
    subject_id,
    charttime
), stg2 AS (
  SELECT
    bg.*,
    ROW_NUMBER() OVER (PARTITION BY bg.specimen_id ORDER BY s1.charttime DESC) AS lastrowspo2,
    s1.spo2
  FROM bg
  LEFT JOIN stg_spo2 AS s1
    ON bg.subject_id = s1.subject_id
    AND s1.charttime BETWEEN bg.charttime - INTERVAL '2' HOUR AND bg.charttime
  WHERE
    NOT bg.po2 IS NULL
), stg3 AS (
  SELECT
    bg.*,
    ROW_NUMBER() OVER (PARTITION BY bg.specimen_id ORDER BY s2.charttime DESC) AS lastrowfio2,
    s2.fio2_chartevents
  FROM stg2 AS bg
  LEFT JOIN stg_fio2 AS s2
    ON bg.subject_id = s2.subject_id
    AND s2.charttime >= bg.charttime - INTERVAL '4' HOUR
    AND s2.charttime <= bg.charttime
    AND s2.fio2_chartevents > 0
  WHERE
    bg.lastrowspo2 = 1
)
SELECT
  stg3.subject_id,
  stg3.hadm_id,
  stg3.charttime,
  specimen,
  so2,
  po2,
  pco2,
  fio2_chartevents,
  fio2,
  aado2,
  ROUND(
    CAST(CASE
      WHEN po2 IS NULL OR pco2 IS NULL
      THEN NULL
      WHEN NOT fio2 IS NULL
      THEN (
        fio2 / 100
      ) * (
        760 - 47
      ) - (
        pco2 / 0.8
      ) - po2
      WHEN NOT fio2_chartevents IS NULL
      THEN (
        fio2_chartevents / 100
      ) * (
        760 - 47
      ) - (
        pco2 / 0.8
      ) - po2
      ELSE NULL
    END AS DECIMAL(38, 9)),
    4
  ) AS aado2_calc,
  CASE
    WHEN po2 IS NULL
    THEN NULL
    WHEN NOT fio2 IS NULL
    THEN 100 * po2 / fio2
    WHEN NOT fio2_chartevents IS NULL
    THEN 100 * po2 / fio2_chartevents
    ELSE NULL
  END AS pao2fio2ratio,
  ph,
  baseexcess,
  bicarbonate,
  totalco2,
  hematocrit,
  hemoglobin,
  carboxyhemoglobin,
  methemoglobin,
  chloride,
  calcium,
  temperature,
  potassium,
  sodium,
  lactate,
  glucose
FROM stg3
WHERE
  lastrowfio2 = 1|'''[1:-1]

FILES['analysis/derived/sql/charlson.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.charlson; CREATE TABLE mimiciv_derived.charlson AS
WITH diag AS (
  SELECT
    hadm_id,
    CASE WHEN icd_version = 9 THEN icd_code ELSE NULL END AS icd9_code,
    CASE WHEN icd_version = 10 THEN icd_code ELSE NULL END AS icd10_code
  FROM mimiciv_hosp.diagnoses_icd
), com AS (
  SELECT
    ad.hadm_id,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('410', '412')
        OR SUBSTRING(icd10_code, 1, 3) IN ('I21', 'I22')
        OR SUBSTRING(icd10_code, 1, 4) = 'I252'
        THEN 1
        ELSE 0
      END
    ) AS myocardial_infarct,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) = '428'
        OR SUBSTRING(icd9_code, 1, 5) IN (
          '39891',
          '40201',
          '40211',
          '40291',
          '40401',
          '40403',
          '40411',
          '40413',
          '40491',
          '40493'
        )
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '4254' AND '4259'
        OR SUBSTRING(icd10_code, 1, 3) IN ('I43', 'I50')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I099',
          'I110',
          'I130',
          'I132',
          'I255',
          'I420',
          'I425',
          'I426',
          'I427',
          'I428',
          'I429',
          'P290'
        )
        THEN 1
        ELSE 0
      END
    ) AS congestive_heart_failure,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('440', '441')
        OR SUBSTRING(icd9_code, 1, 4) IN ('0930', '4373', '4471', '5571', '5579', 'V434')
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '4431' AND '4439'
        OR SUBSTRING(icd10_code, 1, 3) IN ('I70', 'I71')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I731',
          'I738',
          'I739',
          'I771',
          'I790',
          'I792',
          'K551',
          'K558',
          'K559',
          'Z958',
          'Z959'
        )
        THEN 1
        ELSE 0
      END
    ) AS peripheral_vascular_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) BETWEEN '430' AND '438'
        OR SUBSTRING(icd9_code, 1, 5) = '36234'
        OR SUBSTRING(icd10_code, 1, 3) IN ('G45', 'G46')
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'I60' AND 'I69'
        OR SUBSTRING(icd10_code, 1, 4) = 'H340'
        THEN 1
        ELSE 0
      END
    ) AS cerebrovascular_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) = '290'
        OR SUBSTRING(icd9_code, 1, 4) IN ('2941', '3312')
        OR SUBSTRING(icd10_code, 1, 3) IN ('F00', 'F01', 'F02', 'F03', 'G30')
        OR SUBSTRING(icd10_code, 1, 4) IN ('F051', 'G311')
        THEN 1
        ELSE 0
      END
    ) AS dementia,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) BETWEEN '490' AND '505'
        OR SUBSTRING(icd9_code, 1, 4) IN ('4168', '4169', '5064', '5081', '5088')
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'J40' AND 'J47'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'J60' AND 'J67'
        OR SUBSTRING(icd10_code, 1, 4) IN ('I278', 'I279', 'J684', 'J701', 'J703')
        THEN 1
        ELSE 0
      END
    ) AS chronic_pulmonary_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) = '725'
        OR SUBSTRING(icd9_code, 1, 4) IN ('4465', '7100', '7101', '7102', '7103', '7104', '7140', '7141', '7142', '7148')
        OR SUBSTRING(icd10_code, 1, 3) IN ('M05', 'M06', 'M32', 'M33', 'M34')
        OR SUBSTRING(icd10_code, 1, 4) IN ('M315', 'M351', 'M353', 'M360')
        THEN 1
        ELSE 0
      END
    ) AS rheumatic_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('531', '532', '533', '534')
        OR SUBSTRING(icd10_code, 1, 3) IN ('K25', 'K26', 'K27', 'K28')
        THEN 1
        ELSE 0
      END
    ) AS peptic_ulcer_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('570', '571')
        OR SUBSTRING(icd9_code, 1, 4) IN ('0706', '0709', '5733', '5734', '5738', '5739', 'V427')
        OR SUBSTRING(icd9_code, 1, 5) IN ('07022', '07023', '07032', '07033', '07044', '07054')
        OR SUBSTRING(icd10_code, 1, 3) IN ('B18', 'K73', 'K74')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'K700',
          'K701',
          'K702',
          'K703',
          'K709',
          'K713',
          'K714',
          'K715',
          'K717',
          'K760',
          'K762',
          'K763',
          'K764',
          'K768',
          'K769',
          'Z944'
        )
        THEN 1
        ELSE 0
      END
    ) AS mild_liver_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 4) IN ('2500', '2501', '2502', '2503', '2508', '2509')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'E100',
          'E101',
          'E106',
          'E108',
          'E109',
          'E110',
          'E111',
          'E116',
          'E118',
          'E119',
          'E120',
          'E121',
          'E126',
          'E128',
          'E129',
          'E130',
          'E131',
          'E136',
          'E138',
          'E139',
          'E140',
          'E141',
          'E146',
          'E148',
          'E149'
        )
        THEN 1
        ELSE 0
      END
    ) AS diabetes_without_cc,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 4) IN ('2504', '2505', '2506', '2507')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'E102',
          'E103',
          'E104',
          'E105',
          'E107',
          'E112',
          'E113',
          'E114',
          'E115',
          'E117',
          'E122',
          'E123',
          'E124',
          'E125',
          'E127',
          'E132',
          'E133',
          'E134',
          'E135',
          'E137',
          'E142',
          'E143',
          'E144',
          'E145',
          'E147'
        )
        THEN 1
        ELSE 0
      END
    ) AS diabetes_with_cc,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('342', '343')
        OR SUBSTRING(icd9_code, 1, 4) IN ('3341', '3440', '3441', '3442', '3443', '3444', '3445', '3446', '3449')
        OR SUBSTRING(icd10_code, 1, 3) IN ('G81', 'G82')
        OR SUBSTRING(icd10_code, 1, 4) IN ('G041', 'G114', 'G801', 'G802', 'G830', 'G831', 'G832', 'G833', 'G834', 'G839')
        THEN 1
        ELSE 0
      END
    ) AS paraplegia,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('582', '585', '586', 'V56')
        OR SUBSTRING(icd9_code, 1, 4) IN ('5880', 'V420', 'V451')
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '5830' AND '5837'
        OR SUBSTRING(icd9_code, 1, 5) IN ('40301', '40311', '40391', '40402', '40403', '40412', '40413', '40492', '40493')
        OR SUBSTRING(icd10_code, 1, 3) IN ('N18', 'N19')
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I120',
          'I131',
          'N032',
          'N033',
          'N034',
          'N035',
          'N036',
          'N037',
          'N052',
          'N053',
          'N054',
          'N055',
          'N056',
          'N057',
          'N250',
          'Z490',
          'Z491',
          'Z492',
          'Z940',
          'Z992'
        )
        THEN 1
        ELSE 0
      END
    ) AS renal_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) BETWEEN '140' AND '172'
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '1740' AND '1958'
        OR SUBSTRING(icd9_code, 1, 3) BETWEEN '200' AND '208'
        OR SUBSTRING(icd9_code, 1, 4) = '2386'
        OR SUBSTRING(icd10_code, 1, 3) IN ('C43', 'C88')
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C00' AND 'C26'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C30' AND 'C34'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C37' AND 'C41'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C45' AND 'C58'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C60' AND 'C76'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C81' AND 'C85'
        OR SUBSTRING(icd10_code, 1, 3) BETWEEN 'C90' AND 'C97'
        THEN 1
        ELSE 0
      END
    ) AS malignant_cancer,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 4) IN ('4560', '4561', '4562')
        OR SUBSTRING(icd9_code, 1, 4) BETWEEN '5722' AND '5728'
        OR SUBSTRING(icd10_code, 1, 4) IN (
          'I850',
          'I859',
          'I864',
          'I982',
          'K704',
          'K711',
          'K721',
          'K729',
          'K765',
          'K766',
          'K767'
        )
        THEN 1
        ELSE 0
      END
    ) AS severe_liver_disease,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('196', '197', '198', '199')
        OR SUBSTRING(icd10_code, 1, 3) IN ('C77', 'C78', 'C79', 'C80')
        THEN 1
        ELSE 0
      END
    ) AS metastatic_solid_tumor,
    MAX(
      CASE
        WHEN SUBSTRING(icd9_code, 1, 3) IN ('042', '043', '044')
        OR SUBSTRING(icd10_code, 1, 3) IN ('B20', 'B21', 'B22', 'B24')
        THEN 1
        ELSE 0
      END
    ) AS aids
  FROM mimiciv_hosp.admissions AS ad
  LEFT JOIN diag
    ON ad.hadm_id = diag.hadm_id
  GROUP BY
    ad.hadm_id
), ag AS (
  SELECT
    hadm_id,
    age,
    CASE
      WHEN age < 50
      THEN 0
      WHEN age < 60
      THEN 1
      WHEN age < 70
      THEN 2
      WHEN age < 80
      THEN 3
      ELSE 4
    END AS age_score
  FROM mimiciv_derived.age
)
SELECT
  ad.subject_id,
  ad.hadm_id,
  ag.age_score,
  myocardial_infarct,
  congestive_heart_failure,
  peripheral_vascular_disease,
  cerebrovascular_disease,
  dementia,
  chronic_pulmonary_disease,
  rheumatic_disease,
  peptic_ulcer_disease,
  mild_liver_disease,
  diabetes_without_cc,
  diabetes_with_cc,
  paraplegia,
  renal_disease,
  malignant_cancer,
  severe_liver_disease,
  metastatic_solid_tumor,
  aids,
  age_score + myocardial_infarct + congestive_heart_failure + peripheral_vascular_disease + cerebrovascular_disease + dementia + chronic_pulmonary_disease + rheumatic_disease + peptic_ulcer_disease + CASE
    WHEN mild_liver_disease IS NULL OR (
      3 * severe_liver_disease
    ) IS NULL
    THEN NULL
    ELSE GREATEST(mild_liver_disease, 3 * severe_liver_disease)
  END + CASE
    WHEN (
      2 * diabetes_with_cc
    ) IS NULL OR diabetes_without_cc IS NULL
    THEN NULL
    ELSE GREATEST(2 * diabetes_with_cc, diabetes_without_cc)
  END + CASE
    WHEN (
      2 * malignant_cancer
    ) IS NULL OR (
      6 * metastatic_solid_tumor
    ) IS NULL
    THEN NULL
    ELSE GREATEST(2 * malignant_cancer, 6 * metastatic_solid_tumor)
  END + 2 * paraplegia + 2 * renal_disease + 6 * aids AS charlson_comorbidity_index
FROM mimiciv_hosp.admissions AS ad
LEFT JOIN com
  ON ad.hadm_id = com.hadm_id
LEFT JOIN ag
  ON com.hadm_id = ag.hadm_id|'''[1:-1]

FILES['analysis/derived/sql/chemistry.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.chemistry; CREATE TABLE mimiciv_derived.chemistry AS
SELECT
  MAX(subject_id) AS subject_id,
  MAX(hadm_id) AS hadm_id,
  MAX(charttime) AS charttime,
  le.specimen_id,
  MAX(CASE WHEN itemid = 50862 AND valuenum <= 10 THEN valuenum ELSE NULL END) AS albumin,
  MAX(CASE WHEN itemid = 50930 AND valuenum <= 10 THEN valuenum ELSE NULL END) AS globulin,
  MAX(CASE WHEN itemid = 50976 AND valuenum <= 20 THEN valuenum ELSE NULL END) AS total_protein,
  MAX(CASE WHEN itemid = 50868 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS aniongap,
  MAX(CASE WHEN itemid = 50882 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS bicarbonate,
  MAX(CASE WHEN itemid = 51006 AND valuenum <= 300 THEN valuenum ELSE NULL END) AS bun,
  MAX(CASE WHEN itemid = 50893 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS calcium,
  MAX(CASE WHEN itemid = 50902 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS chloride,
  MAX(CASE WHEN itemid = 50912 AND valuenum <= 150 THEN valuenum ELSE NULL END) AS creatinine,
  MAX(CASE WHEN itemid = 50931 AND valuenum <= 10000 THEN valuenum ELSE NULL END) AS glucose,
  MAX(CASE WHEN itemid = 50983 AND valuenum <= 200 THEN valuenum ELSE NULL END) AS sodium,
  MAX(CASE WHEN itemid = 50971 AND valuenum <= 30 THEN valuenum ELSE NULL END) AS potassium
FROM mimiciv_hosp.labevents AS le
WHERE
  le.itemid IN (
    50862,
    50930,
    50976,
    50868,
    50882,
    50893,
    50912,
    50902,
    50931,
    50971,
    50983,
    51006
  )
  AND NOT valuenum IS NULL
  AND (
    valuenum > 0 OR itemid = 50868
  )
GROUP BY
  le.specimen_id|'''[1:-1]

FILES['analysis/derived/sql/complete_blood_count.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.complete_blood_count; CREATE TABLE mimiciv_derived.complete_blood_count AS
SELECT
  MAX(subject_id) AS subject_id,
  MAX(hadm_id) AS hadm_id,
  MAX(charttime) AS charttime,
  le.specimen_id,
  MAX(CASE WHEN itemid = 51221 THEN valuenum ELSE NULL END) AS hematocrit,
  MAX(CASE WHEN itemid = 51222 THEN valuenum ELSE NULL END) AS hemoglobin,
  MAX(CASE WHEN itemid = 51248 THEN valuenum ELSE NULL END) AS mch,
  MAX(CASE WHEN itemid = 51249 THEN valuenum ELSE NULL END) AS mchc,
  MAX(CASE WHEN itemid = 51250 THEN valuenum ELSE NULL END) AS mcv,
  MAX(CASE WHEN itemid = 51265 THEN valuenum ELSE NULL END) AS platelet,
  MAX(CASE WHEN itemid = 51279 THEN valuenum ELSE NULL END) AS rbc,
  MAX(CASE WHEN itemid = 51277 THEN valuenum ELSE NULL END) AS rdw,
  MAX(CASE WHEN itemid = 52159 THEN valuenum ELSE NULL END) AS rdwsd,
  MAX(CASE WHEN itemid = 51301 THEN valuenum ELSE NULL END) AS wbc
FROM mimiciv_hosp.labevents AS le
WHERE
  le.itemid IN (51221, 51222, 51248, 51249, 51250, 51265, 51279, 51277, 52159, 51301)
  AND NOT valuenum IS NULL
  AND valuenum > 0
GROUP BY
  le.specimen_id|'''[1:-1]

FILES['analysis/derived/sql/dobutamine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.dobutamine; CREATE TABLE mimiciv_derived.dobutamine AS
SELECT
  stay_id,
  linkorderid,
  rate AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221653|'''[1:-1]

FILES['analysis/derived/sql/dopamine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.dopamine; CREATE TABLE mimiciv_derived.dopamine AS
SELECT
  stay_id,
  linkorderid,
  rate AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221662|'''[1:-1]

FILES['analysis/derived/sql/enzyme.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.enzyme; CREATE TABLE mimiciv_derived.enzyme AS
SELECT
  MAX(subject_id) AS subject_id,
  MAX(hadm_id) AS hadm_id,
  MAX(charttime) AS charttime,
  le.specimen_id,
  MAX(CASE WHEN itemid = 50861 THEN valuenum ELSE NULL END) AS alt,
  MAX(CASE WHEN itemid = 50863 THEN valuenum ELSE NULL END) AS alp,
  MAX(CASE WHEN itemid = 50878 THEN valuenum ELSE NULL END) AS ast,
  MAX(CASE WHEN itemid = 50867 THEN valuenum ELSE NULL END) AS amylase,
  MAX(CASE WHEN itemid = 50885 THEN valuenum ELSE NULL END) AS bilirubin_total,
  MAX(CASE WHEN itemid = 50883 THEN valuenum ELSE NULL END) AS bilirubin_direct,
  MAX(CASE WHEN itemid = 50884 THEN valuenum ELSE NULL END) AS bilirubin_indirect,
  MAX(CASE WHEN itemid = 50910 THEN valuenum ELSE NULL END) AS ck_cpk,
  MAX(CASE WHEN itemid = 50911 THEN valuenum ELSE NULL END) AS ck_mb,
  MAX(CASE WHEN itemid = 50927 THEN valuenum ELSE NULL END) AS ggt,
  MAX(CASE WHEN itemid = 50954 THEN valuenum ELSE NULL END) AS ld_ldh
FROM mimiciv_hosp.labevents AS le
WHERE
  le.itemid IN (50861, 50863, 50878, 50867, 50885, 50884, 50883, 50910, 50911, 50927, 50954)
  AND NOT valuenum IS NULL
  AND valuenum > 0
GROUP BY
  le.specimen_id|'''[1:-1]

FILES['analysis/derived/sql/epinephrine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.epinephrine; CREATE TABLE mimiciv_derived.epinephrine AS
SELECT
  stay_id,
  linkorderid,
  rate AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221289|'''[1:-1]

FILES['analysis/derived/sql/first_day_gcs.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_gcs; CREATE TABLE mimiciv_derived.first_day_gcs AS
WITH gcs_final AS (
  SELECT
    ie.subject_id,
    ie.stay_id,
    g.gcs,
    g.gcs_motor,
    g.gcs_verbal,
    g.gcs_eyes,
    g.gcs_unable,
    ROW_NUMBER() OVER (PARTITION BY g.stay_id ORDER BY g.gcs ASC, g.charttime DESC) AS gcs_seq
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.gcs AS g
    ON ie.stay_id = g.stay_id
    AND g.charttime >= ie.intime - INTERVAL '6' HOUR
    AND g.charttime <= ie.intime + INTERVAL '1' DAY
)
SELECT
  ie.subject_id,
  ie.stay_id,
  gcs AS gcs_min,
  gcs_motor,
  gcs_verbal,
  gcs_eyes,
  gcs_unable
FROM mimiciv_icu.icustays AS ie
LEFT JOIN gcs_final AS gs
  ON ie.stay_id = gs.stay_id AND gs.gcs_seq = 1|'''[1:-1]

FILES['analysis/derived/sql/first_day_lab.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_lab; CREATE TABLE mimiciv_derived.first_day_lab AS
WITH cbc AS (
  SELECT
    ie.stay_id,
    MIN(hematocrit) AS hematocrit_min,
    MAX(hematocrit) AS hematocrit_max,
    MIN(hemoglobin) AS hemoglobin_min,
    MAX(hemoglobin) AS hemoglobin_max,
    MIN(platelet) AS platelets_min,
    MAX(platelet) AS platelets_max,
    MIN(wbc) AS wbc_min,
    MAX(wbc) AS wbc_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.complete_blood_count AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), chem AS (
  SELECT
    ie.stay_id,
    MIN(albumin) AS albumin_min,
    MAX(albumin) AS albumin_max,
    MIN(globulin) AS globulin_min,
    MAX(globulin) AS globulin_max,
    MIN(total_protein) AS total_protein_min,
    MAX(total_protein) AS total_protein_max,
    MIN(aniongap) AS aniongap_min,
    MAX(aniongap) AS aniongap_max,
    MIN(bicarbonate) AS bicarbonate_min,
    MAX(bicarbonate) AS bicarbonate_max,
    MIN(bun) AS bun_min,
    MAX(bun) AS bun_max,
    MIN(calcium) AS calcium_min,
    MAX(calcium) AS calcium_max,
    MIN(chloride) AS chloride_min,
    MAX(chloride) AS chloride_max,
    MIN(creatinine) AS creatinine_min,
    MAX(creatinine) AS creatinine_max,
    MIN(glucose) AS glucose_min,
    MAX(glucose) AS glucose_max,
    MIN(sodium) AS sodium_min,
    MAX(sodium) AS sodium_max,
    MIN(potassium) AS potassium_min,
    MAX(potassium) AS potassium_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.chemistry AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), diff AS (
  SELECT
    ie.stay_id,
    MIN(basophils_abs) AS abs_basophils_min,
    MAX(basophils_abs) AS abs_basophils_max,
    MIN(eosinophils_abs) AS abs_eosinophils_min,
    MAX(eosinophils_abs) AS abs_eosinophils_max,
    MIN(lymphocytes_abs) AS abs_lymphocytes_min,
    MAX(lymphocytes_abs) AS abs_lymphocytes_max,
    MIN(monocytes_abs) AS abs_monocytes_min,
    MAX(monocytes_abs) AS abs_monocytes_max,
    MIN(neutrophils_abs) AS abs_neutrophils_min,
    MAX(neutrophils_abs) AS abs_neutrophils_max,
    MIN(atypical_lymphocytes) AS atyps_min,
    MAX(atypical_lymphocytes) AS atyps_max,
    MIN(bands) AS bands_min,
    MAX(bands) AS bands_max,
    MIN(immature_granulocytes) AS imm_granulocytes_min,
    MAX(immature_granulocytes) AS imm_granulocytes_max,
    MIN(metamyelocytes) AS metas_min,
    MAX(metamyelocytes) AS metas_max,
    MIN(nrbc) AS nrbc_min,
    MAX(nrbc) AS nrbc_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.blood_differential AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), coag AS (
  SELECT
    ie.stay_id,
    MIN(d_dimer) AS d_dimer_min,
    MAX(d_dimer) AS d_dimer_max,
    MIN(fibrinogen) AS fibrinogen_min,
    MAX(fibrinogen) AS fibrinogen_max,
    MIN(thrombin) AS thrombin_min,
    MAX(thrombin) AS thrombin_max,
    MIN(inr) AS inr_min,
    MAX(inr) AS inr_max,
    MIN(pt) AS pt_min,
    MAX(pt) AS pt_max,
    MIN(ptt) AS ptt_min,
    MAX(ptt) AS ptt_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.coagulation AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), enz AS (
  SELECT
    ie.stay_id,
    MIN(alt) AS alt_min,
    MAX(alt) AS alt_max,
    MIN(alp) AS alp_min,
    MAX(alp) AS alp_max,
    MIN(ast) AS ast_min,
    MAX(ast) AS ast_max,
    MIN(amylase) AS amylase_min,
    MAX(amylase) AS amylase_max,
    MIN(bilirubin_total) AS bilirubin_total_min,
    MAX(bilirubin_total) AS bilirubin_total_max,
    MIN(bilirubin_direct) AS bilirubin_direct_min,
    MAX(bilirubin_direct) AS bilirubin_direct_max,
    MIN(bilirubin_indirect) AS bilirubin_indirect_min,
    MAX(bilirubin_indirect) AS bilirubin_indirect_max,
    MIN(ck_cpk) AS ck_cpk_min,
    MAX(ck_cpk) AS ck_cpk_max,
    MIN(ck_mb) AS ck_mb_min,
    MAX(ck_mb) AS ck_mb_max,
    MIN(ggt) AS ggt_min,
    MAX(ggt) AS ggt_max,
    MIN(ld_ldh) AS ld_ldh_min,
    MAX(ld_ldh) AS ld_ldh_max
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.enzyme AS le
    ON le.subject_id = ie.subject_id
    AND le.charttime >= ie.intime - INTERVAL '6' HOUR
    AND le.charttime <= ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
)
SELECT
  ie.subject_id,
  ie.stay_id,
  hematocrit_min,
  hematocrit_max,
  hemoglobin_min,
  hemoglobin_max,
  platelets_min,
  platelets_max,
  wbc_min,
  wbc_max,
  albumin_min,
  albumin_max,
  globulin_min,
  globulin_max,
  total_protein_min,
  total_protein_max,
  aniongap_min,
  aniongap_max,
  bicarbonate_min,
  bicarbonate_max,
  bun_min,
  bun_max,
  calcium_min,
  calcium_max,
  chloride_min,
  chloride_max,
  creatinine_min,
  creatinine_max,
  glucose_min,
  glucose_max,
  sodium_min,
  sodium_max,
  potassium_min,
  potassium_max,
  abs_basophils_min,
  abs_basophils_max,
  abs_eosinophils_min,
  abs_eosinophils_max,
  abs_lymphocytes_min,
  abs_lymphocytes_max,
  abs_monocytes_min,
  abs_monocytes_max,
  abs_neutrophils_min,
  abs_neutrophils_max,
  atyps_min,
  atyps_max,
  bands_min,
  bands_max,
  imm_granulocytes_min,
  imm_granulocytes_max,
  metas_min,
  metas_max,
  nrbc_min,
  nrbc_max,
  d_dimer_min,
  d_dimer_max,
  fibrinogen_min,
  fibrinogen_max,
  thrombin_min,
  thrombin_max,
  inr_min,
  inr_max,
  pt_min,
  pt_max,
  ptt_min,
  ptt_max,
  alt_min,
  alt_max,
  alp_min,
  alp_max,
  ast_min,
  ast_max,
  amylase_min,
  amylase_max,
  bilirubin_total_min,
  bilirubin_total_max,
  bilirubin_direct_min,
  bilirubin_direct_max,
  bilirubin_indirect_min,
  bilirubin_indirect_max,
  ck_cpk_min,
  ck_cpk_max,
  ck_mb_min,
  ck_mb_max,
  ggt_min,
  ggt_max,
  ld_ldh_min,
  ld_ldh_max
FROM mimiciv_icu.icustays AS ie
LEFT JOIN cbc
  ON ie.stay_id = cbc.stay_id
LEFT JOIN chem
  ON ie.stay_id = chem.stay_id
LEFT JOIN diff
  ON ie.stay_id = diff.stay_id
LEFT JOIN coag
  ON ie.stay_id = coag.stay_id
LEFT JOIN enz
  ON ie.stay_id = enz.stay_id|'''[1:-1]

FILES['analysis/derived/sql/first_day_sofa.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_sofa; CREATE TABLE mimiciv_derived.first_day_sofa AS
WITH vaso_stg AS (
  SELECT
    ie.stay_id,
    'norepinephrine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.norepinephrine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
  UNION ALL
  SELECT
    ie.stay_id,
    'epinephrine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.epinephrine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
  UNION ALL
  SELECT
    ie.stay_id,
    'dobutamine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.dobutamine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
  UNION ALL
  SELECT
    ie.stay_id,
    'dopamine' AS treatment,
    vaso_rate AS rate
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.dopamine AS mv
    ON ie.stay_id = mv.stay_id
    AND mv.starttime >= ie.intime - INTERVAL '6' HOUR
    AND mv.starttime <= ie.intime + INTERVAL '1' DAY
), vaso_mv AS (
  SELECT
    ie.stay_id,
    MAX(CASE WHEN treatment = 'norepinephrine' THEN rate ELSE NULL END) AS rate_norepinephrine,
    MAX(CASE WHEN treatment = 'epinephrine' THEN rate ELSE NULL END) AS rate_epinephrine,
    MAX(CASE WHEN treatment = 'dopamine' THEN rate ELSE NULL END) AS rate_dopamine,
    MAX(CASE WHEN treatment = 'dobutamine' THEN rate ELSE NULL END) AS rate_dobutamine
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN vaso_stg AS v
    ON ie.stay_id = v.stay_id
  GROUP BY
    ie.stay_id
), pafi1 AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    bg.pao2fio2ratio,
    CASE WHEN NOT vd.stay_id IS NULL THEN 1 ELSE 0 END AS isvent
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.bg AS bg
    ON ie.subject_id = bg.subject_id
    AND bg.charttime >= ie.intime - INTERVAL '6' HOUR
    AND bg.charttime <= ie.intime + INTERVAL '1' DAY
    AND bg.specimen = 'ART.'
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
), pafi2 AS (
  SELECT
    stay_id,
    MIN(CASE WHEN isvent = 0 THEN pao2fio2ratio ELSE NULL END) AS pao2fio2_novent_min,
    MIN(CASE WHEN isvent = 1 THEN pao2fio2ratio ELSE NULL END) AS pao2fio2_vent_min
  FROM pafi1
  GROUP BY
    stay_id
), scorecomp AS (
  SELECT
    ie.stay_id,
    v.mbp_min,
    mv.rate_norepinephrine,
    mv.rate_epinephrine,
    mv.rate_dopamine,
    mv.rate_dobutamine,
    l.creatinine_max,
    l.bilirubin_total_max AS bilirubin_max,
    l.platelets_min AS platelet_min,
    pf.pao2fio2_novent_min,
    pf.pao2fio2_vent_min,
    uo.urineoutput,
    gcs.gcs_min
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN vaso_mv AS mv
    ON ie.stay_id = mv.stay_id
  LEFT JOIN pafi2 AS pf
    ON ie.stay_id = pf.stay_id
  LEFT JOIN mimiciv_derived.first_day_vitalsign AS v
    ON ie.stay_id = v.stay_id
  LEFT JOIN mimiciv_derived.first_day_lab AS l
    ON ie.stay_id = l.stay_id
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN mimiciv_derived.first_day_gcs AS gcs
    ON ie.stay_id = gcs.stay_id
), scorecalc AS (
  SELECT
    stay_id,
    CASE
      WHEN pao2fio2_vent_min < 100
      THEN 4
      WHEN pao2fio2_vent_min < 200
      THEN 3
      WHEN pao2fio2_novent_min < 300
      THEN 2
      WHEN pao2fio2_novent_min < 400
      THEN 1
      WHEN COALESCE(pao2fio2_vent_min, pao2fio2_novent_min) IS NULL
      THEN NULL
      ELSE 0
    END AS respiration,
    CASE
      WHEN platelet_min < 20
      THEN 4
      WHEN platelet_min < 50
      THEN 3
      WHEN platelet_min < 100
      THEN 2
      WHEN platelet_min < 150
      THEN 1
      WHEN platelet_min IS NULL
      THEN NULL
      ELSE 0
    END AS coagulation,
    CASE
      WHEN bilirubin_max >= 12.0
      THEN 4
      WHEN bilirubin_max >= 6.0
      THEN 3
      WHEN bilirubin_max >= 2.0
      THEN 2
      WHEN bilirubin_max >= 1.2
      THEN 1
      WHEN bilirubin_max IS NULL
      THEN NULL
      ELSE 0
    END AS liver,
    CASE
      WHEN rate_dopamine > 15 OR rate_epinephrine > 0.1 OR rate_norepinephrine > 0.1
      THEN 4
      WHEN rate_dopamine > 5 OR rate_epinephrine <= 0.1 OR rate_norepinephrine <= 0.1
      THEN 3
      WHEN rate_dopamine > 0 OR rate_dobutamine > 0
      THEN 2
      WHEN mbp_min < 70
      THEN 1
      WHEN COALESCE(mbp_min, rate_dopamine, rate_dobutamine, rate_epinephrine, rate_norepinephrine) IS NULL
      THEN NULL
      ELSE 0
    END AS cardiovascular,
    CASE
      WHEN (
        gcs_min >= 13 AND gcs_min <= 14
      )
      THEN 1
      WHEN (
        gcs_min >= 10 AND gcs_min <= 12
      )
      THEN 2
      WHEN (
        gcs_min >= 6 AND gcs_min <= 9
      )
      THEN 3
      WHEN gcs_min < 6
      THEN 4
      WHEN gcs_min IS NULL
      THEN NULL
      ELSE 0
    END AS cns,
    CASE
      WHEN (
        creatinine_max >= 5.0
      )
      THEN 4
      WHEN urineoutput < 200
      THEN 4
      WHEN (
        creatinine_max >= 3.5 AND creatinine_max < 5.0
      )
      THEN 3
      WHEN urineoutput < 500
      THEN 3
      WHEN (
        creatinine_max >= 2.0 AND creatinine_max < 3.5
      )
      THEN 2
      WHEN (
        creatinine_max >= 1.2 AND creatinine_max < 2.0
      )
      THEN 1
      WHEN COALESCE(urineoutput, creatinine_max) IS NULL
      THEN NULL
      ELSE 0
    END AS renal
  FROM scorecomp
)
SELECT
  ie.subject_id,
  ie.hadm_id,
  ie.stay_id,
  COALESCE(respiration, 0) + COALESCE(coagulation, 0) + COALESCE(liver, 0) + COALESCE(cardiovascular, 0) + COALESCE(cns, 0) + COALESCE(renal, 0) AS sofa,
  respiration,
  coagulation,
  liver,
  cardiovascular,
  cns,
  renal
FROM mimiciv_icu.icustays AS ie
LEFT JOIN scorecalc AS s
  ON ie.stay_id = s.stay_id|'''[1:-1]

FILES['analysis/derived/sql/first_day_urine_output.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_urine_output; CREATE TABLE mimiciv_derived.first_day_urine_output AS
SELECT
  ie.subject_id,
  ie.stay_id,
  SUM(urineoutput) AS urineoutput
FROM mimiciv_icu.icustays AS ie
LEFT JOIN mimiciv_derived.urine_output AS uo
  ON ie.stay_id = uo.stay_id
  AND uo.charttime >= ie.intime
  AND uo.charttime <= ie.intime + INTERVAL '1' DAY
GROUP BY
  ie.subject_id,
  ie.stay_id|'''[1:-1]

FILES['analysis/derived/sql/first_day_vitalsign.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.first_day_vitalsign; CREATE TABLE mimiciv_derived.first_day_vitalsign AS
SELECT
  ie.subject_id,
  ie.stay_id,
  MIN(heart_rate) AS heart_rate_min,
  MAX(heart_rate) AS heart_rate_max,
  AVG(heart_rate) AS heart_rate_mean,
  MIN(sbp) AS sbp_min,
  MAX(sbp) AS sbp_max,
  AVG(sbp) AS sbp_mean,
  MIN(dbp) AS dbp_min,
  MAX(dbp) AS dbp_max,
  AVG(dbp) AS dbp_mean,
  MIN(mbp) AS mbp_min,
  MAX(mbp) AS mbp_max,
  AVG(mbp) AS mbp_mean,
  MIN(resp_rate) AS resp_rate_min,
  MAX(resp_rate) AS resp_rate_max,
  AVG(resp_rate) AS resp_rate_mean,
  MIN(temperature) AS temperature_min,
  MAX(temperature) AS temperature_max,
  AVG(temperature) AS temperature_mean,
  MIN(spo2) AS spo2_min,
  MAX(spo2) AS spo2_max,
  AVG(spo2) AS spo2_mean,
  MIN(glucose) AS glucose_min,
  MAX(glucose) AS glucose_max,
  AVG(glucose) AS glucose_mean
FROM mimiciv_icu.icustays AS ie
LEFT JOIN mimiciv_derived.vitalsign AS ce
  ON ie.stay_id = ce.stay_id
  AND ce.charttime >= ie.intime - INTERVAL '6' HOUR
  AND ce.charttime <= ie.intime + INTERVAL '1' DAY
GROUP BY
  ie.subject_id,
  ie.stay_id|'''[1:-1]

FILES['analysis/derived/sql/gcs.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.gcs; CREATE TABLE mimiciv_derived.gcs AS
WITH base AS (
  SELECT
    subject_id,
    ce.stay_id,
    ce.charttime,
    MAX(CASE WHEN ce.itemid = 223901 THEN ce.valuenum ELSE NULL END) AS gcsmotor,
    MAX(
      CASE
        WHEN ce.itemid = 223900 AND ce.value = 'No Response-ETT'
        THEN 0
        WHEN ce.itemid = 223900
        THEN ce.valuenum
        ELSE NULL
      END
    ) AS gcsverbal,
    MAX(CASE WHEN ce.itemid = 220739 THEN ce.valuenum ELSE NULL END) AS gcseyes,
    MAX(CASE WHEN ce.itemid = 223900 AND ce.value = 'No Response-ETT' THEN 1 ELSE 0 END) AS endotrachflag,
    ROW_NUMBER() OVER (PARTITION BY ce.stay_id ORDER BY ce.charttime ASC NULLS FIRST) AS rn
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    ce.itemid IN (223900, 223901, 220739)
  GROUP BY
    ce.subject_id,
    ce.stay_id,
    ce.charttime
), gcs AS (
  SELECT
    b.*,
    b2.gcsverbal AS gcsverbalprev,
    b2.gcsmotor AS gcsmotorprev,
    b2.gcseyes AS gcseyesprev,
    CASE
      WHEN b.gcsverbal = 0
      THEN 15
      WHEN b.gcsverbal IS NULL AND b2.gcsverbal = 0
      THEN 15
      WHEN b2.gcsverbal = 0
      THEN COALESCE(b.gcsmotor, 6) + COALESCE(b.gcsverbal, 5) + COALESCE(b.gcseyes, 4)
      ELSE COALESCE(b.gcsmotor, COALESCE(b2.gcsmotor, 6)) + COALESCE(b.gcsverbal, COALESCE(b2.gcsverbal, 5)) + COALESCE(b.gcseyes, COALESCE(b2.gcseyes, 4))
    END AS gcs
  FROM base AS b
  LEFT JOIN base AS b2
    ON b.stay_id = b2.stay_id
    AND b.rn = b2.rn + 1
    AND b2.charttime > b.charttime - INTERVAL '6' HOUR
), gcs_stg AS (
  SELECT
    subject_id,
    gs.stay_id,
    gs.charttime,
    gcs,
    COALESCE(gcsmotor, gcsmotorprev) AS gcsmotor,
    COALESCE(gcsverbal, gcsverbalprev) AS gcsverbal,
    COALESCE(gcseyes, gcseyesprev) AS gcseyes,
    CASE WHEN COALESCE(gcsmotor, gcsmotorprev) IS NULL THEN 0 ELSE 1 END + CASE WHEN COALESCE(gcsverbal, gcsverbalprev) IS NULL THEN 0 ELSE 1 END + CASE WHEN COALESCE(gcseyes, gcseyesprev) IS NULL THEN 0 ELSE 1 END AS components_measured,
    endotrachflag
  FROM gcs AS gs
)
SELECT
  gs.subject_id,
  gs.stay_id,
  gs.charttime,
  gcs,
  gcsmotor AS gcs_motor,
  gcsverbal AS gcs_verbal,
  gcseyes AS gcs_eyes,
  endotrachflag AS gcs_unable
FROM gcs_stg AS gs|'''[1:-1]

FILES['analysis/derived/sql/icustay_hourly.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.icustay_hourly; CREATE TABLE mimiciv_derived.icustay_hourly AS
WITH all_hours AS (
  SELECT
    it.stay_id,
    CASE
      WHEN DATE_TRUNC('HOUR', CAST(it.intime_hr AS TIMESTAMP)) = it.intime_hr
      THEN it.intime_hr
      ELSE DATE_TRUNC('HOUR', CAST(it.intime_hr AS TIMESTAMP)) + INTERVAL '1' HOUR
    END AS endtime,
    GENERATE_SERIES(-24, CAST(CEIL(DATE_DIFF('HOUR', it.intime_hr, it.outtime_hr)) AS INT)) AS hrs
  FROM mimiciv_derived.icustay_times AS it
)
SELECT
  stay_id,
  CAST(hr_unnested AS BIGINT) AS hr,
  endtime + INTERVAL (CAST(hr_unnested AS BIGINT)) HOUR AS endtime
FROM all_hours
CROSS JOIN UNNEST(all_hours.hrs) AS _t0(hr_unnested)|'''[1:-1]

FILES['analysis/derived/sql/icustay_times.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.icustay_times; CREATE TABLE mimiciv_derived.icustay_times AS
WITH t1 AS (
  SELECT
    ce.stay_id,
    MIN(charttime) AS intime_hr,
    MAX(charttime) AS outtime_hr
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    ce.itemid = 220045
  GROUP BY
    ce.stay_id
)
SELECT
  ie.subject_id,
  ie.hadm_id,
  ie.stay_id,
  t1.intime_hr,
  t1.outtime_hr
FROM mimiciv_icu.icustays AS ie
LEFT JOIN t1
  ON ie.stay_id = t1.stay_id|'''[1:-1]

FILES['analysis/derived/sql/norepinephrine.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.norepinephrine; CREATE TABLE mimiciv_derived.norepinephrine AS
SELECT
  stay_id,
  linkorderid,
  CASE
    WHEN rateuom = 'mg/kg/min' AND patientweight = 1
    THEN rate
    WHEN rateuom = 'mg/kg/min'
    THEN rate * 1000.0
    ELSE rate
  END AS vaso_rate,
  amount AS vaso_amount,
  starttime,
  endtime
FROM mimiciv_icu.inputevents
WHERE
  itemid = 221906|'''[1:-1]

FILES['analysis/derived/sql/oasis.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.oasis; CREATE TABLE mimiciv_derived.oasis AS
WITH surgflag AS (
  SELECT
    ie.stay_id,
    MAX(
      CASE
        WHEN LOWER(curr_service) LIKE '%surg%'
        THEN 1
        WHEN curr_service = 'ORTHO'
        THEN 1
        ELSE 0
      END
    ) AS surgical
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_hosp.services AS se
    ON ie.hadm_id = se.hadm_id AND se.transfertime < ie.intime + INTERVAL '1' DAY
  GROUP BY
    ie.stay_id
), vent AS (
  SELECT
    ie.stay_id,
    MAX(CASE WHEN NOT v.stay_id IS NULL THEN 1 ELSE 0 END) AS vent
  FROM mimiciv_icu.icustays AS ie
  LEFT JOIN mimiciv_derived.ventilation AS v
    ON ie.stay_id = v.stay_id
    AND v.ventilation_status = 'InvasiveVent'
    AND (
      (
        v.starttime >= ie.intime AND v.starttime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.endtime >= ie.intime AND v.endtime <= ie.intime + INTERVAL '1' DAY
      )
      OR (
        v.starttime <= ie.intime AND v.endtime >= ie.intime + INTERVAL '1' DAY
      )
    )
  GROUP BY
    ie.stay_id
), cohort AS (
  SELECT
    ie.subject_id,
    ie.hadm_id,
    ie.stay_id,
    ie.intime,
    ie.outtime,
    adm.deathtime,
    DATE_DIFF('MINUTE', adm.admittime, ie.intime) AS preiculos,
    ag.age,
    gcs.gcs_min,
    vital.heart_rate_max,
    vital.heart_rate_min,
    vital.mbp_max,
    vital.mbp_min,
    vital.resp_rate_max,
    vital.resp_rate_min,
    vital.temperature_max,
    vital.temperature_min,
    vent.vent AS mechvent,
    uo.urineoutput,
    CASE
      WHEN adm.admission_type = 'ELECTIVE' AND sf.surgical = 1
      THEN 1
      WHEN adm.admission_type IS NULL OR sf.surgical IS NULL
      THEN NULL
      ELSE 0
    END AS electivesurgery,
    CASE
      WHEN adm.deathtime BETWEEN ie.intime AND ie.outtime
      THEN 1
      WHEN adm.deathtime <= ie.intime
      THEN 1
      WHEN adm.dischtime <= ie.outtime AND adm.discharge_location = 'DEAD/EXPIRED'
      THEN 1
      ELSE 0
    END AS icustay_expire_flag,
    adm.hospital_expire_flag
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_hosp.admissions AS adm
    ON ie.hadm_id = adm.hadm_id
  INNER JOIN mimiciv_hosp.patients AS pat
    ON ie.subject_id = pat.subject_id
  LEFT JOIN mimiciv_derived.age AS ag
    ON ie.hadm_id = ag.hadm_id
  LEFT JOIN surgflag AS sf
    ON ie.stay_id = sf.stay_id
  LEFT JOIN mimiciv_derived.first_day_gcs AS gcs
    ON ie.stay_id = gcs.stay_id
  LEFT JOIN mimiciv_derived.first_day_vitalsign AS vital
    ON ie.stay_id = vital.stay_id
  LEFT JOIN mimiciv_derived.first_day_urine_output AS uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN vent
    ON ie.stay_id = vent.stay_id
), scorecomp AS (
  SELECT
    co.subject_id,
    co.hadm_id,
    co.stay_id,
    co.icustay_expire_flag,
    co.hospital_expire_flag,
    CASE
      WHEN preiculos IS NULL
      THEN NULL
      WHEN preiculos < 10.2
      THEN 5
      WHEN preiculos < 297
      THEN 3
      WHEN preiculos < 1440
      THEN 0
      WHEN preiculos < 18708
      THEN 2
      ELSE 1
    END AS preiculos_score,
    CASE
      WHEN age IS NULL
      THEN NULL
      WHEN age < 24
      THEN 0
      WHEN age <= 53
      THEN 3
      WHEN age <= 77
      THEN 6
      WHEN age <= 89
      THEN 9
      WHEN age >= 90
      THEN 7
      ELSE 0
    END AS age_score,
    CASE
      WHEN gcs_min IS NULL
      THEN NULL
      WHEN gcs_min <= 7
      THEN 10
      WHEN gcs_min < 14
      THEN 4
      WHEN gcs_min = 14
      THEN 3
      ELSE 0
    END AS gcs_score,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN heart_rate_max > 125
      THEN 6
      WHEN heart_rate_min < 33
      THEN 4
      WHEN heart_rate_max >= 107 AND heart_rate_max <= 125
      THEN 3
      WHEN heart_rate_max >= 89 AND heart_rate_max <= 106
      THEN 1
      ELSE 0
    END AS heart_rate_score,
    CASE
      WHEN mbp_min IS NULL
      THEN NULL
      WHEN mbp_min < 20.65
      THEN 4
      WHEN mbp_min < 51
      THEN 3
      WHEN mbp_max > 143.44
      THEN 3
      WHEN mbp_min >= 51 AND mbp_min < 61.33
      THEN 2
      ELSE 0
    END AS mbp_score,
    CASE
      WHEN resp_rate_min IS NULL
      THEN NULL
      WHEN resp_rate_min < 6
      THEN 10
      WHEN resp_rate_max > 44
      THEN 9
      WHEN resp_rate_max > 30
      THEN 6
      WHEN resp_rate_max > 22
      THEN 1
      WHEN resp_rate_min < 13
      THEN 1
      ELSE 0
    END AS resp_rate_score,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN temperature_max > 39.88
      THEN 6
      WHEN temperature_min >= 33.22 AND temperature_min <= 35.93
      THEN 4
      WHEN temperature_max >= 33.22 AND temperature_max <= 35.93
      THEN 4
      WHEN temperature_min < 33.22
      THEN 3
      WHEN temperature_min > 35.93 AND temperature_min <= 36.39
      THEN 2
      WHEN temperature_max >= 36.89 AND temperature_max <= 39.88
      THEN 2
      ELSE 0
    END AS temp_score,
    CASE
      WHEN urineoutput IS NULL
      THEN NULL
      WHEN urineoutput < 671.09
      THEN 10
      WHEN urineoutput > 6896.80
      THEN 8
      WHEN urineoutput >= 671.09 AND urineoutput <= 1426.99
      THEN 5
      WHEN urineoutput >= 1427.00 AND urineoutput <= 2544.14
      THEN 1
      ELSE 0
    END AS urineoutput_score,
    CASE WHEN mechvent IS NULL THEN NULL WHEN mechvent = 1 THEN 9 ELSE 0 END AS mechvent_score,
    CASE WHEN electivesurgery IS NULL THEN NULL WHEN electivesurgery = 1 THEN 0 ELSE 6 END AS electivesurgery_score,
    preiculos,
    age,
    gcs_min AS gcs,
    CASE
      WHEN heart_rate_max IS NULL
      THEN NULL
      WHEN heart_rate_max > 125
      THEN heart_rate_max
      WHEN heart_rate_min < 33
      THEN heart_rate_min
      WHEN heart_rate_max >= 107 AND heart_rate_max <= 125
      THEN heart_rate_max
      WHEN heart_rate_max >= 89 AND heart_rate_max <= 106
      THEN heart_rate_max
      ELSE (
        heart_rate_min + heart_rate_max
      ) / 2
    END AS heartrate,
    CASE
      WHEN mbp_min IS NULL
      THEN NULL
      WHEN mbp_min < 20.65
      THEN mbp_min
      WHEN mbp_min < 51
      THEN mbp_min
      WHEN mbp_max > 143.44
      THEN mbp_max
      WHEN mbp_min >= 51 AND mbp_min < 61.33
      THEN mbp_min
      ELSE (
        mbp_min + mbp_max
      ) / 2
    END AS meanbp,
    CASE
      WHEN resp_rate_min IS NULL
      THEN NULL
      WHEN resp_rate_min < 6
      THEN resp_rate_min
      WHEN resp_rate_max > 44
      THEN resp_rate_max
      WHEN resp_rate_max > 30
      THEN resp_rate_max
      WHEN resp_rate_max > 22
      THEN resp_rate_max
      WHEN resp_rate_min < 13
      THEN resp_rate_min
      ELSE (
        resp_rate_min + resp_rate_max
      ) / 2
    END AS resprate,
    CASE
      WHEN temperature_max IS NULL
      THEN NULL
      WHEN temperature_max > 39.88
      THEN temperature_max
      WHEN temperature_min >= 33.22 AND temperature_min <= 35.93
      THEN temperature_min
      WHEN temperature_max >= 33.22 AND temperature_max <= 35.93
      THEN temperature_max
      WHEN temperature_min < 33.22
      THEN temperature_min
      WHEN temperature_min > 35.93 AND temperature_min <= 36.39
      THEN temperature_min
      WHEN temperature_max >= 36.89 AND temperature_max <= 39.88
      THEN temperature_max
      ELSE (
        temperature_min + temperature_max
      ) / 2
    END AS temp,
    urineoutput,
    mechvent,
    electivesurgery
  FROM cohort AS co
), score AS (
  SELECT
    s.*,
    COALESCE(age_score, 0) + COALESCE(preiculos_score, 0) + COALESCE(gcs_score, 0) + COALESCE(heart_rate_score, 0) + COALESCE(mbp_score, 0) + COALESCE(resp_rate_score, 0) + COALESCE(temp_score, 0) + COALESCE(urineoutput_score, 0) + COALESCE(mechvent_score, 0) + COALESCE(electivesurgery_score, 0) AS oasis
  FROM scorecomp AS s
)
SELECT
  subject_id,
  hadm_id,
  stay_id,
  oasis,
  1 / (
    1 + EXP(-(
      -6.1746 + 0.1275 * (
        oasis
      )
    ))
  ) AS oasis_prob,
  age,
  age_score,
  preiculos,
  preiculos_score,
  gcs,
  gcs_score,
  heartrate,
  heart_rate_score,
  meanbp,
  mbp_score,
  resprate,
  resp_rate_score,
  temp,
  temp_score,
  urineoutput,
  urineoutput_score,
  mechvent,
  mechvent_score,
  electivesurgery,
  electivesurgery_score
FROM score|'''[1:-1]

FILES['analysis/derived/sql/oxygen_delivery.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.oxygen_delivery; CREATE TABLE mimiciv_derived.oxygen_delivery AS
WITH ce_stg1 AS (
  SELECT
    ce.subject_id,
    ce.stay_id,
    ce.charttime,
    CASE WHEN itemid IN (223834, 227582) THEN 223834 ELSE itemid END AS itemid,
    value,
    valuenum,
    valueuom,
    storetime
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    NOT ce.value IS NULL AND ce.itemid IN (223834, 227582, 227287)
), ce_stg2 AS (
  SELECT
    ce.subject_id,
    ce.stay_id,
    ce.charttime,
    itemid,
    value,
    valuenum,
    valueuom,
    ROW_NUMBER() OVER (PARTITION BY subject_id, charttime, itemid ORDER BY storetime DESC, valuenum DESC) AS rn
  FROM ce_stg1 AS ce
), o2 AS (
  SELECT
    subject_id,
    stay_id,
    charttime,
    itemid,
    value AS o2_device,
    ROW_NUMBER() OVER (PARTITION BY subject_id, charttime, itemid ORDER BY storetime DESC, value DESC) AS rn
  FROM mimiciv_icu.chartevents
  WHERE
    itemid = 226732
), stg AS (
  SELECT
    COALESCE(ce.subject_id, o2.subject_id) AS subject_id,
    COALESCE(ce.stay_id, o2.stay_id) AS stay_id,
    COALESCE(ce.charttime, o2.charttime) AS charttime,
    COALESCE(ce.itemid, o2.itemid) AS itemid,
    ce.value,
    ce.valuenum,
    o2.o2_device,
    o2.rn
  FROM ce_stg2 AS ce
  FULL OUTER JOIN o2
    ON ce.subject_id = o2.subject_id AND ce.charttime = o2.charttime
  WHERE
    ce.rn = 1
)
SELECT
  subject_id,
  MAX(stay_id) AS stay_id,
  charttime,
  MAX(CASE WHEN itemid = 223834 THEN valuenum ELSE NULL END) AS o2_flow,
  MAX(CASE WHEN itemid = 227287 THEN valuenum ELSE NULL END) AS o2_flow_additional,
  MAX(CASE WHEN rn = 1 THEN o2_device ELSE NULL END) AS o2_delivery_device_1,
  MAX(CASE WHEN rn = 2 THEN o2_device ELSE NULL END) AS o2_delivery_device_2,
  MAX(CASE WHEN rn = 3 THEN o2_device ELSE NULL END) AS o2_delivery_device_3,
  MAX(CASE WHEN rn = 4 THEN o2_device ELSE NULL END) AS o2_delivery_device_4
FROM stg
GROUP BY
  subject_id,
  charttime|'''[1:-1]

FILES['analysis/derived/sql/sapsii.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.sapsii; CREATE TABLE mimiciv_derived.sapsii AS
WITH co AS (
  SELECT
    subject_id,
    hadm_id,
    stay_id,
    intime AS starttime,
    intime + INTERVAL '24' HOUR AS endtime
  FROM mimiciv_icu.icustays
), cpap AS (
  SELECT
    co.subject_id,
    co.stay_id,
    CASE
      WHEN MIN(charttime - INTERVAL '1' HOUR) IS NULL OR co.starttime IS NULL
      THEN NULL
      ELSE GREATEST(MIN(charttime - INTERVAL '1' HOUR), co.starttime)
    END AS starttime,
    CASE
      WHEN MAX(charttime + INTERVAL '4' HOUR) IS NULL OR co.endtime IS NULL
      THEN NULL
      ELSE LEAST(MAX(charttime + INTERVAL '4' HOUR), co.endtime)
    END AS endtime,
    MAX(CASE WHEN REGEXP_MATCHES(LOWER(ce.value), '(cpap mask|bipap)') THEN 1 ELSE 0 END) AS cpap
  FROM co
  INNER JOIN mimiciv_icu.chartevents AS ce
    ON co.stay_id = ce.stay_id
    AND ce.charttime > co.starttime
    AND ce.charttime <= co.endtime
  WHERE
    ce.itemid = 226732 AND REGEXP_MATCHES(LOWER(ce.value), '(cpap mask|bipap)')
  GROUP BY
    co.subject_id,
    co.stay_id,
    co.starttime,
    co.endtime
), surgflag AS (
  SELECT
    adm.hadm_id,
    CASE WHEN LOWER(curr_service) LIKE '%surg%' THEN 1 ELSE 0 END AS surgical,
    ROW_NUMBER() OVER (PARTITION BY adm.hadm_id ORDER BY transfertime NULLS FIRST) AS serviceorder
  FROM mimiciv_hosp.admissions AS adm
  LEFT JOIN mimiciv_hosp.services AS se
    ON adm.hadm_id = se.hadm_id
), comorb AS (
  SELECT
    hadm_id,
    MAX(
      CASE
        WHEN icd_version = 9 AND SUBSTRING(icd_code, 1, 3) BETWEEN '042' AND '044'
        THEN 1
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) BETWEEN 'B20' AND 'B22'
        THEN 1
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) = 'B24'
        THEN 1
        ELSE 0
      END
    ) AS aids,
    MAX(
      CASE
        WHEN icd_version = 9
        THEN CASE
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20000' AND '20238'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20240' AND '20248'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20250' AND '20302'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20310' AND '20312'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20302' AND '20382'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20400' AND '20522'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20580' AND '20702'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20720' AND '20892'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 4) IN ('2386', '2733')
          THEN 1
          ELSE 0
        END
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) BETWEEN 'C81' AND 'C96'
        THEN 1
        ELSE 0
      END
    ) AS hem,
    MAX(
      CASE
        WHEN icd_version = 9
        THEN CASE
          WHEN SUBSTRING(icd_code, 1, 4) BETWEEN '1960' AND '1991'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) BETWEEN '20970' AND '20975'
          THEN 1
          WHEN SUBSTRING(icd_code, 1, 5) IN ('20979', '78951')
          THEN 1
          ELSE 0
        END
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 3) BETWEEN 'C77' AND 'C79'
        THEN 1
        WHEN icd_version = 10 AND SUBSTRING(icd_code, 1, 4) = 'C800'
        THEN 1
        ELSE 0
      END
    ) AS mets
  FROM mimiciv_hosp.diagnoses_icd
  GROUP BY
    hadm_id
), pafi1 AS (
  SELECT
    co.stay_id,
    bg.charttime,
    pao2fio2ratio AS pao2fio2,
    CASE WHEN NOT vd.stay_id IS NULL THEN 1 ELSE 0 END AS vent,
    CASE WHEN NOT cp.subject_id IS NULL THEN 1 ELSE 0 END AS cpap
  FROM co
  LEFT JOIN mimiciv_derived.bg AS bg
    ON co.subject_id = bg.subject_id
    AND bg.specimen = 'ART.'
    AND bg.charttime > co.starttime
    AND bg.charttime <= co.endtime
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON co.stay_id = vd.stay_id
    AND bg.charttime > vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  LEFT JOIN cpap AS cp
    ON bg.subject_id = cp.subject_id
    AND bg.charttime > cp.starttime
    AND bg.charttime <= cp.endtime
), pafi2 AS (
  SELECT
    stay_id,
    MIN(pao2fio2) AS pao2fio2_vent_min
  FROM pafi1
  WHERE
    vent = 1 OR cpap = 1
  GROUP BY
    stay_id
), gcs AS (
  SELECT
    co.stay_id,
    MIN(gcs.gcs) AS mingcs
  FROM co
  LEFT JOIN mimiciv_derived.gcs AS gcs
    ON co.stay_id = gcs.stay_id
    AND co.starttime < gcs.charttime
    AND gcs.charttime <= co.endtime
  GROUP BY
    co.stay_id
), vital AS (
  SELECT
    co.stay_id,
    MIN(vital.heart_rate) AS heartrate_min,
    MAX(vital.heart_rate) AS heartrate_max,
    MIN(vital.sbp) AS sysbp_min,
    MAX(vital.sbp) AS sysbp_max,
    MIN(vital.temperature) AS tempc_min,
    MAX(vital.temperature) AS tempc_max
  FROM co
  LEFT JOIN mimiciv_derived.vitalsign AS vital
    ON co.subject_id = vital.subject_id
    AND co.starttime < vital.charttime
    AND co.endtime >= vital.charttime
  GROUP BY
    co.stay_id
), uo AS (
  SELECT
    co.stay_id,
    SUM(uo.urineoutput) AS urineoutput
  FROM co
  LEFT JOIN mimiciv_derived.urine_output AS uo
    ON co.stay_id = uo.stay_id
    AND co.starttime < uo.charttime
    AND co.endtime >= uo.charttime
  GROUP BY
    co.stay_id
), labs AS (
  SELECT
    co.stay_id,
    MIN(labs.bun) AS bun_min,
    MAX(labs.bun) AS bun_max,
    MIN(labs.potassium) AS potassium_min,
    MAX(labs.potassium) AS potassium_max,
    MIN(labs.sodium) AS sodium_min,
    MAX(labs.sodium) AS sodium_max,
    MIN(labs.bicarbonate) AS bicarbonate_min,
    MAX(labs.bicarbonate) AS bicarbonate_max
  FROM co
  LEFT JOIN mimiciv_derived.chemistry AS labs
    ON co.subject_id = labs.subject_id
    AND co.starttime < labs.charttime
    AND co.endtime >= labs.charttime
  GROUP BY
    co.stay_id
), cbc AS (
  SELECT
    co.stay_id,
    MIN(cbc.wbc) AS wbc_min,
    MAX(cbc.wbc) AS wbc_max
  FROM co
  LEFT JOIN mimiciv_derived.complete_blood_count AS cbc
    ON co.subject_id = cbc.subject_id
    AND co.starttime < cbc.charttime
    AND co.endtime >= cbc.charttime
  GROUP BY
    co.stay_id
), enz AS (
  SELECT
    co.stay_id,
    MIN(enz.bilirubin_total) AS bilirubin_min,
    MAX(enz.bilirubin_total) AS bilirubin_max
  FROM co
  LEFT JOIN mimiciv_derived.enzyme AS enz
    ON co.subject_id = enz.subject_id
    AND co.starttime < enz.charttime
    AND co.endtime >= enz.charttime
  GROUP BY
    co.stay_id
), cohort AS (
  SELECT
    ie.subject_id,
    ie.hadm_id,
    ie.stay_id,
    ie.intime,
    ie.outtime,
    va.age,
    co.starttime,
    co.endtime,
    vital.heartrate_max,
    vital.heartrate_min,
    vital.sysbp_max,
    vital.sysbp_min,
    vital.tempc_max,
    vital.tempc_min,
    pf.pao2fio2_vent_min,
    uo.urineoutput,
    labs.bun_min,
    labs.bun_max,
    cbc.wbc_min,
    cbc.wbc_max,
    labs.potassium_min,
    labs.potassium_max,
    labs.sodium_min,
    labs.sodium_max,
    labs.bicarbonate_min,
    labs.bicarbonate_max,
    enz.bilirubin_min,
    enz.bilirubin_max,
    gcs.mingcs,
    comorb.aids,
    comorb.hem,
    comorb.mets,
    CASE
      WHEN adm.admission_type = 'ELECTIVE' AND sf.surgical = 1
      THEN 'ScheduledSurgical'
      WHEN adm.admission_type <> 'ELECTIVE' AND sf.surgical = 1
      THEN 'UnscheduledSurgical'
      ELSE 'Medical'
    END AS admissiontype
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_hosp.admissions AS adm
    ON ie.hadm_id = adm.hadm_id
  LEFT JOIN mimiciv_derived.age AS va
    ON ie.hadm_id = va.hadm_id
  INNER JOIN co
    ON ie.stay_id = co.stay_id
  LEFT JOIN pafi2 AS pf
    ON ie.stay_id = pf.stay_id
  LEFT JOIN surgflag AS sf
    ON adm.hadm_id = sf.hadm_id AND sf.serviceorder = 1
  LEFT JOIN comorb
    ON ie.hadm_id = comorb.hadm_id
  LEFT JOIN gcs AS gcs
    ON ie.stay_id = gcs.stay_id
  LEFT JOIN vital
    ON ie.stay_id = vital.stay_id
  LEFT JOIN uo
    ON ie.stay_id = uo.stay_id
  LEFT JOIN labs
    ON ie.stay_id = labs.stay_id
  LEFT JOIN cbc
    ON ie.stay_id = cbc.stay_id
  LEFT JOIN enz
    ON ie.stay_id = enz.stay_id
), scorecomp AS (
  SELECT
    cohort.*,
    CASE
      WHEN age IS NULL
      THEN NULL
      WHEN age < 40
      THEN 0
      WHEN age < 60
      THEN 7
      WHEN age < 70
      THEN 12
      WHEN age < 75
      THEN 15
      WHEN age < 80
      THEN 16
      WHEN age >= 80
      THEN 18
    END AS age_score,
    CASE
      WHEN heartrate_max IS NULL
      THEN NULL
      WHEN heartrate_min < 40
      THEN 11
      WHEN heartrate_max >= 160
      THEN 7
      WHEN heartrate_max >= 120
      THEN 4
      WHEN heartrate_min < 70
      THEN 2
      WHEN heartrate_max >= 70
      AND heartrate_max < 120
      AND heartrate_min >= 70
      AND heartrate_min < 120
      THEN 0
    END AS hr_score,
    CASE
      WHEN sysbp_min IS NULL
      THEN NULL
      WHEN sysbp_min < 70
      THEN 13
      WHEN sysbp_min < 100
      THEN 5
      WHEN sysbp_max >= 200
      THEN 2
      WHEN sysbp_max >= 100 AND sysbp_max < 200 AND sysbp_min >= 100 AND sysbp_min < 200
      THEN 0
    END AS sysbp_score,
    CASE
      WHEN tempc_max IS NULL
      THEN NULL
      WHEN tempc_max >= 39.0
      THEN 3
      WHEN tempc_min < 39.0
      THEN 0
    END AS temp_score,
    CASE
      WHEN pao2fio2_vent_min IS NULL
      THEN NULL
      WHEN pao2fio2_vent_min < 100
      THEN 11
      WHEN pao2fio2_vent_min < 200
      THEN 9
      WHEN pao2fio2_vent_min >= 200
      THEN 6
    END AS pao2fio2_score,
    CASE
      WHEN urineoutput IS NULL
      THEN NULL
      WHEN urineoutput < 500.0
      THEN 11
      WHEN urineoutput < 1000.0
      THEN 4
      WHEN urineoutput >= 1000.0
      THEN 0
    END AS uo_score,
    CASE
      WHEN bun_max IS NULL
      THEN NULL
      WHEN bun_max < 28.0
      THEN 0
      WHEN bun_max < 84.0
      THEN 6
      WHEN bun_max >= 84.0
      THEN 10
    END AS bun_score,
    CASE
      WHEN wbc_max IS NULL
      THEN NULL
      WHEN wbc_min < 1.0
      THEN 12
      WHEN wbc_max >= 20.0
      THEN 3
      WHEN wbc_max >= 1.0 AND wbc_max < 20.0 AND wbc_min >= 1.0 AND wbc_min < 20.0
      THEN 0
    END AS wbc_score,
    CASE
      WHEN potassium_max IS NULL
      THEN NULL
      WHEN potassium_min < 3.0
      THEN 3
      WHEN potassium_max >= 5.0
      THEN 3
      WHEN potassium_max >= 3.0
      AND potassium_max < 5.0
      AND potassium_min >= 3.0
      AND potassium_min < 5.0
      THEN 0
    END AS potassium_score,
    CASE
      WHEN sodium_max IS NULL
      THEN NULL
      WHEN sodium_min < 125
      THEN 5
      WHEN sodium_max >= 145
      THEN 1
      WHEN sodium_max >= 125 AND sodium_max < 145 AND sodium_min >= 125 AND sodium_min < 145
      THEN 0
    END AS sodium_score,
    CASE
      WHEN bicarbonate_max IS NULL
      THEN NULL
      WHEN bicarbonate_min < 15.0
      THEN 6
      WHEN bicarbonate_min < 20.0
      THEN 3
      WHEN bicarbonate_max >= 20.0 AND bicarbonate_min >= 20.0
      THEN 0
    END AS bicarbonate_score,
    CASE
      WHEN bilirubin_max IS NULL
      THEN NULL
      WHEN bilirubin_max < 4.0
      THEN 0
      WHEN bilirubin_max < 6.0
      THEN 4
      WHEN bilirubin_max >= 6.0
      THEN 9
    END AS bilirubin_score,
    CASE
      WHEN mingcs IS NULL
      THEN NULL
      WHEN mingcs < 3
      THEN NULL
      WHEN mingcs < 6
      THEN 26
      WHEN mingcs < 9
      THEN 13
      WHEN mingcs < 11
      THEN 7
      WHEN mingcs < 14
      THEN 5
      WHEN mingcs >= 14 AND mingcs <= 15
      THEN 0
    END AS gcs_score,
    CASE WHEN aids = 1 THEN 17 WHEN hem = 1 THEN 10 WHEN mets = 1 THEN 9 ELSE 0 END AS comorbidity_score,
    CASE
      WHEN admissiontype = 'ScheduledSurgical'
      THEN 0
      WHEN admissiontype = 'Medical'
      THEN 6
      WHEN admissiontype = 'UnscheduledSurgical'
      THEN 8
      ELSE NULL
    END AS admissiontype_score
  FROM cohort
), score AS (
  SELECT
    s.*,
    COALESCE(age_score, 0) + COALESCE(hr_score, 0) + COALESCE(sysbp_score, 0) + COALESCE(temp_score, 0) + COALESCE(pao2fio2_score, 0) + COALESCE(uo_score, 0) + COALESCE(bun_score, 0) + COALESCE(wbc_score, 0) + COALESCE(potassium_score, 0) + COALESCE(sodium_score, 0) + COALESCE(bicarbonate_score, 0) + COALESCE(bilirubin_score, 0) + COALESCE(gcs_score, 0) + COALESCE(comorbidity_score, 0) + COALESCE(admissiontype_score, 0) AS sapsii
  FROM scorecomp AS s
)
SELECT
  s.subject_id,
  s.hadm_id,
  s.stay_id,
  s.starttime,
  s.endtime,
  sapsii,
  1 / (
    1 + EXP(-(
      -7.7631 + 0.0737 * (
        sapsii
      ) + 0.9971 * (
        LN(sapsii + 1)
      )
    ))
  ) AS sapsii_prob,
  age_score,
  hr_score,
  sysbp_score,
  temp_score,
  pao2fio2_score,
  uo_score,
  bun_score,
  wbc_score,
  potassium_score,
  sodium_score,
  bicarbonate_score,
  bilirubin_score,
  gcs_score,
  comorbidity_score,
  admissiontype_score
FROM score AS s|'''[1:-1]

FILES['analysis/derived/sql/sepsis3.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.sepsis3; CREATE TABLE mimiciv_derived.sepsis3 AS
WITH sofa AS (
  SELECT
    stay_id,
    starttime,
    endtime,
    respiration_24hours AS respiration,
    coagulation_24hours AS coagulation,
    liver_24hours AS liver,
    cardiovascular_24hours AS cardiovascular,
    cns_24hours AS cns,
    renal_24hours AS renal,
    sofa_24hours AS sofa_score
  FROM mimiciv_derived.sofa
  WHERE
    sofa_24hours >= 2
), s1 AS (
  SELECT
    soi.subject_id,
    soi.stay_id,
    soi.ab_id,
    soi.antibiotic,
    soi.antibiotic_time,
    soi.culture_time,
    soi.suspected_infection,
    soi.suspected_infection_time,
    soi.specimen,
    soi.positive_culture,
    starttime,
    endtime,
    respiration,
    coagulation,
    liver,
    cardiovascular,
    cns,
    renal,
    sofa_score,
    sofa_score >= 2 AND suspected_infection = 1 AS sepsis3,
    ROW_NUMBER() OVER (
      PARTITION BY soi.stay_id
      ORDER BY suspected_infection_time NULLS FIRST, antibiotic_time NULLS FIRST, culture_time NULLS FIRST, endtime NULLS FIRST
    ) AS rn_sus
  FROM mimiciv_derived.suspicion_of_infection AS soi
  INNER JOIN sofa
    ON soi.stay_id = sofa.stay_id
    AND sofa.endtime >= soi.suspected_infection_time - INTERVAL '48' HOUR
    AND sofa.endtime <= soi.suspected_infection_time + INTERVAL '24' HOUR
  WHERE
    NOT soi.stay_id IS NULL
)
SELECT
  subject_id,
  stay_id,
  antibiotic_time,
  culture_time,
  suspected_infection_time,
  endtime AS sofa_time,
  sofa_score,
  respiration,
  coagulation,
  liver,
  cardiovascular,
  cns,
  renal,
  sepsis3
FROM s1
WHERE
  rn_sus = 1|'''[1:-1]

FILES['analysis/derived/sql/sofa.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.sofa; CREATE TABLE mimiciv_derived.sofa AS
WITH co AS (
  SELECT
    ih.stay_id,
    ie.hadm_id,
    hr,
    ih.endtime - INTERVAL '1' HOUR AS starttime,
    ih.endtime
  FROM mimiciv_derived.icustay_hourly AS ih
  INNER JOIN mimiciv_icu.icustays AS ie
    ON ih.stay_id = ie.stay_id
), pafi AS (
  SELECT
    ie.stay_id,
    bg.charttime,
    CASE WHEN vd.stay_id IS NULL THEN pao2fio2ratio ELSE NULL END AS pao2fio2ratio_novent,
    CASE WHEN NOT vd.stay_id IS NULL THEN pao2fio2ratio ELSE NULL END AS pao2fio2ratio_vent
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_derived.bg AS bg
    ON ie.subject_id = bg.subject_id
  LEFT JOIN mimiciv_derived.ventilation AS vd
    ON ie.stay_id = vd.stay_id
    AND bg.charttime >= vd.starttime
    AND bg.charttime <= vd.endtime
    AND vd.ventilation_status = 'InvasiveVent'
  WHERE
    specimen = 'ART.'
), vs AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(vs.mbp) AS meanbp_min
  FROM co
  LEFT JOIN mimiciv_derived.vitalsign AS vs
    ON co.stay_id = vs.stay_id
    AND co.starttime < vs.charttime
    AND co.endtime >= vs.charttime
  GROUP BY
    co.stay_id,
    co.hr
), gcs AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(gcs.gcs) AS gcs_min
  FROM co
  LEFT JOIN mimiciv_derived.gcs AS gcs
    ON co.stay_id = gcs.stay_id
    AND co.starttime < gcs.charttime
    AND co.endtime >= gcs.charttime
  GROUP BY
    co.stay_id,
    co.hr
), bili AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(enz.bilirubin_total) AS bilirubin_max
  FROM co
  LEFT JOIN mimiciv_derived.enzyme AS enz
    ON co.hadm_id = enz.hadm_id
    AND co.starttime < enz.charttime
    AND co.endtime >= enz.charttime
  GROUP BY
    co.stay_id,
    co.hr
), cr AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(chem.creatinine) AS creatinine_max
  FROM co
  LEFT JOIN mimiciv_derived.chemistry AS chem
    ON co.hadm_id = chem.hadm_id
    AND co.starttime < chem.charttime
    AND co.endtime >= chem.charttime
  GROUP BY
    co.stay_id,
    co.hr
), plt AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(cbc.platelet) AS platelet_min
  FROM co
  LEFT JOIN mimiciv_derived.complete_blood_count AS cbc
    ON co.hadm_id = cbc.hadm_id
    AND co.starttime < cbc.charttime
    AND co.endtime >= cbc.charttime
  GROUP BY
    co.stay_id,
    co.hr
), pf AS (
  SELECT
    co.stay_id,
    co.hr,
    MIN(pafi.pao2fio2ratio_novent) AS pao2fio2ratio_novent,
    MIN(pafi.pao2fio2ratio_vent) AS pao2fio2ratio_vent
  FROM co
  LEFT JOIN pafi
    ON co.stay_id = pafi.stay_id
    AND co.starttime < pafi.charttime
    AND co.endtime >= pafi.charttime
  GROUP BY
    co.stay_id,
    co.hr
), uo AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(
      CASE
        WHEN uo.uo_tm_24hr >= 22 AND uo.uo_tm_24hr <= 30
        THEN uo.urineoutput_24hr / uo.uo_tm_24hr * 24
      END
    ) AS uo_24hr
  FROM co
  LEFT JOIN mimiciv_derived.urine_output_rate AS uo
    ON co.stay_id = uo.stay_id
    AND co.starttime < uo.charttime
    AND co.endtime >= uo.charttime
  GROUP BY
    co.stay_id,
    co.hr
), vaso AS (
  SELECT
    co.stay_id,
    co.hr,
    MAX(epi.vaso_rate) AS rate_epinephrine,
    MAX(nor.vaso_rate) AS rate_norepinephrine,
    MAX(dop.vaso_rate) AS rate_dopamine,
    MAX(dob.vaso_rate) AS rate_dobutamine
  FROM co
  LEFT JOIN mimiciv_derived.epinephrine AS epi
    ON co.stay_id = epi.stay_id
    AND co.endtime > epi.starttime
    AND co.endtime <= epi.endtime
  LEFT JOIN mimiciv_derived.norepinephrine AS nor
    ON co.stay_id = nor.stay_id
    AND co.endtime > nor.starttime
    AND co.endtime <= nor.endtime
  LEFT JOIN mimiciv_derived.dopamine AS dop
    ON co.stay_id = dop.stay_id
    AND co.endtime > dop.starttime
    AND co.endtime <= dop.endtime
  LEFT JOIN mimiciv_derived.dobutamine AS dob
    ON co.stay_id = dob.stay_id
    AND co.endtime > dob.starttime
    AND co.endtime <= dob.endtime
  WHERE
    NOT epi.stay_id IS NULL
    OR NOT nor.stay_id IS NULL
    OR NOT dop.stay_id IS NULL
    OR NOT dob.stay_id IS NULL
  GROUP BY
    co.stay_id,
    co.hr
), scorecomp AS (
  SELECT
    co.stay_id,
    co.hr,
    co.starttime,
    co.endtime,
    pf.pao2fio2ratio_novent,
    pf.pao2fio2ratio_vent,
    vaso.rate_epinephrine,
    vaso.rate_norepinephrine,
    vaso.rate_dopamine,
    vaso.rate_dobutamine,
    vs.meanbp_min,
    gcs.gcs_min,
    uo.uo_24hr,
    bili.bilirubin_max,
    cr.creatinine_max,
    plt.platelet_min
  FROM co
  LEFT JOIN vs
    ON co.stay_id = vs.stay_id AND co.hr = vs.hr
  LEFT JOIN gcs
    ON co.stay_id = gcs.stay_id AND co.hr = gcs.hr
  LEFT JOIN bili
    ON co.stay_id = bili.stay_id AND co.hr = bili.hr
  LEFT JOIN cr
    ON co.stay_id = cr.stay_id AND co.hr = cr.hr
  LEFT JOIN plt
    ON co.stay_id = plt.stay_id AND co.hr = plt.hr
  LEFT JOIN pf
    ON co.stay_id = pf.stay_id AND co.hr = pf.hr
  LEFT JOIN uo
    ON co.stay_id = uo.stay_id AND co.hr = uo.hr
  LEFT JOIN vaso
    ON co.stay_id = vaso.stay_id AND co.hr = vaso.hr
), scorecalc AS (
  SELECT
    scorecomp.*,
    CASE
      WHEN pao2fio2ratio_vent < 100
      THEN 4
      WHEN pao2fio2ratio_vent < 200
      THEN 3
      WHEN pao2fio2ratio_novent < 300
      THEN 2
      WHEN pao2fio2ratio_vent < 300
      THEN 2
      WHEN pao2fio2ratio_novent < 400
      THEN 1
      WHEN pao2fio2ratio_vent < 400
      THEN 1
      WHEN COALESCE(pao2fio2ratio_vent, pao2fio2ratio_novent) IS NULL
      THEN NULL
      ELSE 0
    END AS respiration,
    CASE
      WHEN platelet_min < 20
      THEN 4
      WHEN platelet_min < 50
      THEN 3
      WHEN platelet_min < 100
      THEN 2
      WHEN platelet_min < 150
      THEN 1
      WHEN platelet_min IS NULL
      THEN NULL
      ELSE 0
    END AS coagulation,
    CASE
      WHEN bilirubin_max >= 12.0
      THEN 4
      WHEN bilirubin_max >= 6.0
      THEN 3
      WHEN bilirubin_max >= 2.0
      THEN 2
      WHEN bilirubin_max >= 1.2
      THEN 1
      WHEN bilirubin_max IS NULL
      THEN NULL
      ELSE 0
    END AS liver,
    CASE
      WHEN rate_dopamine > 15 OR rate_epinephrine > 0.1 OR rate_norepinephrine > 0.1
      THEN 4
      WHEN rate_dopamine > 5 OR rate_epinephrine <= 0.1 OR rate_norepinephrine <= 0.1
      THEN 3
      WHEN rate_dopamine > 0 OR rate_dobutamine > 0
      THEN 2
      WHEN meanbp_min < 70
      THEN 1
      WHEN COALESCE(meanbp_min, rate_dopamine, rate_dobutamine, rate_epinephrine, rate_norepinephrine) IS NULL
      THEN NULL
      ELSE 0
    END AS cardiovascular,
    CASE
      WHEN (
        gcs_min >= 13 AND gcs_min <= 14
      )
      THEN 1
      WHEN (
        gcs_min >= 10 AND gcs_min <= 12
      )
      THEN 2
      WHEN (
        gcs_min >= 6 AND gcs_min <= 9
      )
      THEN 3
      WHEN gcs_min < 6
      THEN 4
      WHEN gcs_min IS NULL
      THEN NULL
      ELSE 0
    END AS cns,
    CASE
      WHEN (
        creatinine_max >= 5.0
      )
      THEN 4
      WHEN uo_24hr < 200
      THEN 4
      WHEN (
        creatinine_max >= 3.5 AND creatinine_max < 5.0
      )
      THEN 3
      WHEN uo_24hr < 500
      THEN 3
      WHEN (
        creatinine_max >= 2.0 AND creatinine_max < 3.5
      )
      THEN 2
      WHEN (
        creatinine_max >= 1.2 AND creatinine_max < 2.0
      )
      THEN 1
      WHEN COALESCE(uo_24hr, creatinine_max) IS NULL
      THEN NULL
      ELSE 0
    END AS renal
  FROM scorecomp
), score_final AS (
  SELECT
    s.*,
    COALESCE(MAX(respiration) OVER w, 0) AS respiration_24hours,
    COALESCE(MAX(coagulation) OVER w, 0) AS coagulation_24hours,
    COALESCE(MAX(liver) OVER w, 0) AS liver_24hours,
    COALESCE(MAX(cardiovascular) OVER w, 0) AS cardiovascular_24hours,
    COALESCE(MAX(cns) OVER w, 0) AS cns_24hours,
    COALESCE(MAX(renal) OVER w, 0) AS renal_24hours,
    COALESCE(MAX(respiration) OVER w, 0) + COALESCE(MAX(coagulation) OVER w, 0) + COALESCE(MAX(liver) OVER w, 0) + COALESCE(MAX(cardiovascular) OVER w, 0) + COALESCE(MAX(cns) OVER w, 0) + COALESCE(MAX(renal) OVER w, 0) AS sofa_24hours
  FROM scorecalc AS s
  WINDOW w AS (
    PARTITION BY stay_id
    ORDER BY hr NULLS FIRST
    ROWS BETWEEN 23 PRECEDING AND 0 FOLLOWING
  )
)
SELECT
  *
FROM score_final
WHERE
  hr >= 0|'''[1:-1]

FILES['analysis/derived/sql/suspicion_of_infection.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.suspicion_of_infection; CREATE TABLE mimiciv_derived.suspicion_of_infection AS
WITH ab_tbl AS (
  SELECT
    abx.subject_id,
    abx.hadm_id,
    abx.stay_id,
    abx.antibiotic,
    abx.starttime AS antibiotic_time,
    DATE_TRUNC('DAY', CAST(abx.starttime AS TIMESTAMP)) AS antibiotic_date,
    abx.stoptime AS antibiotic_stoptime,
    ROW_NUMBER() OVER (
      PARTITION BY subject_id
      ORDER BY starttime NULLS FIRST, stoptime NULLS FIRST, antibiotic NULLS FIRST, hadm_id NULLS FIRST, stay_id NULLS FIRST
    ) AS ab_id
  FROM mimiciv_derived.antibiotic AS abx
), me AS (
  SELECT
    micro_specimen_id,
    MAX(subject_id) AS subject_id,
    MAX(hadm_id) AS hadm_id,
    CAST(MAX(chartdate) AS DATE) AS chartdate,
    MAX(charttime) AS charttime,
    MAX(spec_type_desc) AS spec_type_desc,
    MAX(
      CASE
        WHEN NOT org_name IS NULL
        AND NOT org_itemid IN (90856, 90760)
        AND org_name <> ''
        AND org_name <> 'CANCELLED'
        THEN 1
        ELSE 0
      END
    ) AS positiveculture
  FROM mimiciv_hosp.microbiologyevents
  GROUP BY
    micro_specimen_id
), me_then_ab AS (
  SELECT
    ab_tbl.subject_id,
    ab_tbl.hadm_id,
    ab_tbl.stay_id,
    ab_tbl.ab_id,
    me72.micro_specimen_id,
    COALESCE(me72.charttime, CAST(me72.chartdate AS TIMESTAMP)) AS last72_charttime,
    me72.positiveculture AS last72_positiveculture,
    me72.spec_type_desc AS last72_specimen,
    ROW_NUMBER() OVER (
      PARTITION BY ab_tbl.subject_id, ab_tbl.ab_id
      ORDER BY me72.chartdate NULLS FIRST, me72.charttime, me72.positiveculture DESC, me72.micro_specimen_id NULLS FIRST
    ) AS micro_seq
  FROM ab_tbl
  LEFT JOIN me AS me72
    ON ab_tbl.subject_id = me72.subject_id
    AND (
      (
        NOT me72.charttime IS NULL
        AND ab_tbl.antibiotic_time > me72.charttime
        AND ab_tbl.antibiotic_time <= me72.charttime + INTERVAL '72' HOUR
      )
      OR (
        me72.charttime IS NULL
        AND antibiotic_date >= me72.chartdate
        AND antibiotic_date <= me72.chartdate + INTERVAL '3' DAY
      )
    )
), ab_then_me AS (
  SELECT
    ab_tbl.subject_id,
    ab_tbl.hadm_id,
    ab_tbl.stay_id,
    ab_tbl.ab_id,
    me24.micro_specimen_id,
    COALESCE(me24.charttime, CAST(me24.chartdate AS TIMESTAMP)) AS next24_charttime,
    me24.positiveculture AS next24_positiveculture,
    me24.spec_type_desc AS next24_specimen,
    ROW_NUMBER() OVER (
      PARTITION BY ab_tbl.subject_id, ab_tbl.ab_id
      ORDER BY me24.chartdate NULLS FIRST, me24.charttime, me24.positiveculture DESC, me24.micro_specimen_id NULLS FIRST
    ) AS micro_seq
  FROM ab_tbl
  LEFT JOIN me AS me24
    ON ab_tbl.subject_id = me24.subject_id
    AND (
      (
        NOT me24.charttime IS NULL
        AND ab_tbl.antibiotic_time >= me24.charttime - INTERVAL '24' HOUR
        AND ab_tbl.antibiotic_time < me24.charttime
      )
      OR (
        me24.charttime IS NULL
        AND ab_tbl.antibiotic_date >= me24.chartdate - INTERVAL '1' DAY
        AND ab_tbl.antibiotic_date <= me24.chartdate
      )
    )
)
SELECT
  ab_tbl.subject_id,
  ab_tbl.stay_id,
  ab_tbl.hadm_id,
  ab_tbl.ab_id,
  ab_tbl.antibiotic,
  ab_tbl.antibiotic_time,
  CASE WHEN last72_specimen IS NULL AND next24_specimen IS NULL THEN 0 ELSE 1 END AS suspected_infection,
  CASE
    WHEN last72_specimen IS NULL AND next24_specimen IS NULL
    THEN NULL
    ELSE COALESCE(last72_charttime, antibiotic_time)
  END AS suspected_infection_time,
  COALESCE(last72_charttime, next24_charttime) AS culture_time,
  COALESCE(last72_specimen, next24_specimen) AS specimen,
  COALESCE(last72_positiveculture, next24_positiveculture) AS positive_culture
FROM ab_tbl
LEFT JOIN ab_then_me AS ab2me
  ON ab_tbl.subject_id = ab2me.subject_id
  AND ab_tbl.ab_id = ab2me.ab_id
  AND ab2me.micro_seq = 1
LEFT JOIN me_then_ab AS me2ab
  ON ab_tbl.subject_id = me2ab.subject_id
  AND ab_tbl.ab_id = me2ab.ab_id
  AND me2ab.micro_seq = 1|'''[1:-1]

FILES['analysis/derived/sql/upstream.json'] = r'''|{
  "comorbidity/charlson.sql": "72e141d2e5504c06eaeaeedf3a6e5e63df80e1b17e1b41ab23a5a9b9c78fb029",
  "demographics/age.sql": "39666414728a21c9ed3efc4407ac2afe29b184847178895c55202ec9735baa27",
  "demographics/icustay_hourly.sql": "81455a58f9a4b9abfee9bdeaa0b4bd5f8fbd9169e646027301d884ac29688df4",
  "demographics/icustay_times.sql": "8d13e38fac6cd0b106e025b0bedadd1069b2c6728b4b919e4a2ae8a21e783451",
  "demographics/weight_durations.sql": "b9c4cf351b3b8e7e671ffab70c3b163ffb6e23bee1ec45b252ac177c85812205",
  "firstday/first_day_gcs.sql": "43810b889deeaa4104e7958bc2042bfe6a195954d2fdd889556b0c22d6e7ec07",
  "firstday/first_day_lab.sql": "1166d567e3773389136bf95bb2951a6cdce8a65f69adc7260ae2b2d9098561d0",
  "firstday/first_day_sofa.sql": "81b5afffa2634d99000819cab717979b003e070d10b7d68ac3106d10fbc813fb",
  "firstday/first_day_urine_output.sql": "6d46386e04fa44683e76c15c5696198ddc64100e7103222eea99d69fdcee0f95",
  "firstday/first_day_vitalsign.sql": "432b55a76286843cdcccc50efbf18e6af2f40bdc8ea49f293ec36f0f4b18f46e",
  "measurement/bg.sql": "4b577c08f5c7d72d45da08a5ef16c7aa07fba4b13af5af14e665be6ae2511f52",
  "measurement/chemistry.sql": "b3702e5b85ec1116e0013e0ba646291ae7d9e5a95e94125ef407c80895d0a513",
  "measurement/complete_blood_count.sql": "d5de5c0f8df5d58a726526811240bb13bf775f1319acf1da24df14368995001a",
  "measurement/enzyme.sql": "19372275662b2330963902cc19dd96b295d61d4db7145de52f7ee36ac9fdd927",
  "measurement/gcs.sql": "ebea0def4a33a76ce18ea172a2187e0f25a97dac47f65c744d0e8c8672e72c34",
  "measurement/oxygen_delivery.sql": "1711e59b7feebfab31647667cf79c4383fafaee02eaa6153ad8578cd54068165",
  "measurement/urine_output.sql": "9b9c5fd0fa1ae9cf676868bd7f1c6b248c57613e9874dc38dc2951f7db94231a",
  "measurement/urine_output_rate.sql": "70a70f6014ef701feed8e474ecae39e344511dcac621044daf3d8999febdb100",
  "measurement/ventilator_setting.sql": "9528bc6180a9ef2a559298eb3be7b1e485db874711eafa5f25380d484b2e51a7",
  "measurement/vitalsign.sql": "0d28672f3a1081cd81a5e7f1a7d0413fc8e4ecc8cac9146e93222789ef0d8900",
  "medication/antibiotic.sql": "1b2f97d6069ceb650690ce64b3e88371ac8274e296f8785f36f77d1faf084034",
  "medication/dobutamine.sql": "f514b7e2ade37032e98c51ba82bf592244d1f1d5384b63b541d455f957b33df0",
  "medication/dopamine.sql": "75284fe0209c7a19b0c859d11d2658e56385430bad38c9aaa75174667ea861ec",
  "medication/epinephrine.sql": "b021cd639961440438faa0e0573363b35be10f3c2b9c8da041b79e1431d470a0",
  "medication/norepinephrine.sql": "4085001f87dcdeeccde5877eb0dd3cc9718c7a8aab2bb57c2a6ab41c063ffabd",
  "score/apsiii.sql": "b6a31eed363582f20580de13406494699a1b4c68edc1bc3e45c2f421037a17f8",
  "score/oasis.sql": "67dd3c13b6c75ee3b3566bbf60fac30f89d332d5a10418d7d63b43421210a646",
  "score/sapsii.sql": "af07e7d0ea85d0b4e3ad4620e03ed15a90638d7d09f507f7d8c1d15954b5c9e9",
  "score/sofa.sql": "35543af4d55720e15e9da6e410f33fb1208a10b9c11879fc7e2a18f1f38af6f5",
  "sepsis/sepsis3.sql": "3ba6b0f7008faab62fddb2f4b2a73b818330ed7afa268b4e6480ab03335882cd",
  "sepsis/suspicion_of_infection.sql": "4f0990791396624b4f6e70eaf1c59f1cf8ed194c3839cd3472c12d419cc97088",
  "treatment/ventilation.sql": "2100128a7e2613102ba8ef6dc628c4f52669911550327f378fc33cb169de3a9d"
}
|'''[1:-1]

FILES['analysis/derived/sql/urine_output.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.urine_output; CREATE TABLE mimiciv_derived.urine_output AS
WITH uo AS (
  SELECT
    oe.stay_id,
    oe.charttime,
    CASE WHEN oe.itemid = 227488 AND oe.value > 0 THEN -1 * oe.value ELSE oe.value END AS urineoutput
  FROM mimiciv_icu.outputevents AS oe
  WHERE
    itemid IN (
      226559,
      226560,
      226561,
      226584,
      226563,
      226564,
      226565,
      226567,
      226557,
      226558,
      227488,
      227489
    )
)
SELECT
  stay_id,
  charttime,
  SUM(urineoutput) AS urineoutput
FROM uo
GROUP BY
  stay_id,
  charttime|'''[1:-1]

FILES['analysis/derived/sql/urine_output_rate.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.urine_output_rate; CREATE TABLE mimiciv_derived.urine_output_rate AS
WITH tm AS (
  SELECT
    ie.stay_id,
    MIN(charttime) AS intime_hr,
    MAX(charttime) AS outtime_hr
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN mimiciv_icu.chartevents AS ce
    ON ie.stay_id = ce.stay_id
    AND ce.itemid = 220045
    AND ce.charttime > ie.intime - INTERVAL '1' MONTH
    AND ce.charttime < ie.outtime + INTERVAL '1' MONTH
  GROUP BY
    ie.stay_id
), uo_tm AS (
  SELECT
    tm.stay_id,
    CASE
      WHEN LAG(charttime) OVER w IS NULL
      THEN DATE_DIFF('MINUTE', intime_hr, charttime)
      ELSE DATE_DIFF('MINUTE', LAG(charttime) OVER w, charttime)
    END AS tm_since_last_uo,
    uo.charttime,
    uo.urineoutput
  FROM tm
  INNER JOIN mimiciv_derived.urine_output AS uo
    ON tm.stay_id = uo.stay_id
  WINDOW w AS (PARTITION BY tm.stay_id ORDER BY charttime NULLS FIRST)
), ur_stg AS (
  SELECT
    io.stay_id,
    io.charttime,
    SUM(DISTINCT io.urineoutput) AS uo,
    SUM(
      CASE
        WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 5
        THEN iosum.urineoutput
        ELSE NULL
      END
    ) AS urineoutput_6hr,
    ROUND(
      CAST(SUM(
        CASE
          WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 5
          THEN iosum.tm_since_last_uo
          ELSE NULL
        END
      ) / 60.0 AS DECIMAL(38, 9)),
      6
    ) AS uo_tm_6hr,
    SUM(
      CASE
        WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 11
        THEN iosum.urineoutput
        ELSE NULL
      END
    ) AS urineoutput_12hr,
    ROUND(
      CAST(SUM(
        CASE
          WHEN DATE_DIFF('HOUR', iosum.charttime, io.charttime) <= 11
          THEN iosum.tm_since_last_uo
          ELSE NULL
        END
      ) / 60.0 AS DECIMAL(38, 9)),
      6
    ) AS uo_tm_12hr,
    SUM(iosum.urineoutput) AS urineoutput_24hr,
    ROUND(CAST(SUM(iosum.tm_since_last_uo) / 60.0 AS DECIMAL(38, 9)), 6) AS uo_tm_24hr
  FROM uo_tm AS io
  LEFT JOIN uo_tm AS iosum
    ON io.stay_id = iosum.stay_id
    AND io.charttime >= iosum.charttime
    AND io.charttime <= (
      iosum.charttime + INTERVAL '23' HOUR
    )
  GROUP BY
    io.stay_id,
    io.charttime
)
SELECT
  ur.stay_id,
  ur.charttime,
  wd.weight,
  ur.uo,
  ur.urineoutput_6hr,
  ur.urineoutput_12hr,
  ur.urineoutput_24hr,
  CASE
    WHEN uo_tm_6hr >= 6
    THEN ROUND(CAST((
      ur.urineoutput_6hr / wd.weight / uo_tm_6hr
    ) AS DECIMAL(38, 9)), 4)
  END AS uo_mlkghr_6hr,
  CASE
    WHEN uo_tm_12hr >= 12
    THEN ROUND(CAST((
      ur.urineoutput_12hr / wd.weight / uo_tm_12hr
    ) AS DECIMAL(38, 9)), 4)
  END AS uo_mlkghr_12hr,
  CASE
    WHEN uo_tm_24hr >= 24
    THEN ROUND(CAST((
      ur.urineoutput_24hr / wd.weight / uo_tm_24hr
    ) AS DECIMAL(38, 9)), 4)
  END AS uo_mlkghr_24hr,
  ROUND(CAST(uo_tm_6hr AS DECIMAL(38, 9)), 2) AS uo_tm_6hr,
  ROUND(CAST(uo_tm_12hr AS DECIMAL(38, 9)), 2) AS uo_tm_12hr,
  ROUND(CAST(uo_tm_24hr AS DECIMAL(38, 9)), 2) AS uo_tm_24hr
FROM ur_stg AS ur
LEFT JOIN mimiciv_derived.weight_durations AS wd
  ON ur.stay_id = wd.stay_id
  AND ur.charttime > wd.starttime
  AND ur.charttime <= wd.endtime
  AND wd.weight > 0|'''[1:-1]

FILES['analysis/derived/sql/ventilation.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.ventilation; CREATE TABLE mimiciv_derived.ventilation AS
WITH tm AS (
  SELECT
    stay_id,
    charttime
  FROM mimiciv_derived.ventilator_setting
  UNION
  SELECT
    stay_id,
    charttime
  FROM mimiciv_derived.oxygen_delivery
), vs AS (
  SELECT
    tm.stay_id,
    tm.charttime,
    o2_delivery_device_1,
    COALESCE(ventilator_mode, ventilator_mode_hamilton) AS vent_mode,
    CASE
      WHEN o2_delivery_device_1 IN ('Tracheostomy tube', 'Trach mask ')
      THEN 'Tracheostomy'
      WHEN o2_delivery_device_1 IN ('Endotracheal tube')
      OR ventilator_mode IN (
        '(S) CMV',
        'APRV',
        'APRV/Biphasic+ApnPress',
        'APRV/Biphasic+ApnVol',
        'APV (cmv)',
        'Ambient',
        'Apnea Ventilation',
        'CMV',
        'CMV/ASSIST',
        'CMV/ASSIST/AutoFlow',
        'CMV/AutoFlow',
        'CPAP/PPS',
        'CPAP/PSV',
        'CPAP/PSV+Apn TCPL',
        'CPAP/PSV+ApnPres',
        'CPAP/PSV+ApnVol',
        'MMV',
        'MMV/AutoFlow',
        'MMV/PSV',
        'MMV/PSV/AutoFlow',
        'P-CMV',
        'PCV+',
        'PCV+/PSV',
        'PCV+Assist',
        'PRES/AC',
        'PRVC/AC',
        'PRVC/SIMV',
        'PSV/SBT',
        'SIMV',
        'SIMV/AutoFlow',
        'SIMV/PRES',
        'SIMV/PSV',
        'SIMV/PSV/AutoFlow',
        'SIMV/VOL',
        'SYNCHRON MASTER',
        'SYNCHRON SLAVE',
        'VOL/AC'
      )
      OR ventilator_mode_hamilton IN (
        'APRV',
        'APV (cmv)',
        'Ambient',
        '(S) CMV',
        'P-CMV',
        'SIMV',
        'APV (simv)',
        'P-SIMV',
        'VS',
        'ASV'
      )
      THEN 'InvasiveVent'
      WHEN o2_delivery_device_1 IN ('Bipap mask ', 'CPAP mask ')
      OR o2_delivery_device_2 IN ('Bipap mask ', 'CPAP mask ')
      OR o2_delivery_device_3 IN ('Bipap mask ', 'CPAP mask ')
      OR o2_delivery_device_4 IN ('Bipap mask ', 'CPAP mask ')
      OR ventilator_mode_hamilton IN ('DuoPaP', 'NIV', 'NIV-ST')
      THEN 'NonInvasiveVent'
      WHEN o2_delivery_device_1 IN ('High flow nasal cannula')
      THEN 'HFNC'
      WHEN o2_delivery_device_1 IN (
        'Non-rebreather',
        'Face tent',
        'Aerosol-cool',
        'Venti mask ',
        'Medium conc mask ',
        'Ultrasonic neb',
        'Vapomist',
        'Oxymizer',
        'High flow neb',
        'Nasal cannula'
      )
      THEN 'SupplementalOxygen'
      WHEN o2_delivery_device_1 IN ('None')
      THEN 'None'
      ELSE NULL
    END AS ventilation_status
  FROM tm
  LEFT JOIN mimiciv_derived.ventilator_setting AS vs
    ON tm.stay_id = vs.stay_id AND tm.charttime = vs.charttime
  LEFT JOIN mimiciv_derived.oxygen_delivery AS od
    ON tm.stay_id = od.stay_id AND tm.charttime = od.charttime
), vd0 AS (
  SELECT
    stay_id,
    charttime,
    LAG(charttime, 1) OVER (PARTITION BY stay_id, ventilation_status ORDER BY charttime NULLS FIRST) AS charttime_lag,
    LEAD(charttime, 1) OVER w AS charttime_lead,
    ventilation_status,
    LAG(ventilation_status, 1) OVER w AS ventilation_status_lag
  FROM vs
  WHERE
    NOT ventilation_status IS NULL
  WINDOW w AS (PARTITION BY stay_id ORDER BY charttime NULLS FIRST)
), vd1 AS (
  SELECT
    stay_id,
    charttime,
    charttime_lag,
    charttime_lead,
    ventilation_status,
    DATE_DIFF('MINUTE', charttime_lag, charttime) / 60 AS ventduration,
    CASE
      WHEN ventilation_status_lag IS NULL
      THEN 1
      WHEN DATE_DIFF('HOUR', charttime_lag, charttime) >= 14
      THEN 1
      WHEN ventilation_status_lag <> ventilation_status
      THEN 1
      ELSE 0
    END AS new_ventilation_event
  FROM vd0
), vd2 AS (
  SELECT
    vd1.stay_id,
    vd1.charttime,
    vd1.charttime_lead,
    vd1.ventilation_status,
    ventduration,
    new_ventilation_event,
    SUM(new_ventilation_event) OVER (PARTITION BY stay_id ORDER BY charttime NULLS FIRST) AS vent_seq
  FROM vd1
)
SELECT
  stay_id,
  MIN(charttime) AS starttime,
  MAX(
    CASE
      WHEN charttime_lead IS NULL OR DATE_DIFF('HOUR', charttime, charttime_lead) >= 14
      THEN charttime
      ELSE charttime_lead
    END
  ) AS endtime,
  MAX(ventilation_status) AS ventilation_status
FROM vd2
GROUP BY
  stay_id,
  vent_seq
HAVING
  MIN(charttime) <> MAX(charttime)|'''[1:-1]

FILES['analysis/derived/sql/ventilator_setting.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.ventilator_setting; CREATE TABLE mimiciv_derived.ventilator_setting AS
WITH ce AS (
  SELECT
    ce.subject_id,
    ce.stay_id,
    ce.charttime,
    itemid,
    value,
    CASE
      WHEN itemid = 223835
      THEN CASE
        WHEN valuenum >= 0.20 AND valuenum <= 1
        THEN valuenum * 100
        WHEN valuenum > 1 AND valuenum < 20
        THEN NULL
        WHEN valuenum >= 20 AND valuenum <= 100
        THEN valuenum
        ELSE NULL
      END
      WHEN itemid IN (220339, 224700)
      THEN CASE WHEN valuenum > 100 THEN NULL WHEN valuenum < 0 THEN NULL ELSE valuenum END
      ELSE valuenum
    END AS valuenum,
    valueuom,
    storetime
  FROM mimiciv_icu.chartevents AS ce
  WHERE
    NOT ce.value IS NULL
    AND NOT ce.stay_id IS NULL
    AND ce.itemid IN (
      224688,
      224689,
      224690,
      224687,
      224685,
      224684,
      224686,
      224696,
      220339,
      224700,
      223835,
      223849,
      229314,
      223848,
      224691
    )
)
SELECT
  subject_id,
  MAX(stay_id) AS stay_id,
  charttime,
  MAX(CASE WHEN itemid = 224688 THEN valuenum ELSE NULL END) AS respiratory_rate_set,
  MAX(CASE WHEN itemid = 224690 THEN valuenum ELSE NULL END) AS respiratory_rate_total,
  MAX(CASE WHEN itemid = 224689 THEN valuenum ELSE NULL END) AS respiratory_rate_spontaneous,
  MAX(CASE WHEN itemid = 224687 THEN valuenum ELSE NULL END) AS minute_volume,
  MAX(CASE WHEN itemid = 224684 THEN valuenum ELSE NULL END) AS tidal_volume_set,
  MAX(CASE WHEN itemid = 224685 THEN valuenum ELSE NULL END) AS tidal_volume_observed,
  MAX(CASE WHEN itemid = 224686 THEN valuenum ELSE NULL END) AS tidal_volume_spontaneous,
  MAX(CASE WHEN itemid = 224696 THEN valuenum ELSE NULL END) AS plateau_pressure,
  MAX(CASE WHEN itemid IN (220339, 224700) THEN valuenum ELSE NULL END) AS peep,
  MAX(CASE WHEN itemid = 223835 THEN valuenum ELSE NULL END) AS fio2,
  MAX(CASE WHEN itemid = 224691 THEN valuenum ELSE NULL END) AS flow_rate,
  MAX(CASE WHEN itemid = 223849 THEN value ELSE NULL END) AS ventilator_mode,
  MAX(CASE WHEN itemid = 229314 THEN value ELSE NULL END) AS ventilator_mode_hamilton,
  MAX(CASE WHEN itemid = 223848 THEN value ELSE NULL END) AS ventilator_type
FROM ce
GROUP BY
  subject_id,
  charttime|'''[1:-1]

FILES['analysis/derived/sql/vitalsign.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.vitalsign; CREATE TABLE mimiciv_derived.vitalsign AS
SELECT
  ce.subject_id,
  ce.stay_id,
  ce.charttime,
  AVG(
    CASE WHEN itemid IN (220045) AND valuenum > 0 AND valuenum < 300 THEN valuenum END
  ) AS heart_rate,
  AVG(
    CASE
      WHEN itemid IN (220179, 220050, 225309) AND valuenum > 0 AND valuenum < 400
      THEN valuenum
    END
  ) AS sbp,
  AVG(
    CASE
      WHEN itemid IN (220180, 220051, 225310) AND valuenum > 0 AND valuenum < 300
      THEN valuenum
    END
  ) AS dbp,
  AVG(
    CASE
      WHEN itemid IN (220052, 220181, 225312) AND valuenum > 0 AND valuenum < 300
      THEN valuenum
    END
  ) AS mbp,
  AVG(CASE WHEN itemid = 220179 AND valuenum > 0 AND valuenum < 400 THEN valuenum END) AS sbp_ni,
  AVG(CASE WHEN itemid = 220180 AND valuenum > 0 AND valuenum < 300 THEN valuenum END) AS dbp_ni,
  AVG(CASE WHEN itemid = 220181 AND valuenum > 0 AND valuenum < 300 THEN valuenum END) AS mbp_ni,
  AVG(
    CASE
      WHEN itemid IN (220210, 224690) AND valuenum > 0 AND valuenum < 70
      THEN valuenum
    END
  ) AS resp_rate,
  ROUND(
    CAST(AVG(
      CASE
        WHEN itemid IN (223761) AND valuenum > 70 AND valuenum < 120
        THEN (
          valuenum - 32
        ) / 1.8
        WHEN itemid IN (223762) AND valuenum > 10 AND valuenum < 50
        THEN valuenum
      END
    ) AS DECIMAL(38, 9)),
    2
  ) AS temperature,
  MAX(CASE WHEN itemid = 224642 THEN value END) AS temperature_site,
  AVG(
    CASE WHEN itemid IN (220277) AND valuenum > 0 AND valuenum <= 100 THEN valuenum END
  ) AS spo2,
  AVG(CASE WHEN itemid IN (225664, 220621, 226537) AND valuenum > 0 THEN valuenum END) AS glucose
FROM mimiciv_icu.chartevents AS ce
WHERE
  NOT ce.stay_id IS NULL
  AND ce.itemid IN (
    220045,
    225309,
    225310,
    225312,
    220050,
    220051,
    220052,
    220179,
    220180,
    220181,
    220210,
    224690,
    220277,
    225664,
    220621,
    226537,
    223762,
    223761,
    224642
  )
GROUP BY
  ce.subject_id,
  ce.stay_id,
  ce.charttime|'''[1:-1]

FILES['analysis/derived/sql/weight_durations.sql'] = r'''|-- THIS SCRIPT IS AUTOMATICALLY GENERATED. DO NOT EDIT IT DIRECTLY.
DROP TABLE IF EXISTS mimiciv_derived.weight_durations; CREATE TABLE mimiciv_derived.weight_durations AS
WITH wt_stg AS (
  SELECT
    c.stay_id,
    c.charttime,
    CASE WHEN c.itemid = 226512 THEN 'admit' ELSE 'daily' END AS weight_type,
    ROUND(CAST(c.valuenum AS DECIMAL(38, 9)), 3) AS weight
  FROM mimiciv_icu.chartevents AS c
  WHERE
    NOT c.valuenum IS NULL
    AND c.itemid IN (226512, 224639)
    AND c.valuenum > 0
    AND c.valuenum < 1500
), wt_stg1 AS (
  SELECT
    stay_id,
    charttime,
    weight_type,
    weight,
    ROW_NUMBER() OVER (PARTITION BY stay_id, weight_type ORDER BY charttime NULLS FIRST) AS rn
  FROM wt_stg
  WHERE
    NOT weight IS NULL
), wt_stg2 AS (
  SELECT
    wt_stg1.stay_id,
    ie.intime,
    ie.outtime,
    wt_stg1.weight_type,
    CASE
      WHEN wt_stg1.weight_type = 'admit' AND wt_stg1.rn = 1
      THEN ie.intime - INTERVAL '2' HOUR
      ELSE wt_stg1.charttime
    END AS starttime,
    wt_stg1.weight
  FROM wt_stg1
  INNER JOIN mimiciv_icu.icustays AS ie
    ON ie.stay_id = wt_stg1.stay_id
), wt_stg3 AS (
  SELECT
    stay_id,
    intime,
    outtime,
    starttime,
    COALESCE(
      LEAD(starttime) OVER (PARTITION BY stay_id ORDER BY starttime NULLS FIRST),
      outtime + INTERVAL '2' HOUR
    ) AS endtime,
    weight,
    weight_type
  FROM wt_stg2
), wt1 AS (
  SELECT
    stay_id,
    starttime,
    COALESCE(
      endtime,
      LEAD(starttime) OVER (PARTITION BY stay_id ORDER BY starttime NULLS FIRST),
      outtime + INTERVAL '2' HOUR
    ) AS endtime,
    weight,
    weight_type
  FROM wt_stg3
), wt_fix AS (
  SELECT
    ie.stay_id,
    ie.intime - INTERVAL '2' HOUR AS starttime,
    wt.starttime AS endtime,
    wt.weight,
    wt.weight_type
  FROM mimiciv_icu.icustays AS ie
  INNER JOIN (
    SELECT
      wt1.stay_id,
      wt1.starttime,
      wt1.weight,
      weight_type,
      ROW_NUMBER() OVER (PARTITION BY wt1.stay_id ORDER BY wt1.starttime NULLS FIRST) AS rn
    FROM wt1
  ) AS wt
    ON ie.stay_id = wt.stay_id AND wt.rn = 1 AND ie.intime < wt.starttime
)
SELECT
  wt1.stay_id,
  wt1.starttime,
  wt1.endtime,
  wt1.weight,
  wt1.weight_type
FROM wt1
UNION ALL
SELECT
  wt_fix.stay_id,
  wt_fix.starttime,
  wt_fix.endtime,
  wt_fix.weight,
  wt_fix.weight_type
FROM wt_fix|'''[1:-1]

FILES['analysis/external/analysis.py'] = r'''|"""Site coverage, discrete competing events and within-population standardization."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t as student
from model import train, prob, interval, influence

HERE=Path(__file__).resolve().parent
CAUSES=['positive','negative','deeper','death','transfer']
TARGETS=['valid','positive','negative','deeper']
FEATURES=['mvproxy','tx6','air6','feed2','vaso2','prop2','dex2','benzo2','opioid2','nmba6']
FIELDS=['mv6','tube6','feed6',*FEATURES]

def hide(value):
    return '<11' if 0<int(value)<11 else int(value)

def group_counts(d):
    dem=dict(n=hide(len(d)),sites=hide(d.h.nunique()),covered=hide(d.covered.sum()),
             absent=hide((~d.covered).sum()),explicit_result=hide(d.explicit_result.sum()),
             na_alone=hide((d.has_na & ~d.explicit_result).sum()))
    for ep in 'ab':
        y=d['outcome_'+ep]
        dem[ep]={v:hide((y==v).sum()) for v in [*CAUSES,'uta_only','unmapped','unqualified']}
        dem[ep]['valid']=hide(y.isin(CAUSES[:2]).sum())
    return dem

def coverage(con):
    a=con.execute('SELECT * EXCLUDE(sid) FROM f0').df()
    if not len(a) or not a.risk.sum() or a.h.nunique()<2:
        raise ValueError('cohort mismatch')
    if not (a.prev_score.isin([-4,-5]) & (a.t0-a.prev).between(1,360)).all():
        raise ValueError('transition mismatch')
    data={}
    for cutoff in [0,70,80]:
        s=a.loc[100*a.n_map>=cutoff*a.n_site]
        r=s.loc[s.risk]
        item=dict(sites=int(s.h.nunique()),transitions=hide(len(s)),covered=hide(s.covered.sum()),
                  explicit_result=hide(s.explicit_result.sum()),na_alone=hide((s.has_na & ~s.explicit_result).sum()),
                  at_index=hide((~s.risk).sum()),absent=hide((~s.covered).sum()),risk=group_counts(r),
                  minus3=group_counts(r.loc[r.score==-3]),higher=group_counts(r.loc[r.score>=-2]))
        item['risk_sites']=int(r.h.nunique())
        item['mixed_sites']=int((r.groupby('h').depth.nunique()==2).sum())
        data[str(cutoff)]=item
    rows=[]
    for _,g in a.groupby('h'):
        risk=g.loc[g.risk]
        m=int(g.covered.sum())
        l=len(g)
        rate=100*m/l
        band='80+' if 100*m>=80*l else ('70–<80' if 100*m>=70*l else '<70')
        # Mask small counts and omit the rate if either cell is withheld.
        shown=(m==0 or m>=11) and (l-m==0 or l-m>=11) and l>=11
        row=dict(transitions=hide(l),covered=hide(m) if shown or m<11 else '—',
                 percent=round(rate,2) if shown else '—',band=band,risk=hide(len(risk)))
        rows.append(row)
    rows.sort(key=lambda x:(x['band'],str(x['transitions']),str(x['covered']),str(x['risk'])))
    return data,rows

def features(d):
    for col in ['age0','prev5','gap','t0','unit','sex','h',*FEATURES]:
        if d[col].isna().any():raise ValueError('Missing analytic variable')
    result={}
    for field in FIELDS+['iv','iv_a','at24','ap_late','unknown_sex']:
        if field in ('iv','iv_a'):flag=d[field].notna()
        elif field=='at24':flag=d.t0>=1440
        elif field=='ap_late':flag=(d.t0>=1440)&d.iv_a.notna()
        elif field=='unknown_sex':flag=d.sex=='Other/unknown'
        else:flag=d[field]>0
        result[field]=[hide(flag.sum()),hide(d.loc[flag,'h'].nunique()),
                       hide((flag & (d.minus3==1)).sum()),hide((flag & (d.minus3==0)).sum())]
    return result

def matrix(d,spec):
    z={'constant':np.ones(len(d)), 'minus3':d.minus3, 'age10':(d.age0-65)/10,
       'prev5':d.prev5, 'gap2':(d.gap-2)/2, 'time_log':np.log1p(d.t0/60)-3}
    extra=[] if spec=='basic' else FEATURES
    if spec=='ap':z['apache_iva']=(d.iv_a-60)/20
    for name in extra:
        if d[name].nunique()>1:z[name]=d[name]
    x=np.column_stack(list(z.values())).astype(float)
    # All levels are penalized symmetrically. No arbitrary reference hospital is selected.
    fac=pd.get_dummies(d[['h','unit','sex']].astype(str),dtype=float)
    return np.column_stack((x,fac.to_numpy())), list(z)

def predict(x,b,w):
    hist=[]
    surv=np.ones(len(x))
    for k in range(6):
        a=interval(x,k,6)
        p=prob(a,b)
        hist.append((a,p,surv))
        surv=surv*p[:,-1]
    risks=np.zeros((len(x),len(w)))
    gradient=np.zeros((len(w),b.size))
    for a,p,s in reversed(hist):
        risks=p[:,:-1]@w.T + p[:,[-1]]*risks
        for j in range(len(w)):
            derivative=(w[j]-risks[:,[j]])*p[:,:-1]*s[:,None]
            gradient[j]+=(derivative.T@a).ravel()/len(x)
    return risks,gradient

def fit(d,ep,spec='full',ridge=.5):
    d=d.reset_index(drop=True)
    n=len(d)
    sites,ix=np.unique(d.h,return_inverse=True)
    ng=len(sites)
    info=dict(n=hide(n),sites=ng,minus3=hide(d.minus3.sum()),higher=hide(n-d.minus3.sum()),
              both=int((d.groupby('h').minus3.nunique()==2).sum()),ridge=ridge)
    if n==0 or min(d.minus3.sum(),n-d.minus3.sum())<11 or not info['both']:
        return dict(**info,status='insufficient_overlap')
    x,terms=matrix(d,spec)
    events=d['outcome_'+ep].to_numpy()
    times=d['minute_'+ep].fillna(720).to_numpy(dtype=float)
    obs,k=np.where(times[:,None]>np.arange(0,720,120))
    a=interval(x[obs],k,6)
    observed=times[obs]<=(k+1)*120
    active=[c for c in CAUSES if np.any(events==c)]
    if not active:return dict(**info,status='no_events')
    y=np.column_stack([(events[obs]==c)&observed for c in active]).astype(float)
    if y.sum()!=np.isin(events,CAUSES).sum():raise ValueError('Repeated event')
    b,h,res,diag=train(a,y,ridge)
    w=np.array([[int(c in ('positive','negative') if t=='valid' else c==t)
                 for c in active] for t in TARGETS])
    x1=x.copy();x1[:,1]=1
    x2=x.copy();x2[:,1]=0
    p,g=predict(x1,b,w)
    q,r=predict(x2,b,w)
    diff=p-q
    phi=influence(a,h,res,g-r,obs,n)+(diff-diff.mean(0))/n
    cluster=np.array([np.bincount(ix,weights=z) for z in phi.T])
    out={}
    for j,tag in enumerate(TARGETS):
        # Suppress model estimates based on small event counts.
        flag=np.isin(events,CAUSES[:2]) if tag=='valid' else events==tag
        counts=[int((flag&(d.minus3.to_numpy()==z)).sum()) for z in (1,0)]
        if any(c<11 for c in counts):
            out[tag]=None
            continue
        z=float(diff[:,j].mean())
        se=lo=hi=None
        if ng>1:
            sd=np.std(cluster[j],ddof=1)*np.sqrt(ng)
            width=student.ppf(.975,ng-1)*sd
            se,lo,hi=map(float,[sd,z-width,z+width])
        out[tag]=[float(p[:,j].mean()),float(q[:,j].mean()),z,se,lo,hi]
    return dict(**info,status='estimated',cluster_warning=ng<10,terms=terms,diagnostics=diag,estimates=out)

def model_set(d):
    result={}
    late=d.loc[(d.t0>=1440)&d.iv_a.notna()]
    mixed=d.groupby('h').minus3.transform('nunique')==2
    for key,spec,g,ridge in [('full','full',d,.5),('basic','basic',d,.5),('low_penalty','full',d,.1),
                            ('mixed','full',d.loc[mixed],.5),('late','full',late,.5),('apache','ap',late,.5)]:
        if spec=='ap' and (len(late)==0 or late.iv_a.isna().any() or late.t0.min()<1440):
            if len(late)>0:raise ValueError('Apache time alignment')
        result[key]={ep:fit(g,ep,spec,ridge) for ep in 'ab'}
    return result

def analyze(con):
    cohorts,sites=coverage(con)
    for stmt in (HERE/'features.sql').read_text(encoding='utf8').split(';'):
        if stmt.strip():con.execute(stmt)
    d=con.execute('SELECT * FROM analytic ORDER BY h,t0,score,age0,gap').df()
    if not len(d):raise ValueError('Denominator mismatch')
    print('Feature extraction complete.',flush=True)
    out=dict(coverage=cohorts,sites=sites,features={},models={})
    for key in ('0','70','80'):
        pop=d.loc[100*d.n_map>=int(key)*d.n_site]
        out['features'][key]=features(pop)
        out['models'][key]=model_set(pop)
        print('Threshold complete',key,flush=True)
    return out
|'''[1:-1]

FILES['analysis/external/features.sql'] = r'''|-- Baseline action records at or before the index transition. No outcomes or later administration times.
CREATE TEMP TABLE base0 AS
SELECT f.*, CASE WHEN age='> 89' THEN 90 ELSE try_cast(age AS INTEGER) END AS age0,
       CASE WHEN gender IN ('Female','Male') THEN gender ELSE 'Other/unknown' END AS sex,
       coalesce(unittype,'Unknown') AS unit
FROM f0 f JOIN e_patient p ON f.sid=p.patientunitstayid::INTEGER WHERE risk;

CREATE TEMP TABLE tx AS
SELECT sid,
       bool_or(regexp_matches(lower(treatmentstring),'[|]mechanical ventilation([|]|$)')) AS mv
FROM e_treatment t JOIN base0 b ON b.sid=t.patientunitstayid::INTEGER
WHERE treatmentoffset::INTEGER BETWEEN greatest(t0-360,0) AND t0
GROUP BY sid;

CREATE TEMP TABLE air AS
SELECT sid,
       bool_or(airwaytype IN ('Oral ETT','Nasal ETT','Tracheostomy')) AS tube
FROM e_respiratoryCare r JOIN base0 b ON b.sid=r.patientunitstayid::INTEGER
WHERE respcarestatusoffset::INTEGER BETWEEN greatest(t0-360,0) AND t0
GROUP BY sid;

CREATE TEMP TABLE rx AS
WITH i AS (
 SELECT sid, lower(trim(drugname)) AS med, infusionoffset::INTEGER AS t, t0,
        try_cast(drugrate AS DOUBLE) AS dose, try_cast(infusionrate AS DOUBLE) AS flow
 FROM e_infusionDrug d JOIN base0 b ON d.patientunitstayid::INTEGER=b.sid
 WHERE infusionoffset::INTEGER BETWEEN greatest(0,t0-360) AND t0
), doses AS (
 SELECT *, t>=t0-120 AS recent,
 ((dose IS NOT NULL AND isfinite(dose) AND dose>0)
    OR (dose IS NULL AND isfinite(flow) AND flow>0)) AND NOT regexp_matches(med,'volume|ivf infused|flush') AS running
 FROM i
)
SELECT sid,
       bool_or(recent) AS feed2,
       bool_or(recent AND running AND regexp_matches(med,'^(norepinephrine|noradrenaline|levophed|epinephrine|adrenaline|phenylephrine|neo-synephrine|vasopressin|dopamine|dobutamine|milrinone)([^a-z]|$)')) AS vaso,
       bool_or(recent AND running AND regexp_matches(med,'^(propofol|diprivan)([^a-z]|$)')) AS prop,
       bool_or(recent AND running AND regexp_matches(med,'^(dexmedetomidine|precedex)([^a-z]|$)')) AS dex,
       bool_or(recent AND running AND regexp_matches(med,'^(midazolam|versed|lorazepam|ativan)([^a-z]|$)')) AS benzo,
       bool_or(recent AND running AND regexp_matches(med,'^(fentanyl|sublimaze|morphine|hydromorphone|dilaudid)([^a-z]|$)')) AS opioid,
       bool_or(running AND regexp_matches(med,'^(cisatracurium|nimbex|vecuronium|rocuronium)([^a-z]|$)')) AS nmba
FROM doses GROUP BY sid;

CREATE TEMP TABLE ap AS
SELECT sid,
       CASE WHEN count(distinct try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IVa')=1
            THEN max(try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IVa') END AS score4a,
       CASE WHEN count(distinct try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IV')=1
            THEN max(try_cast(apachescore AS DOUBLE)) FILTER (WHERE apacheversion='IV') END AS score4
FROM e_apachePatientResult a JOIN base0 b ON a.patientunitstayid::INTEGER=b.sid
GROUP BY sid;

CREATE TEMP TABLE analytic AS
SELECT b.* EXCLUDE(sid), (b.score=-3)::INTEGER AS minus3,
       (b.prev_score=-5)::INTEGER AS prev5, (b.t0-b.prev)/60. AS gap,
       (tx.sid IS NOT NULL)::INTEGER AS tx6, (air.sid IS NOT NULL)::INTEGER AS air6,
       coalesce(tx.mv,false)::INTEGER AS mv6, coalesce(air.tube,false)::INTEGER AS tube6,
       (coalesce(tx.mv,false) OR coalesce(air.tube,false))::INTEGER AS mvproxy,
       (rx.sid IS NOT NULL)::INTEGER AS feed6, coalesce(rx.feed2,false)::INTEGER AS feed2,
       coalesce(rx.vaso,false)::INTEGER AS vaso2, coalesce(rx.prop,false)::INTEGER AS prop2,
       coalesce(rx.dex,false)::INTEGER AS dex2,coalesce(rx.benzo,false)::INTEGER AS benzo2,
       coalesce(rx.opioid,false)::INTEGER AS opioid2, coalesce(rx.nmba,false)::INTEGER AS nmba6,
       CASE WHEN score4a>=0 THEN score4a END AS iv_a,
       CASE WHEN score4>=0 THEN score4 END AS iv
FROM base0 b LEFT JOIN tx USING(sid) LEFT JOIN air USING(sid) LEFT JOIN rx USING(sid)
LEFT JOIN ap USING(sid);
|'''[1:-1]

FILES['analysis/external/scan.py'] = r'''|"""Run against licensed inputs locally. Only aggregate statistics leave the analysis process."""
import argparse
from pathlib import Path
import os, sys, json, time, tempfile, hashlib
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'
HERE=Path(__file__).resolve().parent
PRIOR=HERE.parent/'core'
sys.path[:0]=[str(PRIOR/'eicu'),str(PRIOR/'main')]
def view(con, data, name):
    file=(data/(name+'.csv.gz')).resolve().as_posix().replace("'","''")
    con.execute(f"""CREATE VIEW e_{name} AS SELECT * FROM read_csv('{file}',
       header=true, all_varchar=true, delim=',', quote='"', escape='"', sample_size=1000,strict_mode=true)""")

def setup(con, data):
    from recompute import summarize
    for name in ['patient','nurseCharting','treatment','respiratoryCare','infusionDrug','apachePatientResult']:
        view(con,data,name)
    for file in ('cohort.sql','endpoints.sql'):
        con.execute((PRIOR/'eicu'/file).read_text(encoding='utf-8-sig'))
    observed=summarize(con)
    if not observed['selection']:raise ValueError('Empty cohort')
    print('Cohort selection',observed['selection'],flush=True)
    con.execute("""CREATE TEMP TABLE keys0 AS
       SELECT p.sid,p.h,p.t0,p.score,p.depth,p.landmark AS risk,p.followup,
       p.minute_a,p.minute_b,p.outcome_a,p.outcome_b,
       p.origin IN ('yes','no') OR p.valid_a IS NOT NULL AS explicit_result,
       p.at_na OR p.na_time IS NOT NULL AS has_na,
       explicit_result OR has_na AS covered,
       max(m.t) AS prev,arg_max(m.score,m.t) AS prev_score
       FROM paths p JOIN mapped m ON p.sid=m.sid AND m.t<p.t0 AND m.score BETWEEN -5 AND 4
       GROUP BY ALL""")
    con.execute("""CREATE TEMP TABLE f0 AS SELECT *,
       countif(covered) OVER(PARTITION BY h) AS n_map,
       count(*) OVER(PARTITION BY h) AS n_site FROM keys0""")
    con.execute("DROP TABLE mapped")
    for cutoff in (0,70,80):
        r=con.execute(f"""SELECT count(distinct h), count(*), countif(covered), countif(risk),
        countif(risk AND outcome_a='unmapped'),countif(risk AND NOT covered)
        FROM f0 WHERE 100*n_map>={cutoff}*n_site""").fetchone()
        print('Threshold',cutoff,[x if x==0 or x>=11 else '<11' for x in r],flush=True)

def run():
    import duckdb
    ap=argparse.ArgumentParser()
    ap.add_argument('--data',type=Path,required=True)
    ap.add_argument('--scratch',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--prepare',action='store_true',help='Stop after checking the original cohort')
    arg=ap.parse_args()
    if arg.output.exists():raise FileExistsError('Use a new output file')
    started=time.time()
    with tempfile.TemporaryDirectory(prefix='ec_',dir=arg.scratch) as tmp:
        with duckdb.connect(':memory:', config={'memory_limit':'1100MB','threads':2,'temp_directory':tmp,
                                  'preserve_insertion_order':False}) as db:
            db.execute('SET enable_progress_bar=false')
            print('Started licensed cohort scan',flush=True)
            setup(db,arg.data)
            print('Cohort checked at',round(time.time()-started),'seconds',flush=True)
            if not arg.prepare:
                from analysis import analyze
                out=analyze(db)
                arg.output.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=1),encoding='utf8')
                print('Completed in',round(time.time()-started),'seconds')

if __name__=='__main__':
    try:
        run()
    except Exception as error:
        import traceback
        print(type(error).__name__,'during local computation. Source content suppressed.',
              [(Path(f.filename).name,f.lineno) for f in traceback.extract_tb(error.__traceback__)])
        raise SystemExit(1)
|'''[1:-1]

FILES['analysis/external/synthetic_test.py'] = r'''|"""Fabricated checks for timing, coverage grouping, model gradients and small samples."""
import scan
import analysis as a
import duckdb
import numpy as np
import pandas as pd

def test_sql():
    with duckdb.connect(':memory:') as db:
        db.execute("""
        CREATE TEMP TABLE f0 AS SELECT 1 sid, 150 t0, true risk;
        CREATE TEMP TABLE e_patient AS SELECT 1 patientunitstayid, '60' age, 'Female' gender, 'Surgical' unittype;
        CREATE TEMP TABLE e_treatment AS SELECT 1 patientunitstayid, 0 treatmentoffset, 'pulmonary|ventilation and oxygenation|non-invasive ventilation' treatmentstring;
        CREATE TEMP TABLE e_respiratoryCare AS SELECT 1 patientunitstayid, 151 respcarestatusoffset, 'Oral ETT' airwaytype;
        CREATE TEMP TABLE e_apachePatientResult AS SELECT 1 patientunitstayid, 'IVa' apacheversion, '70' apachescore;
        CREATE TEMP TABLE e_infusionDrug(patientunitstayid INTEGER, infusionoffset INTEGER, drugname VARCHAR, drugrate VARCHAR, infusionrate VARCHAR);
        INSERT INTO e_infusionDrug VALUES (1,30,'Norepinephrine (mcg/min)','5',NULL),
          (1,29,'Propofol (mcg/kg/min)','5',NULL),(1,151,'Propofol (mcg/kg/min)','15',NULL),
          (1,50,'Lorazepam','0','20'),(1,150,'Precedex',NULL,'1.1'),(1,90,'Fentanyl volume','5',NULL);
        ALTER TABLE f0 ADD COLUMN score INTEGER DEFAULT -3;
        ALTER TABLE f0 ADD COLUMN prev INTEGER DEFAULT 15;
        ALTER TABLE f0 ADD COLUMN prev_score INTEGER DEFAULT -5;
        """)
        db.execute((a.HERE/'features.sql').read_text(encoding='utf8'))
        row=db.execute('SELECT mvproxy,vaso2,prop2,benzo2,dex2,opioid2,iv_a FROM analytic').fetchone()
        assert row==(0,1,0,0,1,0,70)

def test_regression():
    rng=np.random.default_rng(1729)
    n=640
    x=pd.DataFrame(dict(h=np.arange(n)%12,sex=np.where(rng.integers(2,size=n),'Female','Male'),
      unit=np.where(rng.integers(2,size=n),'icu','other'),minus3=rng.integers(2,size=n),
      age0=rng.integers(18,91,size=n),prev5=rng.integers(2,size=n),gap=rng.uniform(.1,6,n),
      t0=rng.integers(10,4800,size=n),iv_a=rng.normal(90,8,size=n)))
    for k in a.FEATURES:x[k]=rng.integers(2,size=n)
    for ep in 'ab':
        x['minute_'+ep]=rng.choice([1,120,121,360,601,720],n)
        x['outcome_'+ep]=rng.choice(a.CAUSES+['unmapped'],size=n)
    fit=a.fit(x,'a')['estimates']
    assert np.allclose(np.array(fit['positive'][:3])+fit['negative'][:3],fit['valid'][:3])
    assert a.fit(x.iloc[0:0],'a')['status']=='insufficient_overlap'
    assert a.fit(x.assign(h=1),'a')['estimates']['valid'][3:] == [None]*3
    assert a.model_set(x)['apache']['b']['n']==(x.t0>=1440).sum()
    # The gradient of the standardized cumulative incidence includes prior survival.
    xx,_=a.matrix(x.iloc[:60],'basic')
    b=rng.normal(0,.06,(4,xx.shape[1]+10))
    w=np.eye(4)
    _,grad=a.predict(xx,b,w)
    eps=1e-6
    for i in (0,8,22,b.size-1):
        step=np.zeros_like(b)
        step.flat[i]=eps
        diff=(a.predict(xx,b+step,w)[0]-a.predict(xx,b-step,w)[0]).mean(0)/(2*eps)
        assert np.max(abs(diff-grad[:,i]))<1e-7

if __name__=='__main__':
    test_sql()
    test_regression()
    print('PASS: synthetic timing, mapping, sparse groups, clustered estimates and gradients.')
|'''[1:-1]

FILES['analysis/extract.py'] = r'''|"""Build the analysis cohort in protected storage."""
from pathlib import Path
import sys, argparse, duckdb, time
HERE=Path(__file__).resolve().parent
P=HERE/'core'
def setup():
    a=argparse.ArgumentParser()
    a.add_argument('--root',type=Path,required=True)
    a.add_argument('--private',type=Path,required=True)
    a.add_argument('--part',choices=['cohort','lab','support','all'],default='all')
    args=a.parse_args()
    local=args.private.resolve()
    assert not local.is_relative_to(HERE)
    local.mkdir(exist_ok=True,parents=True)
    db=duckdb.connect(config={'memory_limit':'2600MB','threads':3,'preserve_insertion_order':False,'temp_directory':(local/'spill').as_posix()})
    db.execute("set enable_progress_bar=false")
    for part,ts in [('icu','chartevents icustays inputevents procedureevents outputevents d_items'),('hosp','admissions services patients diagnoses_icd labevents d_labitems')]:
        for t in ts.split():
            f=(args.root/part/(t+'.csv.gz')).as_posix().replace("'","''")
            db.execute(f"""create view m_{t} as select * from read_csv('{f}', all_varchar=true,header=true,delim=',',quote='"',escape='"',sample_size=1000)""")
    return db, local,args.part
def run():
    db,d,part=setup()
    start=time.time()
    def log(s):print(round(time.time()-start),s,flush=True)
    def export(q,f):
        path=(d/(f+'.parquet')).as_posix().replace("'","''")
        db.execute(f"copy ({q}) to '{path}' (format parquet,compression zstd)")
        log('Saved restricted '+f)
    if part in ('all','cohort'):
        items="220181 220052 220339 223835 220224 220277 223901 223900 220739 220179 224700 224695 220045 220210 224690 223761 223762 220050 220051 220180 225312 224685 224686 224687 224688 224689 223849 229314 223848 224792 224794 224795 224797 224799 224800 226512 224639 226707 226730 220621 225664 226732 224680 227582 227583 225690 229315 229316 229317 224696 224697 229314"
        codes=','.join("'"+i+"'" for i in sorted(set(items.split())))
        q=(P/'main/source.sql').read_text().replace("'226732');","'226732',"+codes+");").replace('TEMP TABLE ce AS','TEMP TABLE allce AS')
        db.execute(q.split(';')[0])
        db.execute("create temp table ce as select * from allce where i in(228096,228332,223902,228414,226732)")
        export("select * from allce where i not in (228096,228332,223902,228414)",'phys')
        db.execute("drop table allce")
        db.execute(q.split(';',1)[1]);log('Source ready')
        db.execute((P/'main/derive.sql').read_text())
        export("select * from cm where lo between 2014 and 2022",'index')
        assert db.execute("select count(*)>=sum(lm) and sum(lm)>0 from cm where lo<=2022").fetchone()[0]
        db.execute((P/'med/medication.sql').read_text(encoding='utf-8-sig'))
        db.execute((P/'main/followup.sql').read_text())
        export('select * from landmarks where lo<=2022','risk')
        export('select * from visits','visits')
        export('select * from cam','cam')
        export('select * from vent','vent')
    if part in ('all','lab'):
        export("""select subject_id::int s, hadm_id::int hadm,charttime::timestamp t,storetime::timestamp entered,itemid::int i,try_cast(valuenum as double) n,
              case when itemid='52033' then value end as specimen, specimen_id::bigint specimen_id
              from m_labevents where itemid in ('50912','51265','50885','50821','50816','52033','50813','50820','50818','50882','50971','50983','51006','51300','51301','51221','50931','50862','50893','50902','50809','50822','50824','50810','50811','50817','50802','51222','50868')""",'labs')
    if part in ('all','support'):
        export("""select stay_id::int id,itemid::int i,starttime::timestamp st,endtime::timestamp en,storetime::timestamp entered,
        case when itemid='221906' and rateuom='mg/kg/min' and try_cast(patientweight as double) is distinct from 1 then try_cast(rate as double)*1000 else try_cast(rate as double) end as rate,
        case when itemid='221906' and rateuom='mg/kg/min' then 'mcg/kg/min' else rateuom end as rateuom,rateuom as original_uom, try_cast(amount as double) amount, statusdescription status,ordercategorydescription cat
        from m_inputevents where itemid in ('221906','221289','222315','221749','221662','221653','222168','225150','229420','221668','221385','221744','225942','225972','221833','225154','221555','222062','229233')""",'press')
        export("""select stay_id::int id,charttime::timestamp t,storetime::timestamp entered,itemid::int i,try_cast(value as double) n from m_outputevents""",'outputs')
    db.close()
if __name__=='__main__':run()
|'''[1:-1]

FILES['analysis/prepare_features.py'] = r'''|"""Private data joins. Keep every parquet in the credentialed environment."""
from extract import setup,HERE,P
import time
def main():
    db,d,part=setup()
    def use(name,file):
        path=(d/(file+'.parquet')).as_posix().replace("'","''")
        db.execute(f"create view {name} as select * from read_parquet('{path}')")
    def save(q,name):
        path=(d/(name+'.parquet')).as_posix().replace("'","''")
        db.execute(f"copy ({q}) to '{path}' (format parquet)")
    for name in ['index','phys','labs','press','outputs','vent','cam','visits']:
        use('idx' if name=='index' else name,name)
    for q in (HERE/'clinical.sql').read_text(encoding='utf8').split(';'):
        if q.strip():
            db.execute(q)
            print('Completed',q.split('create temp table ')[-1].split()[0],flush=True)
    assert db.execute('select count(*)=count(distinct id) and count(*)=(select count(*) from idx) from features').fetchone()[0]
    save('select * from features','organs')
    db.execute("""create temp table audit as with c as(
    select a.id,
     bool_or(x.val in ('Positive','Negative')) as any12,
     bool_or(x.val in ('Positive','Negative') and x.rnow>=-2) as anystrict,
     bool_or(x.val='UTA') as anyuta,
     min(x.t) filter(x.val in ('Positive','Negative') and x.t>a.t0) as firstread
    from idx a left join cam x on x.id=a.id and x.t between a.t0 and least(a.t0+interval 12 hour,a.exit_icu, a.died48)
    group by a.id), v as(
    select id, count(*) filter (before_departure and observed and current_score>=-3) as eligible,
     count(*) filter (before_departure and observed and current_score>=-3 and val in ('Positive','Negative')) as paired,
     count(*) filter (before_departure and observed and current_score=-3) as boundary,
     count(*) filter (before_departure and observed and current_score>=-3 and val='UTA') as unable
    from visits group by id)
    select c.* exclude(firstread),coalesce(eligible,0) eligible,coalesce(paired,0) paired,coalesce(boundary,0) boundary,coalesce(unable,0) unable
    from c left join v using(id)""")
    save('select * from audit','audit')
    db.execute('create view recovery as select * from idx')
    db.execute((P/'med/medication.sql').read_text(encoding='utf-8-sig'))
    save('select * from meds','allmeds')
    db.close()
if __name__=='__main__':main()
|'''[1:-1]

FILES['analysis/recorded.py'] = r'''|"""Restrict clinical support markers to available entries, as a separate time audit."""
from extract import setup,P,HERE
from analysis import fit,conditional,save,desc
import pandas as pd
def main():
    db,d,_=setup()
    for t in ['index','risk','press','phys','derived','organs','visits']:
        db.execute("create view x"+t+" as select * from read_parquet('"+(d/(t+'.parquet')).as_posix().replace("'","''")+"')")
    db.execute('create view recovery as select * from xrisk')
    q=(P/'med/medication.sql').read_text(encoding='utf-8-sig')
    assert q.count('FROM m_inputevents e')==1
    db.execute(q.replace('FROM m_inputevents e','FROM m_inputevents e JOIN xrisk x ON e.stay_id::int=x.id AND e.storetime::timestamp<=x.t0'))
    db.execute("""create temp table vs as
    with mv as (select distinct x.id from xrisk x join m_procedureevents e on e.stay_id::int=x.id
     where e.itemid='225792' and e.statusdescription<>'Rewritten' and e.starttime::timestamp<=x.t0 and e.endtime::timestamp>x.t0 and e.storetime::timestamp<=x.t0
     union select distinct x.id from xrisk x join xphys e using(id) where e.i=226732 and e.entered<=x.t0 and trim(e.v)='Endotracheal tube'
     and e.t between greatest(x.t0-interval 6 hour,x.admit) and x.t0),
     dr as (select p.id,
     bool_or(p.i in (221555,222062,229233) and p.en>=a.t0-interval 6 hour) as nmb,
     max(rate) filter(i=221662 and rateuom='mcg/kg/min' and p.st<a.t0 and p.cat='Continuous Med' and p.status<>'Bolus') as dopamine,
     max(rate) filter(i in(221289,221906) and rateuom='mcg/kg/min' and p.st<a.t0 and p.cat='Continuous Med' and p.status<>'Bolus') as adr,
     max(rate) filter(i=221653 and p.st<a.t0 and p.cat='Continuous Med' and p.status<>'Bolus') as dobu
     from xpress p join xrisk a using(id) where p.st<=a.t0 and p.entered<=a.t0 and p.status<>'Rewritten' and p.amount>0
     and p.en>greatest(a.admit,a.t0-interval 24 hour) group by p.id)
    select a.id, mv.id is not null as mv_final,coalesce(dr.nmb,false) as nmb6,
    case when dopamine>15 or adr>.1 then 4 when dopamine>5 or adr>0 then 3 when dopamine>0 or dobu>0 then 2 when o.maplow<70 then 1 when o.maplow is not null then 0 end as scv
    from xrisk a join xorgans o using(id) left join mv using(id) left join dr using(id)""")
    t=db.execute("""select a.* exclude(nmb6,mv_final),m.* exclude(id),v.* exclude(id),f.* exclude(id),
      o.* exclude(id,vaso,scv),o.vasovis as vaso
      from xindex a join meds m using(id) join vs v using(id) join xderived f using(id) join xorgans o using(id)
      order by a.id""").df()
    v=db.execute("select * from xvisits order by id,h").df()
    assert len(t)>0
    db.close()
    r={'m':{ep:fit(t,'new',ep.lower()) for ep in 'AB'},'checks':conditional(t,v,'new'),
        'counts':{k:int(t[k].sum()) for k in ('mv_final','nmb6','prop_on','dex_on','benzo_on','opioid_on','vaso')}}
    save(HERE/'recorded.json',r)
    print('Recorded support sensitivity complete')
if __name__=='__main__':main()
|'''[1:-1]

FILES['analysis/requirements.txt'] = r'''|duckdb==2.0.1
numpy==2.5.5
pandas==3.1.2
scipy==1.18.1
|'''[1:-1]

FILES['analysis/unit_check.py'] = r'''|"""Aggregate unit audit. No identifiers are emitted."""
from pathlib import Path
import argparse,duckdb,json
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--private',type=Path,required=True)
    loc=p.parse_args().private
    c=duckdb.connect(config={'threads':2,'memory_limit':'1GB'})
    c.execute("set enable_progress_bar=false")
    for k in ('index','labs','press'):
        c.execute("create view x"+k+" as select * from read_parquet('"+(loc/(k+'.parquet')).as_posix().replace("'","''")+"')")
    counts=c.execute("""select count(*),count(*) filter(l.n between 0.2 and 1),count(*) filter(l.n between 20 and 100)
    from xlabs l join xindex a using(s) where l.i=50816 and l.t>=a.t0-interval 24 hour and l.t<a.t0 and l.entered<=a.t0 and l.n is not null""").fetchone()
    press=c.execute("""select p.i,original_uom,count(*) from xpress p join xindex a using(id)
      where p.i in(221662,221289,221906) and p.cat='Continuous Med' and rate>0 and isfinite(rate) and amount>0 and isfinite(amount) and p.status not in ('Rewritten','Bolus')
      and p.st<a.t0 and p.en>greatest(a.admit,a.t0-interval 24 hour) and p.st<p.en group by 1,2 order by 1,2""").fetchall()
    def safe(n):return '<11' if 0<n<11 else n
    x=dict(gas=[safe(k) for k in counts],pressor=[[a,b,safe(z)] for a,b,z in press])
    (Path(__file__).parent/'units.json').write_text(json.dumps(x,indent=2),encoding='utf8')
    print(x)
if __name__=='__main__':main()
|'''[1:-1]

FILES['curves.py'] = r'''|"""Authorized local recomputation of interval risks and active sedative strata."""
from pathlib import Path
import argparse,sys,os,json
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H/'analysis'))
from analysis import M,baseline,np,pd,duckdb,load,save
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--private',type=Path,required=True)
    ap.add_argument('--out',type=Path,default=H/'extra.json')
    args=ap.parse_args()
    assert not args.private.resolve().is_relative_to(H)
    db=duckdb.connect(config={'threads':2,'memory_limit':'1GB'})
    def get(k):return db.execute('select * from read_parquet(?) order by id',[(args.private/(k+'.parquet')).as_posix()]).df()
    d=get('risk')
    for key in ['derived','organs']:
        d=d.merge(get(key),on='id',validate='1:1')
    db.close()
    assert len(d)>0 and d.id.is_unique and d.score.min()>=-3
    reference=load('primary.json')
    r=dict(curves={},active={})
    orig=M.baseline
    M.baseline=lambda d,drugs='full',interaction='':baseline(d,drugs,interaction,'new')
    d['group']=M.group(d.assign(**{k+'_inf2':d[k+'_on'] for k in M.DRUGS[:3]}))
    for ep in 'AB':
        z={}
        z['0']={k:[0.]*6 for k in ['valid',*M.CAUSE]}
        x,names=baseline(d)
        ts=d['h'+ep.lower()].fillna(12).to_numpy()
        obs,k=np.where(ts[:,None]>np.arange(0,12,2))
        a=M.interval(x[obs],k,6)
        y=np.column_stack([(d['e'+ep.lower()].to_numpy()[obs]==v)&(ts[obs]<=(k+1)*2) for v in M.CAUSE]).astype(float)
        b,h,res,diag=M.train(a,y)
        for t in range(2,13,2):
            risk=[];grad=[]
            for lvl in (1,0):
                p,g,_=M.pred(M.set_depth(x,names,lvl),b,6,until=t//2)
                risk.append(p);grad.append(g)
            diff=risk[0]-risk[1]
            phi=M.influence(a,h,res,grad[0]-grad[1],obs,len(d))+(diff-diff.mean(0))/len(d)
            f=M.cluster(d,phi)
            z[str(t)]={k:[float(risk[0][:,i].mean()),float(risk[1][:,i].mean()),*M.ci(diff[:,i].mean(),f[i])] for i,k in enumerate(['valid',*M.CAUSE])}
        for k in z['12']:
            assert np.allclose(z['12'][k],reference['models']['new'][ep]['est'][k][:6],rtol=0,atol=1e-9),k
            if ep=='A':
                for tt in ('2','4'):assert np.allclose(z[tt][k],reference['early'][tt][k],rtol=0,atol=1e-9)
        r['curves'][ep]=z
        result=M.fit(d,ep.lower(),interaction='drug')[0]
        assert result['strata']['combo']['n']==247
        r['active'][ep]=result
        print(ep,'all marginal risks agree with reference estimates',flush=True)
    M.baseline=orig
    save(args.out,r)
if __name__=='__main__':main()

|'''[1:-1]

FILES['verify_all.py'] = r'''|"""Check source integrity and exercise synthetic cohorts without clinical inputs."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def verify():
    if not __debug__:
        raise RuntimeError("Run without Python optimisation to enable assertions.")
    for item in (ROOT / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        digest, name = item.split("  ", 1)
        path = ROOT / name
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError("Checksum mismatch for " + name)
        if name.endswith(".py"):
            compile(raw, name, "exec")
    sql = ROOT / "analysis/derived/sql"
    for name, digest in json.loads((sql / "upstream.json").read_text()).items():
        path = sql / Path(name).name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("Upstream SQL mismatch for " + name)
    tests = [
        ["core/main/synthetic_test.py"],
        ["core/med/synthetic_test.py"],
        ["core/eicu/synthetic_test.py", "--sql"],
        ["external/synthetic_test.py"],
    ]
    for test in tests:
        subprocess.run([sys.executable, "-B", *test], cwd=ROOT / "analysis", check=True)
    print("Source integrity and synthetic tests passed.")

if __name__ == "__main__":
    verify()
|'''[1:-1]


if __name__ == "__main__":
    write_source(FILES)
