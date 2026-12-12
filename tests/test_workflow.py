import copy
import os
import subprocess
import sys
import unittest
from pathlib import Path
from argparse import Namespace
from helpers import WorkspaceTest, w, d, mock_review_fixture

class WorkflowTests(WorkspaceTest):

    def test_fixture_preflight(self):self.assert_preflight_passes()
    def test_init_does_not_confirm_cli_values(self):
        project=self.init_project('new-talk')
        brief=d.load(project/'brief.json')
        self.assertIsNone(brief['qa_time_included'])
        self.assertEqual(brief['intake_confirmation']['status'],'pending')
        self.assertEqual(brief['intake_confirmation']['user_response'],'')
        self.assertEqual(brief['workflow_version'],1)
        self.assertEqual(brief['presentation_type'],'research_report')
        self.assertEqual(brief['detail_level'],'detailed')
        self.assertFalse((project/'state.json').exists())
        self.assertEqual(w.preflight_report(project)['status'],'fail')
    def init_command(self, request_dir, *extra):
        return subprocess.run([sys.executable,w.__file__,'init',
                               '--source',os.path.relpath(self.root/'synthetic_source.md',request_dir),
                               '--minutes','2','--language','en','--audience','researchers',*extra],
                              cwd=request_dir,capture_output=True,text=True,check=True)
    def test_init_defaults_to_request_directory_and_source_name(self):
        request_dir=self.root/'request';request_dir.mkdir()
        result=self.init_command(request_dir)
        project=request_dir/'outputs/synthetic-source'
        self.assertEqual(Path(result.stdout.strip()),project)
        brief=d.load(project/'brief.json')
        self.assertEqual(brief['project_name'],'synthetic-source')
        self.assertEqual(brief['output_files']['pptx'],'exports/synthetic-source.pptx')
        self.assertEqual(brief['output_files']['speaker_notes'],'exports/synthetic-source-notes.md')
        self.assertEqual(brief['intake_confirmation']['status'],'pending')
        self.assertEqual(brief['design_mode'],'academic_navigator')
        self.assertIn('Academic Navigator deck template',brief['style_intent'])
        style=d.load(project/'design/style_profile.json');reference=style['template_reference']
        self.assertEqual(reference['status'],'selected')
        self.assertIs(reference['applied'],False)
        self.assertEqual(Path(reference['root']),w.BUILTIN_TEMPLATE_ROOT.resolve())
        self.assertTrue((Path(reference['root'])/reference['spec']).is_file())
        self.assertEqual(w.design_contract_errors(brief,style),[])
    def test_init_unicode_name_stays_local_and_collisions_preserve_talks(self):
        request_dir=self.root/'request';request_dir.mkdir()
        result=self.init_command(request_dir,'--name','../中文 / 方法:讲解?')
        first=Path(result.stdout.strip())
        self.assertEqual(first,request_dir/'outputs/中文-方法-讲解')
        before=(first/'brief.json').read_bytes()
        # Even an empty pre-existing directory belongs to its caller.
        reserved=request_dir/'outputs/中文-方法-讲解-02';reserved.mkdir()
        result=self.init_command(request_dir,'--name','../中文 / 方法:讲解?')
        second=Path(result.stdout.strip())
        self.assertEqual(second,request_dir/'outputs/中文-方法-讲解-03')
        self.assertEqual((first/'brief.json').read_bytes(),before)
        self.assertEqual(list(reserved.iterdir()),[])
        brief=d.load(second/'brief.json')
        self.assertEqual(brief['project_name'],second.name)
        self.assertEqual(brief['output_files']['pdf'],f'exports/{second.name}-preview.pdf')
    def test_init_explicit_project_overrides_default_without_overwriting(self):
        project=self.root/'custom-location'
        args=Namespace(project=project,name='自定名称',
                       source=[self.root/'synthetic_source.md'],
                       template=None,minutes=2,language='en',audience='researchers')
        w.init(args)
        before=(project/'brief.json').read_bytes()
        self.assertEqual(d.load(project/'brief.json')['output_files']['pptx'],'exports/自定名称.pptx')
        with self.assertRaisesRegex(ValueError,'new/empty'):
            w.init(args)
        self.assertEqual((project/'brief.json').read_bytes(),before)
    def test_init_missing_source_creates_no_default_output(self):
        request_dir=self.root/'request';request_dir.mkdir()
        from unittest.mock import patch
        with patch.object(w.Path,'cwd',return_value=request_dir):
            with self.assertRaisesRegex(ValueError,'Every source must exist'):
                w.init(Namespace(project=None,name='topic',source=[request_dir/'missing.md'],
                                 template=None,minutes=2,language='en',audience='researchers'))
        self.assertFalse((request_dir/'outputs').exists())
    def test_init_respects_explicit_presentation_choices(self):
        request_dir=self.root/'request';request_dir.mkdir()
        result=self.init_command(request_dir,'--presentation-type','paper_talk','--detail-level','overview')
        brief=d.load(Path(result.stdout.strip())/'brief.json')
        self.assertEqual(brief['presentation_type'],'paper_talk')
        self.assertEqual(brief['detail_level'],'overview')
    def test_handoff_rejects_missing_or_pending_intake(self):
        brief=d.load(self.brief)
        for record in [None,{'status':'pending'}, {'status':'confirmed','requirements':w.intake_requirements(brief),'user_response':''}]:
            with self.subTest(record=record):
                if record is None:brief.pop('intake_confirmation',None)
                else:brief['intake_confirmation']=record
                d.write(self.brief,brief)
                with self.assertRaisesRegex(ValueError,'Intake:'):
                    self.handoff('unconfirmed')
                self.assertFalse((self.project/'handoff/unconfirmed').exists())
    def test_explicit_delegation_record_accepted(self):
        brief=d.load(self.brief)
        brief['intake_confirmation'].update(status='delegated',user_response='SYNTHETIC FIXTURE ONLY: choose these settings and proceed without asking again.')
        d.write(self.brief,brief)
        self.assert_preflight_passes()
    def test_material_requirement_changes_invalidate_confirmation(self):
        original=d.load(self.brief)
        changes={'audience':'new audience','target_minutes':3,'qa_time_included':True,
                 'qa_minutes':1,
                 'language':'zh-CN','purpose':'method tutorial','sections':['Methods'],
                 'style_intent':'different palette','deliverables':['pptx'],
                 'presentation_type':'paper_talk','detail_level':'overview'}
        for key,value in changes.items():
            with self.subTest(key=key):
                d.write(self.brief,{**original,key:value})
                self.assert_preflight_fails('requirements changed')
    def test_new_template_invalidates_confirmation(self):
        brief=d.load(self.brief)
        template=dict(brief['sources'][0],id='STYLE',role='style_reference')
        brief['sources'].append(template);d.write(self.brief,brief)
        self.assert_preflight_fails('requirements changed')
    def test_intake_rejects_incomplete_choices(self):
        original=d.load(self.brief)
        for key,value in [('qa_time_included',None),('style_intent',''),('deliverables',[])]:
            with self.subTest(key=key):
                d.write(self.brief,{**original,key:value})
                with self.assertRaisesRegex(ValueError,'Intake:'):
                    w.intake(Namespace(project=self.project))
    def assert_intake_reopened(self,key,value):
        d.write(self.brief,{**d.load(self.brief),key:value})
        w.intake(Namespace(project=self.project))
        record=d.load(self.brief)['intake_confirmation']
        self.assertEqual(record['status'],'pending')
        self.assertEqual(record['user_response'],'')
        self.assertEqual(record['requirements'][key],value)
    def test_intake_summary_is_pending_after_changes(self):
        self.assert_intake_reopened('style_intent','revised style')
        # A reviewed style profile still cannot stand in for user confirmation.
        self.assertEqual(d.load(self.profile)['review_status'],'verified')
        self.assert_preflight_fails()
    def test_intake_preserves_unchanged_confirmation(self):
        before=self.brief.read_bytes()
        w.intake(Namespace(project=self.project))
        self.assertEqual(self.brief.read_bytes(),before)
    def test_legacy_intake_stays_accepted_without_new_report_fields(self):
        brief=d.load(self.brief)
        for key in ['presentation_type','detail_level']:brief.pop(key)
        self.save_confirmed_brief(brief);before=self.brief.read_bytes()
        self.assert_preflight_passes()
        w.intake(Namespace(project=self.project))
        self.assertEqual(self.brief.read_bytes(),before)
        snapshot=d.load(self.handoff('legacy')/'brief.json')
        self.assertNotIn('presentation_type',snapshot)
        self.assertNotIn('detail_level',snapshot)
    def test_invalid_report_choices_fail_intake_cleanly(self):
        original=d.load(self.brief)
        for key in ['presentation_type','detail_level','design_mode']:
            for value in [None,'','unsupported',[],{}]:
                with self.subTest(key=key,value=value):
                    d.write(self.brief,{**original,key:value})
                    with self.assertRaisesRegex(ValueError,'invalid '+key):
                        w.intake(Namespace(project=self.project))
    def test_report_depth_change_returns_to_pending(self):
        self.assert_intake_reopened('detail_level','overview')
    def test_mixed_material_report_handoff_preserves_synthesis_provenance(self):
        root=self.root
        note=root/'reading_note.md';note.write_text('# Synthetic reading note\nCompare the teaching example with the fixture log only.\n')
        results=root/'results.csv';results.write_text('condition,illustrative_sum\nsynthetic_only,5\n')
        project=root/'mixed-report'
        w.init(Namespace(project=project,source=[root/'synthetic_source.md',note,results],
                         template=None,minutes=2,language='en',audience='researchers'))
        brief=d.load(project/'brief.json')
        brief.update(qa_time_included=False,style_intent='Synthetic neutral style; no institution')
        for source,role in zip(brief['sources'],['research_source','reading_note','user_result']):
            source.update(role=role,version='synthetic fixture v1')
        brief['intake_confirmation']={'status':'confirmed',
            'user_response':'SYNTHETIC FIXTURE ONLY: fictional acceptance of mixed-material report settings.',
            'requirements':w.intake_requirements(brief)}
        d.write(project/'brief.json',brief)
        claims=[{'id':'C1','kind':'source_claim','statement':'The synthetic teaching example says two plus three is five.',
                 'source_ids':['S1'],'locator':'S1: line 2','review_status':'verified'},
                {'id':'C2','kind':'source_claim','statement':'The illustrative fixture log records five.',
                 'source_ids':['S3'],'locator':'S3: results.csv, row 2, illustrative_sum column','review_status':'verified'},
                {'id':'C3','kind':'presenter_analysis','statement':'The synthetic log matches the teaching example; this is not a scientific result.',
                 'source_ids':['S1','S2','S3'],'locator':'S1: line 2; S2: line 2; S3: results.csv, row 2, illustrative_sum column',
                 'conditions':['Synthetic arithmetic fixture only'],'limitations':['No empirical inference'],
                 'review_status':'verified'}]
        d.write(project/'analysis/evidence.json',{'claims':claims})
        style=d.load(project/'design/style_profile.json');style['review_status']='verified'
        style['section_navigation']['sections']=[{'id':'comparison','label':'Synthetic comparison'}]
        d.write(project/'design/style_profile.json',style)
        plan=d.load(self.plan)
        backup=copy.deepcopy(plan['slides'][1]);backup['id']='P03';plan['slides'].append(backup)
        plan['slides'][0]['seconds']=15
        plan['slides'][1].update(hidden=False,seconds=105)
        for slide in plan['slides']:
            slide.update(evidence_ids=['C1','C2','C3'],display_title='Synthetic comparison')
            if slide['id']!='P01':slide['section_id']='comparison'
        plan['coverage']=[{'topic':'Synthetic teaching/log comparison','source_ids':['S1','S2','S3'],
                           'slide_ids':['P01','P02','P03'],'disposition':'main_and_backup',
                           'rationale':'UNIT TEST ONLY: demonstrate mixed-material provenance.'}]
        d.write(project/'design/slide_plan.json',plan)
        self.assertEqual(w.preflight_report(project)['status'],'pass')
        w.handoff(Namespace(project=project,run_id='mixed'))
        handoff_dir=project/'handoff/mixed'
        self.assertEqual(d.load(handoff_dir/'brief.json')['intake_confirmation']['requirements'],w.intake_requirements(brief))
        self.assertEqual(d.load(handoff_dir/'design/slide_plan.json')['coverage'],plan['coverage'])
        self.assertEqual(d.load(handoff_dir/'analysis/evidence.json')['claims'][2]['source_ids'],['S1','S2','S3'])
        self.assertIn('research_report',(handoff_dir/'handoff.md').read_text())
        (project/brief['sources'][2]['path']).write_text('condition,illustrative_sum\nsynthetic_only,6\n')
        self.assertTrue(w.contract_errors(project,handoff_dir))
    def test_coverage_rejects_invalid_shape_references_and_visibility(self):
        plan=d.load(self.plan)
        row={'topic':'Synthetic arithmetic','source_ids':['S1'],'slide_ids':['P01'],'disposition':'main'}
        invalid=[None,{},[None]]
        invalid += [[{**row,**change}] for change in [
            {'topic':''},{'source_ids':'S1'},{'source_ids':[{}]},{'source_ids':['S404']},
            {'source_ids':['S1','S1']},{'slide_ids':None},{'slide_ids':[{}]},
            {'slide_ids':['P404']},{'slide_ids':['P01','P01']},{'slide_ids':[]},
            {'disposition':[]},{'disposition':'unknown'},{'slide_ids':['P02']},
            {'disposition':'backup'},{'disposition':'main_and_backup'},
            {'disposition':'excluded','rationale':''},{'disposition':'source_gap'}]]
        for coverage in invalid:
            with self.subTest(coverage=coverage):
                plan['coverage']=coverage;d.write(self.plan,plan)
                self.assert_preflight_fails('Coverage')
        with self.assertRaisesRegex(ValueError,'Coverage'):
            self.handoff('invalid-coverage')
        self.assertFalse((self.project/'handoff/invalid-coverage').exists())
    def test_coverage_accepts_main_backup_notes_and_reasoned_omissions(self):
        plan=d.load(self.plan)
        plan['coverage']=[{'topic':'Synthetic arithmetic','source_ids':['S1'],
                          'slide_ids':ids,'disposition':disposition}
                         for disposition,ids in [('main',['P01']),('backup',['P02']),
                                                 ('main_and_backup',['P01','P02']),('notes',['P02'])]]
        plan['coverage'] += [{'topic':'Synthetic omitted topic','source_ids':[],'slide_ids':[],
                             'disposition':disposition,'rationale':'Outside the synthetic teaching scope.'}
                            for disposition in ['excluded','source_gap']]
        d.write(self.plan,plan)
        self.assert_preflight_passes()
    def test_optional_coverage_and_output_files_remain_optional_for_legacy(self):
        brief=d.load(self.brief);brief.pop('output_files');d.write(self.brief,brief)
        state=self.project/'state.json';state.write_text('Synthetic legacy state; preserve as supplied.\n')
        self.assertNotIn('coverage',d.load(self.plan))
        self.assert_preflight_passes()
        self.handoff('legacy-no-output-paths')
        self.assertEqual(state.read_text(),'Synthetic legacy state; preserve as supplied.\n')
    def test_output_files_reject_invalid_shapes_escapes_and_aliases(self):
        brief=d.load(self.brief)
        outside=self.root/'outside';outside.mkdir()
        (self.project/'outside-link').symlink_to(outside,target_is_directory=True)
        (self.project/'exports-link').symlink_to(self.project/'exports',target_is_directory=True)
        invalid=[None,[],{'':'exports/test.pptx'},{'pptx':''},{'pptx':[]},
                 {'pptx':str(self.project/'exports/absolute.pptx')},{'pptx':'../outside/test.pptx'},
                 {'pptx':'outside-link/test.pptx'},{'pptx':'exports'},
                 {'pptx':'exports/test.pptx','pdf':'exports/../exports/test.pptx'},
                 {'pptx':'exports/test.pptx','pdf':'exports-link/test.pptx'}]
        for outputs in invalid:
            with self.subTest(outputs=outputs):
                brief['output_files']=outputs;d.write(self.brief,brief)
                self.assert_preflight_fails('Delivery:')
        with self.assertRaisesRegex(ValueError,'Delivery:'):
            self.handoff('invalid-output-paths')
        self.assertFalse((self.project/'handoff/invalid-output-paths').exists())
    def test_output_files_accept_user_paths_before_files_exist(self):
        brief=d.load(self.brief)
        brief['output_files']={'pptx':'自定目录/汇报.pptx','pdf':'preview.pdf','speaker_notes':'notes/讲稿.md'}
        d.write(self.brief,brief)
        self.assert_preflight_passes()
        self.assertFalse((self.project/'自定目录').exists())
        handoff=self.handoff('custom-output-paths')
        self.assertEqual(d.load(handoff/'brief.json')['output_files'],brief['output_files'])
    def test_evidence_metadata_does_not_reopen_intake(self):
        brief=d.load(self.brief)
        brief['sources'][0]['version']='synthetic version clarified, same supplied bytes'
        brief['assumptions'].append('Synthetic detail discovered during source reading')
        d.write(self.brief,brief)
        self.assert_preflight_passes()
    def test_included_qa_reserves_speaking_time(self):
        brief=d.load(self.brief)
        brief.update(target_minutes=25,qa_time_included=True,qa_minutes=5)
        self.save_confirmed_brief(brief)
        slides=d.load(self.plan)
        slides['slides'][0]['seconds']=1200;d.write(self.plan,slides)
        # Twenty minutes of slides plus five reserved for Q&A fit the total budget.
        self.assert_preflight_passes()
        slides['slides'][0]['seconds']=1500;d.write(self.plan,slides)
        self.assert_preflight_fails('speaking budget')
    def test_included_qa_requires_valid_reservation(self):
        original=d.load(self.brief)
        for minutes in [None,0,-1,2,3,True]:
            with self.subTest(minutes=minutes):
                d.write(self.brief,dict(original,qa_time_included=True,qa_minutes=minutes))
                with self.assertRaisesRegex(ValueError,'Q&A minutes'):
                    w.intake(Namespace(project=self.project))
    def test_claim_without_locator_fails(self):
        p=self.project/'analysis/evidence.json';v=d.load(p);v['claims'][0].update(kind='source_claim',locator='');d.write(p,v)
        self.assert_preflight_fails()
    def test_style_reference_cannot_support_evidence_even_in_a_mixed_citation(self):
        brief=d.load(self.brief)
        brief['sources'].append(dict(brief['sources'][0],id='STYLE',role='style_reference'))
        self.save_confirmed_brief(brief)
        path=self.project/'analysis/evidence.json';data=d.load(path)
        for kind in ['source_claim','author_interpretation','presenter_analysis']:
            for refs in [['STYLE'],['S1','STYLE'],['S1'],None,'S1',[{}],['S404']]:
                with self.subTest(kind=kind,refs=refs):
                    data['claims'][0].update(kind=kind,source_ids=refs)
                    d.write(path,data)
                    report=w.preflight_report(self.project)
                    self.assertEqual(report['status'],'pass' if refs==['S1'] else 'fail',report)
        data['claims'][0].update(source_ids=['STYLE']);d.write(path,data)
        with self.assertRaisesRegex(ValueError,'style_reference'):
            self.handoff('style-as-evidence')
    def test_pending_style_fails(self):
        d.write(self.profile,{'review_status':'pending'});self.assert_preflight_fails()
    def test_unknown_visual_fails(self):
        v=d.load(self.plan);v['slides'][0]['primary_visual']['asset_ids']=['missing'];d.write(self.plan,v)
        self.assert_preflight_fails()
    def test_handoff_immutable(self):
        self.handoff('one')
        with self.assertRaises(ValueError):self.handoff('one')
    def test_handoff_carries_named_delivery_paths(self):
        brief=d.load(self.brief)
        # Saved user/legacy filenames remain authoritative after defaults change.
        brief['output_files']['pdf']='exports/previous-custom-name.pdf'
        d.write(self.brief,brief);before=self.brief.read_bytes()
        handoff_dir=self.handoff('named')
        self.assertEqual(self.brief.read_bytes(),before)
        self.assertEqual(d.load(handoff_dir/'brief.json')['output_files'],brief['output_files'])
        text=(handoff_dir/'handoff.md').read_text()
        for path in brief['output_files'].values():self.assertIn(path,text)
    def test_source_mutation_invalidates(self):
        handoff=self.handoff('one')
        (self.project/'inputs/source_01.md').write_text('changed')
        self.assertTrue(w.contract_errors(self.project,handoff))
    def test_contract_mutation_invalidates(self):
        handoff=self.handoff('one')
        self.plan.write_text(self.plan.read_text()+'\n')
        self.assertTrue(w.contract_errors(self.project,handoff))
    def test_unit_gate_positive_control(self):self.assertEqual(w.gate(mock_review_fixture(self.project)),0)
    def test_gate_rejects_pending_review(self):
        a=mock_review_fixture(self.project);v=d.load(a.review);v['slides'][0]['facts']='pending';d.write(a.review,v)
        self.assertEqual(w.gate(a),1)
    def test_gate_rejects_missing_backup_review(self):
        a=mock_review_fixture(self.project);v=d.load(a.review);v['slides'].pop();d.write(a.review,v)
        self.assertEqual(w.gate(a),1)
    def test_gate_rejects_unrelated_image(self):
        a=mock_review_fixture(self.project);v=d.load(a.review);v['slides'][0]['render_path']='not-the-render.png';d.write(a.review,v)
        self.assertEqual(w.gate(a),1)
    def test_gate_rejects_stale_receipt(self):
        a=mock_review_fixture(self.project);v=d.load(a.receipt);v['pptx_sha256']='old';d.write(a.receipt,v)
        self.assertEqual(w.gate(a),1)
    def test_review_seed_is_pending(self):
        review=self.fresh_review(mock_review_fixture(self.project))
        self.assertFalse(review['reviewer'])
        self.assertTrue(all(row['visual']=='pending' for row in review['slides']))

if __name__=='__main__':unittest.main()
