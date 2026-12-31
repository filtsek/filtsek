"""render svg snippets side by side: render(out,[(svg,viewBox)],w)"""
import subprocess,json,sys,os
def render(out,items,w=520,bg='#fff',cols=None):
    json.dump(dict(out=out,items=items,w=w,bg=bg,cols=cols or len(items)),open(out+'.json','w'));subprocess.run(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shot.js'),out+'.json'],check=True)
