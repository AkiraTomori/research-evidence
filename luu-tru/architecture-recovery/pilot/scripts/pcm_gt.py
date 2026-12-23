"""Dựng ground truth component + edge từ mô hình PCM (ArDoCo benchmark).
Edge A -> B = A cần (required role) một interface mà B cung cấp, lấy theo AssemblyConnector trong file .system
(đúng cách nối thực tế), kèm phương án phụ theo interface trong .repository.
Dùng: python3 -I pcm_gt.py <file.repository> <file.system | -  (không có .system)>  -> in JSON {components, edges_system, edges_interface}"""
import sys, json, xml.etree.ElementTree as ET
rep, sysf = sys.argv[1:3]
R = ET.parse(rep).getroot(); comps = {}; prov = {}; req = {}
for c in R.iter():
    if c.tag.endswith('components__Repository'):
        cid, name = c.get('id'), c.get('entityName'); comps[cid] = name
        for r in c:
            if r.tag.endswith('providedRoles_InterfaceProvidingEntity') and r.get('providedInterface__OperationProvidedRole'):
                prov.setdefault(r.get('providedInterface__OperationProvidedRole'), set()).add(name)
            if r.tag.endswith('requiredRoles_InterfaceRequiringEntity') and r.get('requiredInterface__OperationRequiredRole'):
                req.setdefault(name, set()).add(r.get('requiredInterface__OperationRequiredRole'))
e_if = sorted({(a, b) for a, ifs in req.items() for i in ifs for b in prov.get(i, ()) if a != b})
ctx = {}; e_sys = set()
S = ET.parse(sysf).getroot() if sysf != '-' else ET.Element('x')
for a in S.iter():
    if a.tag.endswith('assemblyContexts__ComposedStructure'):
        enc = a.find('encapsulatedComponent__AssemblyContext')
        href = enc.get('href') if enc is not None else a.get('encapsulatedComponent__AssemblyContext')
        ctx[a.get('id')] = comps.get(href.split('#')[-1], href) if href else None
for c in S.iter():
    if c.tag.endswith('connectors__ComposedStructure') and 'AssemblyConnector' in (c.get('{http://www.w3.org/2001/XMLSchema-instance}type') or ''):
        rq = c.get('requiringAssemblyContext_AssemblyConnector'); pv = c.get('providingAssemblyContext_AssemblyConnector')
        if rq and pv and ctx.get(rq) and ctx.get(pv) and ctx[rq] != ctx[pv]: e_sys.add((ctx[rq], ctx[pv]))
print(json.dumps({'components': sorted(set(comps.values())), 'edges_system': sorted(e_sys), 'edges_interface': e_if}, indent=1))
