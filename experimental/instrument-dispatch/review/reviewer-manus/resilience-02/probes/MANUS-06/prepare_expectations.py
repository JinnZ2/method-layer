#!/usr/bin/env python3
"""Static preparation only: no subject import, evaluation, or runtime probe."""
import sys
sys.dont_write_bytecode = True
import ast
import datetime
import hashlib
import json
import os
import pathlib
import platform
import shutil
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
SHA = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'

def dump(path, value, exclusive=False):
    with path.open('x' if exclusive else 'w', encoding='utf-8') as f:
        json.dump(value, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write('\n')

def node(t, req=None, paths=None, **kw):
    d = {'type': t, 'statement': kw.pop('statement', 'synthetic declared node')}
    if req is not None: d['requires'] = req
    if paths is not None: d['support_paths'] = paths
    d.update(kw)
    return d

def graph(**nodes): return {'nodes': nodes}

# This reference derives reachability by transitive closure, cycles by closure diagonals,
# and route overlap by an undirected connectivity search, not by subject traversal.
def reference(g, anchor):
    nodes = g['nodes']
    universe = set(nodes)
    adj = {}
    for n, d in nodes.items():
        adj[n] = set(d.get('requires', [])) | {x for p in d.get('support_paths', []) for x in p}
        universe.update(adj[n])
    for n in universe: adj.setdefault(n, set())
    closure = {n: set(adj[n]) for n in universe}
    changed = True
    while changed:
        changed = False
        for n in universe:
            expanded = closure[n] | set().union(*(closure[x] for x in closure[n]))
            if expanded != closure[n]: closure[n] = expanded; changed = True
    all_reached = set(closure.get(anchor, set())) | {anchor}
    has_cycle = any(n in closure[n] for n in all_reached)
    reached = all_reached - {anchor}
    terms = {}
    for n in sorted(reached):
        if not adj[n]: terms.setdefault(nodes.get(n, {}).get('type', 'MISSING_NODE'), []).append(n)
    unresolved = sorted(terms.get('ASSUMPTION', []) + terms.get('MISSING_NODE', []) + [n for n in terms.get('CONTRACT', []) if nodes[n].get('contract_status') != 'SETTLED'])
    subj = bool(terms.get('SUBJECT'))
    if has_cycle: foot = 'CIRCULAR'
    elif subj: foot = 'DEPENDS_ON_SUBJECT'
    elif unresolved: foot = 'UNRESOLVED'
    elif terms.get('CONTRACT'): foot = 'CONTRACT_DEPENDENT'
    elif terms and set(terms) <= {'AXIOM', 'DERIVATION', 'PHYSICAL', 'OBSERVATION'}: foot = 'GROUNDED'
    else: foot = 'UNRESOLVED'
    paths = nodes[anchor].get('support_paths', [])
    expanded_paths = [{n for x in p for n in ({x} | closure[x]) if nodes.get(n, {}).get('type') != 'AXIOM'} for p in paths]
    def components(sets):
        unseen = set(range(len(sets))); count = 0
        while unseen:
            count += 1; todo = [unseen.pop()]
            while todo:
                i = todo.pop()
                neighbors = {j for j in unseen if sets[i] & sets[j]}
                unseen -= neighbors; todo.extend(neighbors)
        return count
    def foundations(s):
        return {nodes[n].get('foundation_key', n) for n in s if n in nodes and not adj[n] and nodes[n].get('type') in {'AXIOM', 'DERIVATION', 'PHYSICAL', 'OBSERVATION'}}
    # Conditional evidentiary model: fixture keys denote the same independently stipulated source;
    # all mandatory requires belong to every support route; unknown/subject nodes are not external footing.
    mandatory = {n for x in nodes[anchor].get('requires', []) for n in ({x} | closure[x])}
    canonical_paths = [foundations({n for x in p for n in ({x} | closure[x])} | mandatory) for p in paths]
    external = foundations(reached)
    all_subjects = sorted(n for n in reached if nodes.get(n, {}).get('type') == 'SUBJECT')
    all_assumptions = sorted(n for n in reached if nodes.get(n, {}).get('type') == 'ASSUMPTION')
    all_open_contracts = sorted(n for n in reached if nodes.get(n, {}).get('type') == 'CONTRACT' and nodes[n].get('contract_status') != 'SETTLED')
    return {'declared_trace': {'anchor': anchor, 'terminals': terms, 'has_cycle': has_cycle, 'reaches_subject': subj, 'unresolved': unresolved, 'footing': foot, 'support_paths': len(paths), 'independent_paths': components(expanded_paths)}, 'work_order_model': {'external_foundation_keys': sorted(external), 'external_foundation_count': len(external), 'canonical_route_components_including_axioms_and_mandatory_requires': components(canonical_paths), 'all_reachable_subject_nodes': all_subjects, 'all_reachable_assumptions': all_assumptions, 'all_reachable_open_contracts': all_open_contracts}, 'reachable_ids': sorted(reached)}

def shared_reference(g, anchors):
    by = {}
    for a in anchors:
        for n in reference(g, a)['reachable_ids']: by.setdefault(n, []).append(a)
    return {n: sorted(v) for n, v in sorted(by.items()) if len(v) > 1}

cases = []
def add(cid, label, g, anchors=('A',), covers=(), assumptions=()):
    cases.append({'id': cid, 'label': label, 'graph': g, 'anchors': list(anchors), 'covers': list(covers), 'assumptions': list(assumptions)})

add('G01', 'Direct circularity', graph(A=node('ANCHOR', ['B']), B=node('DERIVATION', ['A'])), covers=['direct_circularity'])
add('G02', 'Indirect circularity', graph(A=node('ANCHOR', ['B']), B=node('DERIVATION', ['C']), C=node('DERIVATION', ['A'])), covers=['indirect_circularity'])
add('G03', 'Self dependency', graph(A=node('ANCHOR', ['A'])), covers=['self_dependency'])
add('G04', 'Shared foundational premise across anchors', graph(A=node('ANCHOR', ['L']), B=node('ANCHOR', ['R']), L=node('DERIVATION', ['P']), R=node('DERIVATION', ['P']), P=node('AXIOM')), anchors=('A','B'), covers=['shared_foundational_premises'])
add('G05', 'Multiple paths to one observation', graph(A=node('ANCHOR', paths=[['L'],['R']]), L=node('DERIVATION', ['P']), R=node('DERIVATION', ['P']), P=node('OBSERVATION')), covers=['multiple_paths_same_source','foundation_counting'])
add('G06', 'Missing dependency node', graph(A=node('ANCHOR', ['LOST'])), covers=['missing_nodes'])
add('G07', 'Disconnected grounded anchors and irrelevant cycle', graph(A=node('ANCHOR', ['P']), B=node('ANCHOR', ['Q']), P=node('OBSERVATION'), Q=node('PHYSICAL'), X=node('DERIVATION', ['Y']), Y=node('DERIVATION', ['X'])), anchors=('A','B'), covers=['disconnected_components'])
add('G08', 'Terminal unresolved assumption', graph(A=node('ANCHOR', ['U']), U=node('ASSUMPTION')), covers=['unresolved_assumptions'])
add('G09', 'Mixed grounded and ungrounded OR paths', graph(A=node('ANCHOR', paths=[['P'],['U']]), P=node('OBSERVATION'), U=node('ASSUMPTION')), covers=['mixed_grounded_ungrounded','foundation_counting'])
add('G10', 'Duplicated representations of one stipulated source', graph(A=node('ANCHOR', paths=[['P1'],['P2']]), P1=node('OBSERVATION', foundation_key='same_source', statement='same underlying premise'), P2=node('OBSERVATION', foundation_key='same_source', statement='same underlying premise')), covers=['different_representations','node_duplication','foundation_counting'], assumptions=['foundation_key equality is stipulated in this synthetic fixture, not discovered from statements'])
add('G11', 'Terminal investigated implementation dependency', graph(A=node('ANCHOR', ['S']), S=node('SUBJECT')), covers=['investigated_implementation'])
add('G12', 'Two stipulated independent external observations', graph(A=node('ANCHOR', paths=[['P'],['Q']]), P=node('OBSERVATION'), Q=node('OBSERVATION')), covers=['foundation_counting'])
add('G13', 'Repeated same observation path', graph(A=node('ANCHOR', paths=[['P'],['P']]), P=node('OBSERVATION')), covers=['node_duplication','foundation_counting'])
add('G14', 'Repeated same AXIOM path', graph(A=node('ANCHOR', paths=[['P'],['P']]), P=node('AXIOM', foundation_key='same_premise')), covers=['shared_foundational_premises','representation_sensitivity','foundation_counting'])
add('G15', 'Same stipulated premise represented as DERIVATION', graph(A=node('ANCHOR', paths=[['P'],['P']]), P=node('DERIVATION', foundation_key='same_premise')), covers=['representation_sensitivity'], assumptions=['Changing type changes the declared structural rule; only the external stipulated premise remains the same'])
base = cases[4]['graph']
rename = {'A':'anchor renamed/α','L':'z/right','R':'x:left','P':'Ω source'}
renamed = {'nodes': {rename[n]: {**d, **({'requires':[rename[x] for x in d['requires']]} if 'requires' in d else {}), **({'support_paths':[[rename[x] for x in p] for p in d['support_paths']]} if 'support_paths' in d else {})} for n,d in base['nodes'].items()}}
add('G16', 'Bijective Unicode and punctuation identifier renaming', renamed, anchors=(rename['A'],), covers=['renamed_identifiers'])
add('G17', 'Path and dictionary order permutation', {'nodes': {n:d for n,d in reversed(list(base['nodes'].items()))} | {}}, covers=['representation_sensitivity'])
cases[-1]['graph']['nodes']['A'] = node('ANCHOR', paths=[['R'],['L']])
add('G18', 'Nonterminal investigated implementation', graph(A=node('ANCHOR', ['S']), S=node('SUBJECT', ['P']), P=node('AXIOM')), covers=['investigated_implementation','nonterminal_subject'], assumptions=['Requiring the SUBJECT node retains a dependency on subject even if that node declares upstream premises; broader work-order model, terminal-only doc rule kept separately'])
add('G19', 'Nonterminal unresolved assumption', graph(A=node('ANCHOR', ['U']), U=node('ASSUMPTION', ['P']), P=node('AXIOM')), covers=['unresolved_assumptions','nonterminal_assumption'], assumptions=['Adding a premise does not resolve ASSUMPTION status; terminal-only doc rule kept separately'])
add('G20', 'Nonterminal OPEN operational contract', graph(A=node('ANCHOR', ['C']), C=node('CONTRACT', ['P'], contract_status='OPEN'), P=node('AXIOM')), covers=['unresolved_assumptions','nonterminal_contract'], assumptions=['An OPEN contract stays open despite upstream premise; terminal-only doc rule kept separately'])
add('G21', 'SETTLED terminal contract', graph(A=node('ANCHOR', ['C']), C=node('CONTRACT', contract_status='SETTLED')), covers=['contract_dependent'])
add('G22', 'Terminal anchor is not its own footing', graph(A=node('ANCHOR', ['B']), B=node('ANCHOR')), covers=['ungrounded_anchor'])
add('G23', 'Anchor without dependencies', graph(A=node('ANCHOR')), covers=['empty_anchor'])
add('G24', 'Two empty declared support paths', graph(A=node('ANCHOR', paths=[[],[]])), covers=['empty_paths','foundation_counting'], assumptions=['An empty claimed route contains no empirical external foundation; tautology semantics not settled'])
add('G25', 'Transitive merging of initially disjoint routes', graph(A=node('ANCHOR', paths=[['P'],['Q'],['P','Q']]), P=node('OBSERVATION'), Q=node('OBSERVATION')), covers=['transitive_merging'])
add('G26', 'Common mandatory premise omitted from route metric', graph(A=node('ANCHOR', ['R'], paths=[['P'],['Q']]), P=node('OBSERVATION'), Q=node('OBSERVATION'), R=node('OBSERVATION')), covers=['shared_foundational_premises','foundation_counting','and_or_semantics'], assumptions=['requires are AND prerequisites and belong to every viable support alternative'])
add('G27', 'Grounded OR alternative plus circular alternative', graph(A=node('ANCHOR', paths=[['P'],['D']]), P=node('OBSERVATION'), D=node('DERIVATION', ['D'])), covers=['mixed_grounded_ungrounded','and_or_semantics','cycle_precedence'])
add('G28', 'Canonicalized duplicate source uses one identifier', graph(A=node('ANCHOR', paths=[['P'],['P']]), P=node('OBSERVATION', foundation_key='same_source', statement='same underlying premise')), covers=['different_representations','node_duplication'])
add('G29', 'Unknown terminal type', graph(A=node('ANCHOR', ['T']), T=node('OTHER')), covers=['unknown_type'])
add('G30', 'Cycle precedence retains subject and assumption flags', graph(A=node('ANCHOR', ['D','S','U']), D=node('DERIVATION', ['D']), S=node('SUBJECT'), U=node('ASSUMPTION')), covers=['cycle_precedence','mixed_grounded_ungrounded'])
add('G31', 'Distinct derivations share one AXIOM foundation', graph(A=node('ANCHOR', paths=[['L'],['R']]), L=node('DERIVATION', ['P']), R=node('DERIVATION', ['P']), P=node('AXIOM')), covers=['shared_foundational_premises','foundation_counting'])

source_hashes = {}
for filename in ('deps.py','dependency_map.json'):
    data = (SRC / filename).read_bytes()
    source_hashes[filename] = hashlib.sha256(data).hexdigest()
    shutil.copyfile(SRC / filename, ROOT / 'scratch' / filename)
    frozen_data = subprocess.check_output(['git','-C','/home/ubuntu/method-layer-resilience-02/repository','show',SHA+':experimental/anchor-provenance/'+filename])
    assert frozen_data == data, filename
for c in cases:
    dump(ROOT/'fixtures'/(c['id']+'.json'), c['graph'], exclusive=True)
    c['expected'] = {a:reference(c['graph'],a) for a in c['anchors']}
    c['expected_shared'] = shared_reference(c['graph'],c['anchors'])
    c['fixture_sha256'] = hashlib.sha256((ROOT/'fixtures'/(c['id']+'.json')).read_bytes()).hexdigest()
map_graph = json.loads((SRC/'dependency_map.json').read_text())
map_anchors = sorted(n for n,d in map_graph['nodes'].items() if d['type']=='ANCHOR')
dump(ROOT/'fixtures'/'frozen_dependency_map.json', map_graph, exclusive=True)
record = {'id':'MANUS-06','phase':1,'frozen_sha':SHA,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'constructed_before_subject_execution':True,'expected_basis':'Declared deps.py lines 7-29 contracts plus independent graph transitive closure / connected-components mathematics. Broader model is explicitly conditional, not silently imposed as instrument contract. No expected values from observed outputs.','models':{'declared_trace':'Terminal-only type classification; any reachable cycle has precedence; non-AXIOM reach-overlap connected components of top-level support_paths. No evidence authority is inferred.','external_foundation_count':'Unique terminal external source keys including AXIOM, across all reached nodes. Keys are synthetic stipulations, not an instrument output and not proof of real evidence independence.','canonical_route_components':'Overlap components of canonical external terminal source keys per support alternative, including all mandatory requires and shared AXIOM. Not the same as unique foundation count, route count, maximum disjoint route selection, or statistical independence.'},'source_sha256':source_hashes,'cases':cases,'native_map':{'anchors':map_anchors,'expected':{a:reference(map_graph,a) for a in map_anchors},'expected_shared':shared_reference(map_graph,map_anchors),'edge_truth_status':'NOT_TESTED: mathematical validity/applicability and real provenance of declared map premises outside bounded section10 tracing investigation'},'metamorphic_expectations':[{'ids':['G05','G16','G17'],'relation':'bijective rename / ordering preserves structural fields after inverse rename; cycle is absent in these graphs'},{'ids':['G10','G28'],'relation':'same stipulated one-source provenance; structural independent_paths differs 2 vs1 solely by node duplication'},{'ids':['G14','G15'],'relation':'same stipulated one-source foundation; proposed AXIOM-exclusion rule changes structural independent_paths 2 vs1'},{'ids':['G12','G26'],'relation':'adding shared mandatory requires retains2 declared route groups but canonical route components change2 to1'}],'exposures':[{'path':'WORK_ORDER.md','lines':'1-496','content':'Full user work order including reported comparison counts, correction IDs AR-01/AR-03/AR-11b/AR-12 and zero corrected-mismatch claim; not fully blind'},{'path':'INDEPENDENCE_PLAN.md','lines':'1-26','content':'Parent prior exposure and procedural/statistical independence limits'},{'path':'FROZEN_TARGET.json','lines':'1-1700','content':'Selected metadata, file names and comparison counts; no withheld file contents read'},{'path':'experimental/anchor-provenance/deps.py','lines':'7-29,33-102','content':'Embedded proposed expected classification / independence rules and implementation fully inspected before freeze'},{'path':'experimental/anchor-provenance/dependency_map.json','lines':'2,4-41','content':'Reviewer-declared graph premise statements, assumed type/contract labels, subject and anchor application edges; claims to check, not independently accepted'},{'path':'experimental/instrument-dispatch/contracts/register.json','lines':'1-273; embedded result exposure especially 27-38,69-71,101-103,133-135','content':'Allowed applicable contract source also exposed embedded reviewer-result and errata statements before freeze. No standalone reviewer reports, raw logs, official expectation fixtures or other investigators read. This limitation is retained.'}],'limitations':['Not fully blind or statistically independent; shared model family/tools/source/environment','Broader all-node dependency flags are conditional assumptions not settled terminal-only contracts','Synthetic foundation_key identity is stipulated; no general automatic premise equivalence or evidence provenance is established','No Python3.8 execution available; bounded current Python3.12 tests','No Phase2 reconciliation authorized']}
dump(ROOT/'EXPECTATIONS_ORIGINAL.json', record, exclusive=True)
freeze = {'id':'MANUS-06','frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'expectations_path':str(ROOT/'EXPECTATIONS_ORIGINAL.json'),'sha256':hashlib.sha256((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest(),'subject_runtime_executed_before_freeze':False,'subject_imported_before_freeze':False,'source_sha256':source_hashes}
dump(ROOT/'EXPECTATIONS_FREEZE.json', freeze, exclusive=True)
dump(ROOT/'EXPECTATIONS_CORRECTIONS.json', {'corrections':[],'policy':'Original and freeze never overwritten; any harness error or correction must be separately retained and justified.'}, exclusive=True)
static = ast.parse((SRC/'deps.py').read_text())
dump(ROOT/'raw'/'static_ast.json', {'functions':[{'name':n.name,'line':n.lineno,'end_line':n.end_lineno} for n in ast.walk(static) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))],'imports':[ast.unparse(n) for n in ast.walk(static) if isinstance(n,(ast.Import,ast.ImportFrom))],'source_sha256':source_hashes})
print(json.dumps({'freeze':freeze,'synthetic_case_count':len(cases),'native_map_anchor_count':len(map_anchors)},indent=2))
