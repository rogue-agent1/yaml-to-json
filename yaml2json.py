#!/usr/bin/env python3
"""yaml2json - YAML-like to JSON converter. Zero deps."""
import sys,json,re
def parse_yaml(text):
    result={};stack=[(result,-1)]
    for line in text.split('\n'):
        stripped=line.lstrip();indent=len(line)-len(stripped)
        if not stripped or stripped.startswith('#'):continue
        while len(stack)>1 and stack[-1][1]>=indent:stack.pop()
        if ':' in stripped:
            key,_,val=stripped.partition(':');key=key.strip();val=val.strip()
            if val:
                try:val=json.loads(val)
                except:pass
                stack[-1][0][key]=val
            else:
                new={};stack[-1][0][key]=new;stack.append((new,indent))
    return result
def main():
    src=open(sys.argv[1]).read() if len(sys.argv)>1 else sys.stdin.read()
    print(json.dumps(parse_yaml(src),indent=2))
if __name__=='__main__':main()
