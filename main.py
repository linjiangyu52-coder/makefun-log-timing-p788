import glob,re
p,=glob.glob('input/*');open(p.replace('in','out'),'w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(p).read())))))