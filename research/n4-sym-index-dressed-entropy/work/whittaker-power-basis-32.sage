# Exact Kostka-Foulkes construction, evaluated at high precision before conversion.
import argparse, json, time, resource
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('--degree',type=int,default=18)
parser.add_argument('--max-rank',type=int,default=4)
parser.add_argument('--bits',type=int,default=240)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
started=time.monotonic()
CCprec=ComplexField(args.bits)
pparam=CCprec(-QQ(39)/510-CCprec.gen()*5*pi/102).exp()
SF=SymmetricFunctions(CCprec)
Qp=SF.hall_littlewood(t=pparam).Qp()
power=SF.p()
partitions=list(Partitions(args.degree))
lookup={tuple(shape):i for i,shape in enumerate(partitions)}
rows=[]
for shape in partitions:
    if len(shape)>args.max_rank:continue
    transformed=power(Qp[shape.conjugate()]).omega()
    entries=[]
    for cycle,coefficient in transformed:
        value=CCprec(coefficient)
        entries.append([lookup[tuple(cycle)],str(value.real()),str(value.imag())])
    rows.append({'shape':list(shape),'entry':entries})
    if len(rows)%10==0:
        print(json.dumps({'row':len(rows),'seconds':time.monotonic()-started}),flush=True)
result={'degree':args.degree,'max_rank':args.max_rank,'bits':args.bits,
        'p':{'real':str(pparam.real()),'imag':str(pparam.imag())},
        'power_partition':[list(shape) for shape in partitions],
        'row':rows,'elapsed_seconds':time.monotonic()-started,
        'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
args.output.write_text(json.dumps(result)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['row','power_partition']}),flush=True)
