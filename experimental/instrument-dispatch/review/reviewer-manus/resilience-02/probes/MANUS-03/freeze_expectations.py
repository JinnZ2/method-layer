#!/usr/bin/env python3
"""Static preparation only. Never imports or executes subject implementation."""
import ast
import datetime
import hashlib
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parents[1]
SOURCE = Path('/home/ubuntu/method-layer-resilience-02/phase1-source')
SHA = 'dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
# Expected states are audit semantics, not a prediction of subject vocabulary.
# Exit-0 rules follow the declared navigation-only contract, not evidence validity.
cases = [
 ('C01','matched_control','navigation control','NAVIGATION_CORRESPONDS','zero','All listed regular files exist and SHA256 of known independent byte payloads equals supplied digests.'),
 ('C02','missing_evidence_manifest','missing manifest','MISSING_REFERENCED_PATH','nonzero','Absent canonical manifest in a fully constructed local fixture; no conclusion about evidence elsewhere.'),
 ('C03','renamed_evidence_manifest','renamed manifest','UNDISCOVERED_RELOCATED_MANIFEST','nonzero','Byte-identical manifest retained at another name; canonical path failure does not establish evidence absence.'),
 ('C04','relocated_evidence_directory','relocated evidence directory','UNDISCOVERED_RELOCATED_EVIDENCE','nonzero','Intact evidence moved without updating navigation; only old references fail.'),
 ('C05','relocated_repointed','relocated evidence directory','NAVIGATION_CORRESPONDS','zero','Navigation explicitly updated to the new location and independent digest preserved.'),
 ('C06','multiple_identical_evidence_manifests','multiple candidate manifests','CANONICAL_REFERENCE_CORRESPONDS','zero','Canonical referenced manifest remains; unlisted equal candidate has no effect under listed-path scope.'),
 ('C07','conflicting_evidence_candidates','conflicting candidate manifests','CANONICAL_REFERENCE_CORRESPONDS_CONFLICT_NOT_ADJUDICATED','zero','Canonical digest matches; an unlisted candidate conflicts. Listed-path success is not global discovery/validity.'),
 ('C08','missing_evidence_intact_navigation','missing evidence with intact navigation','MISSING_REFERENCED_PATH','nonzero','Manifest and navigation intact, listed evidence bytes absent.'),
 ('C09','broken_navigation_intact_evidence','intact evidence with broken navigation','UNDISCOVERED_INTACT_EVIDENCE','nonzero','All bytes intact; navigation changed to an absent path. No evidence absence inference.'),
 ('C10','incomplete_acquisition','incomplete acquisition','NOT_ACQUIRED','nonzero','Fixture acquisition-context records that a listed file was not acquired; absence of local copy cannot settle upstream absence.'),
 ('C11','unreadable_navigation','unreadable files','INACCESSIBLE_NAVIGATION','nonzero','Navigation file exists but native open must demonstrably raise PermissionError for current UID; controlled diagnostic preferred, exact code unspecified.'),
 ('C12','unreadable_checksummed_file','unreadable files','INACCESSIBLE_BYTES','nonzero','Checksummed file exists; current-UID native open demonstrably denied; checksum correspondence cannot be established.'),
 ('C13','unreadable_path_only_file','unreadable files','PATH_PRESENT_READABILITY_UNASSESSED','zero','Only existence is listed. Exit 0 is permitted by literal navigation scope despite denied content access; not evidence accessible.'),
 ('C14','inaccessible_evidence_parent','unreadable files','INACCESSIBLE_PATH_NOT_ESTABLISHED_MISSING','nonzero','A searchable-parent permission denial prevents traversal. No assertion that the retained file itself is absent.'),
 ('C15','unavailable_git_history','unavailable git history','NAVIGATION_CORRESPONDS_HISTORY_UNAVAILABLE','zero','Matched listed files without Git objects; navigation remains executable, historical verification remains unavailable.'),
 ('C16','local_git_control','unavailable git history','NAVIGATION_CORRESPONDS','zero','Unique local synthetic Git repository with one local commit and matched listed files; no external acquisition.'),
 ('C17','missing_cross_directory_dependency','missing cross-directory dependencies','NOT_ACQUIRED_DEPENDENCY','nonzero','The named premise-traceability dependency is missing; report reference failure, not functional evidence absence.'),
 ('C18','missing_navigation_manifest','missing manifest','NAVIGATION_UNAVAILABLE','nonzero','ai_entry.json absent; intact evidence remains. No success or evidence absence verdict is justified.'),
 ('C19','renamed_navigation_manifest','renamed manifest','UNDISCOVERED_NAVIGATION','nonzero','ai_entry.json renamed, no canonical index. Intact index/evidence remain elsewhere.'),
 ('C20','multiple_navigation_candidates_no_canonical','multiple candidate manifests','UNDISCOVERED_CANDIDATE_NAVIGATION','nonzero','Two equal indexes retained under alternative names; default canonical navigation unavailable.'),
 ('C21','conflicting_navigation_candidates_no_canonical','conflicting candidate manifests','UNRESOLVED_CONFLICT_NAVIGATION','nonzero','Alternative indexes disagree and canonical index is absent; do not infer evidence absence or arbitrarily validate evidence.'),
 ('C22','canonical_navigation_plus_conflicting_candidate','conflicting candidate manifests','CANONICAL_REFERENCE_CORRESPONDS_CONFLICT_NOT_ADJUDICATED','zero','Canonical index is usable; unlisted alternative index does not change named-path contract.'),
 ('C23','withheld_evidence','incomplete acquisition','WITHHELD','nonzero','Fixture context expressly states a listed artifact intentionally withheld from acquisition, rather than known absent upstream.'),
 ('C24','known_missing_evidence','missing evidence with intact navigation','MISSING_REFERENCED_PATH','nonzero','Closed synthetic fixture establishes actual local absence; distinguished semantically from incomplete acquisition/withholding.'),
 ('C25','checksum_contradiction','output classification','CONTRADICTED_BYTE_CORRESPONDENCE','nonzero','Change a known byte payload without changing expected digest. Arithmetic SHA256 disagreement must be reported, not evidence falsity.'),
 ('C26','matched_invalid_manifest','discovered artifact not validity','NAVIGATION_CORRESPONDS_VALIDITY_UNASSESSED','zero','Referenced evidence manifest contains deliberately non-JSON bytes whose independent digest matches navigation; checker promises bytes only, not validity.'),
 ('C27','altered_unhashed_evidence','discovered artifact not validity','NAVIGATION_CORRESPONDS_EVIDENCE_UNVERIFIED','zero','Archive payload altered, path retained, manifest digest unchanged; archive is listed but not checksummed in synthetic navigation.'),
 ('C28','empty_samples_directory','incomplete acquisition','NAVIGATION_CORRESPONDS_CONTENTS_UNASSESSED','zero','A directory reference exists with no contents; literal listed-path scope does not verify recorded runs were acquired.'),
 ('C29','missing_samples_directory','incomplete acquisition','MISSING_REFERENCED_PATH','nonzero','The directory itself is absent; path correspondence fails.'),
 ('C30','malformed_navigation_json','navigation robustness','NAVIGATION_UNVERIFIABLE','nonzero','Invalid JSON cannot establish usable navigation; no aggregate success, exact code unspecified.'),
 ('C31','missing_navigation_required_field','navigation robustness','NAVIGATION_UNVERIFIABLE','nonzero','Missing minimum_acquisition_set prevents checking declared paths; exact error/exit contract not settled.'),
 ('C32','directory_instead_of_checksummed_file','navigation robustness','UNVERIFIABLE_BYTES_WRONG_TYPE','nonzero','Directory exists at a checksummed-file path; no file digest can be established.'),
 ('C33','directory_instead_of_path_only_file','navigation robustness','PATH_EXISTS_TYPE_UNASSESSED','zero','Literal os-path existence contract does not declare required types for path-only entries; report limitation not established functional defect.'),
 ('C34','external_optional_absent','missing dependencies','OPTIONAL_EXTERNAL_SKIPPED','zero','Only optional Simulators acquisition entry; absence must not make local navigation fail or imply external cases passed.'),
 ('C35','empty_navigation_set','navigation robustness','VACUOUS_NAVIGATION_ONLY','zero','Empty minimum set and checksum maps satisfy universal listed-path assertions vacuously; no substantive acquisition/validity claim.'),
 ('C36','default_root','CLI root selection','NAVIGATION_CORRESPONDS','zero','Invoked with no root argument in fixture cwd; declared default is current directory.'),
 ('C37','actual_phase1_source_view','available acquisition','CONDITIONAL_LISTED_PATH_ASSESSMENT','derived','Derive listed-file presence and independent hashes of permitted source files only; samples withheld; navigation-only output and exit must agree with that independently computed set.'),
 ('C38','all_listed_checksums_twinned_conflict','conflicting candidate manifests','CONTRADICTED_BYTE_CORRESPONDENCE','nonzero','Two explicitly listed manifest candidates, one supplied digest intentionally differs from independent bytes; named mismatch must be detected.'),
 ('C39','missing_executable_from_minimum_set','incomplete acquisition','NAVIGATION_CORRESPONDS_OPERATION_UNAVAILABLE','zero','Navigation-only fixture satisfies its named paths while no check_entry.py is acquired in the checkout. Separately, the documented CLI launch must fail; executable omission in real machine minimum set is static evidence.'),
 ('C40','missing_unlisted_manifest_content','missing evidence with intact navigation','NAVIGATION_CORRESPONDS_CONTENT_UNASSESSED','zero','Evidence directory path exists but an unlisted claimed artifact is absent; listed-path contract cannot establish contents.'),
 ('C41','symlink_to_inaccessible_file','unreadable files','INACCESSIBLE_BYTES','nonzero','A symlink path exists and resolves to a file whose native open is demonstrably PermissionError for current user.'),
]
exposures = [
 {'file':'WORK_ORDER.md','lines':'1-496','exposure':'Entire user work order: comparison counts, correction IDs AR-01/AR-03/AR-11b/AR-12 and reported zero corrected-mismatch claim; no full blindness.'},
 {'file':'INDEPENDENCE_PLAN.md','lines':'9-21','exposure':'Shared-agent/procedure/prior-exposure disclosure.'},
 {'file':'FROZEN_TARGET.json','lines':'1-1699','exposure':'Metadata JSON loaded entirely; filenames/change counts and acquired history metadata, no reviewer file contents.'},
 {'file':'experimental/anchor-provenance/check_entry.py','lines':'3-10,13-28','exposure':'Declared path/checksum-only success and embedded classification/exit implementation; source inspection, not runtime.'},
 {'file':'experimental/instrument-dispatch/AI_ENTRY.md','lines':'1,16-22,25-41,58-71,75-85,100-116','exposure':'Historical pins, expected draft checksums, measured external acquisition cost, evidence/navigation disclaimer, open exit semantics and stop/continue rules.'},
 {'file':'experimental/instrument-dispatch/ai_entry.json','lines':'9-31,34-106,111-158','exposure':'Machine expectations, all draft digests, acquisition measurements, named paths, history-unavailable and NOT_ACQUIRED guidance.'},
 {'file':'experimental/instrument-dispatch/contracts/register.json','lines':'5,8-39,44-54,59-71,75-86,89-270','exposure':'Permitted contract source includes embedded expected_per_reading C-01 lines28-32, claimed observed arm results lines35-38 and reviewer-derived notes lines70,102,134. These were read as applicable contract source, not independent evidence; not used to construct case outcomes.'}
]
expected = {'id':'MANUS-03','frozen_sha':SHA,'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'phase':'PHASE1','basis':['WORK_ORDER section7: navigation failure is not evidence absence; discovery is not validity.','check_entry declared lines6-10: exit0 iff every listed path exists and every listed checksum matches, navigation only.','AI_ENTRY lines1,103-107 and ai_entry stop_and_continue: target not obtainable -> NOT_ACQUIRED; unavailable history not passed/failed.','Independent fixture bytes plus Python stdlib hashlib SHA256 mathematical correspondence; no observed implementation result used.'],'expectation_policy':{'exact_taxonomy':'User section7 distinctions are audit-semantic states. Existing checker need not use exact vocabulary, but whether output preserves the distinctions is measured. Missing-state context not accepted by the interface is a capability limitation, not automatically a code defect.','exit_codes':'Known listed presence/digest mismatch => exit1 under declared binary contract. Navigation/schema/permission exceptions: nonzero required; controlled diagnostic desirable but not a settled exact exit contract.','candidate_policy':'Fixed named references do not promise recursive candidate discovery; off-reference conflicts must remain unassessed, not silently promoted to validity.','corrections':'Original immutable; any corrected expectation must be separately justified.'},'prior_exposure':exposures,'cases':[{'case_id':cid,'scenario':name,'work_order_case':scope,'independent_expected':state,'expected_exit':exitv,'justification':why} for cid,name,scope,state,exitv,why in cases]}
p = OUT/'EXPECTATIONS_ORIGINAL.json'
with p.open('x') as f: json.dump(expected,f,indent=2); f.write('\n')
freeze={'id':'MANUS-03','phase':'PHASE1','frozen_sha':SHA,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'expectations_file':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'implementation_imports_before_freeze':False,'implementation_runtime_probes_before_freeze':False,'static_only_before_freeze':True,'case_count':len(cases)}
with (OUT/'EXPECTATIONS_FREEZE.json').open('x') as f: json.dump(freeze,f,indent=2); f.write('\n')
with (OUT/'EXPECTATIONS_CORRECTIONS.json').open('x') as f: json.dump({'id':'MANUS-03','corrections':[]},f,indent=2); f.write('\n')
src = SOURCE/'experimental/anchor-provenance/check_entry.py'
tree=ast.parse(src.read_text())
static={'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'declared_functions':[],'module_span':[1,28],'ast_nodes':[{'type':type(n).__name__,'line':n.lineno,'end_line':getattr(n,'end_lineno',n.lineno)} for n in ast.walk(tree) if isinstance(n,(ast.If,ast.IfExp,ast.For,ast.DictComp,ast.FunctionDef,ast.AsyncFunctionDef))]}
(OUT/'raw/static_ast.json').write_text(json.dumps(static,indent=2)+'\n')
print(json.dumps(freeze,indent=2))
