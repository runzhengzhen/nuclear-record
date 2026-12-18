"""OOXML helper excerpt for plain-text paragraphs (not a DOCX CLI).
Exact helper functions extracted from the original review script; article text,
reviewer comments, source URLs, file paths and automatic file writes omitted.
Caller must supply ps (original paragraph list), rid (unused revision ID), stamp
(UTC timestamp) and changes (list). Only use replace on plain w:r/w:t paragraphs;
it removes unsupported inline objects, hyperlinks and comment anchors. Reanchor
comments explicitly in a project adapter. See handbook/writing-and-review.md in the project.
No project files are read or written on import. Dependency: lxml.
"""
from copy import deepcopy
from difflib import SequenceMatcher
from lxml import etree as E
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W14 = 'http://schemas.microsoft.com/office/word/2010/wordml'
W15 = 'http://schemas.microsoft.com/office/word/2012/wordml'
NS = {'w': W, 'w14': W14, 'w15': W15}
qn = lambda k: '{' + W + '}' + k
# Original caller-owned state; configure from a document copy before invoking.
ps = []
rid = 101
stamp = '2000-01-01T00:00:00Z'
changes = []

def node(k, **attrs):
    x=E.Element(qn(k))
    for a,v in attrs.items(): x.set(qn(a),str(v))
    return x

def text(p): return ''.join(p.xpath('.//w:t/text()',namespaces=NS))

def revision(kind):
    global rid
    x=node(kind,id=rid,author='Codex',date=stamp);rid+=1;return x

def run(s,props=None,deleted=False):
    r=node('r')
    if props is not None:r.append(deepcopy(props))
    t=node('delText' if deleted else 't');t.text=s
    if s[:1].isspace() or s[-1:].isspace():t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    r.append(t);return r

def default_props(p):
    for r in p.findall('w:r',NS):
        if r.find('w:t',NS) is not None and (r.find('w:t',NS).text or '').strip():
            rp=r.find('w:rPr',NS)
            if rp is not None:return deepcopy(rp)
    return deepcopy(ps[1].find('w:r/w:rPr',NS))

def replace(p,new,idx=None):
    old=text(p)
    if old==new:return
    props=default_props(p)
    segments=[];pos=0
    for r in p.findall('w:r',NS):
        st=''.join(r.xpath('.//w:t/text()',namespaces=NS))
        if st:segments.append((pos,pos+len(st),r.find('w:rPr',NS)));pos+=len(st)
    assert pos==len(old),(idx,pos,len(old))
    def addold(target,a,b,deleted=False):
        for start,end,rp in segments:
            x,y=max(start,a),min(end,b)
            if x<y:target.append(run(old[x:y],rp,deleted))
    for c in list(p):
        if c.tag!=qn('pPr'):p.remove(c)
    for op,a,b,c,e in SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
        if op=='equal':addold(p,a,b)
        else:
            if op in ('delete','replace'):
                v=revision('del');addold(v,a,b,True);p.append(v)
            if op in ('insert','replace'):
                v=revision('ins');v.append(run(new[c:e],props));p.append(v)
    changes.append({'paragraph':idx,'before':old,'after':new})

def delete_paragraph(p,idx):
    old=text(p)
    pp=p.find('w:pPr',NS)
    if pp is None:pp=node('pPr');p.insert(0,pp)
    pr=pp.find('w:rPr',NS)
    if pr is None:pr=node('rPr');pp.append(pr)
    pr.append(revision('del'))
    deletion=revision('del')
    for child in list(p):
        if child.tag==qn('pPr'):continue
        p.remove(child)
        for t in child.iter(qn('t')):t.tag=qn('delText')
        deletion.append(child)
    p.append(deletion)
    changes.append({'paragraph':idx,'before':old,'after':'','deleted_paragraph':True})

def serial(x):return E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
